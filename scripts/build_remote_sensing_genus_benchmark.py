"""Benchmark existing LiDAR/CHM and orthophoto features for selected genera.

This is an inventory-label proof of concept. It uses existing processed CHM rasters and
public orthophotos for Vancouver and Surrey. It is not an off-inventory candidate model and
does not modify canonical data.
"""

from __future__ import annotations

import argparse
import importlib
import json
import math
import random
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np
import rasterio
from PIL import Image
from pyproj import Transformer
from rasterio.enums import Resampling
from rasterio.windows import from_bounds

from build_species_benchmark import (
    TARGET_GENERA,
    _fit_multinomial,
    _metrics,
)
from fresh_urban_forest.imagery import vancouver_2022_source
from fresh_urban_forest.terrain import project_lonlat

CHM_PATHS = {
    "vancouver_2022": "chm.tif",
    "surrey_2025": "_chm.tif",
}
LIDAR_FEATURES = (
    "chm_max",
    "chm_p90",
    "chm_p50",
    "chm_mean",
    "chm_std",
    "chm_gt2_fraction",
    "chm_gt5_fraction",
    "chm_gt10_fraction",
    "chm_inner_mean",
    "chm_outer_mean",
    "chm_inner_outer_ratio",
)
TABULAR_FEATURES = (
    "height_m",
    "log_height",
    "crown_width_m",
    "dbh_cm",
    "crown_ratio",
)
IMAGE_FEATURES = (
    "rgb_mean_r",
    "rgb_mean_g",
    "rgb_mean_b",
    "rgb_std_r",
    "rgb_std_g",
    "rgb_std_b",
    "rgb_p10_r",
    "rgb_p10_g",
    "rgb_p10_b",
    "rgb_p90_r",
    "rgb_p90_g",
    "rgb_p90_b",
    "greenness_mean",
    "brightness_mean",
    "texture_mean",
)


def _read_records(dataset: Path, cities: tuple[str, ...]) -> list[dict[str, Any]]:
    from build_species_benchmark import _read_records as read_records

    return read_records(dataset, cities)


def _sample(records: list[dict[str, Any]], per_class: int, seed: int) -> list[dict[str, Any]]:
    groups: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for record in records:
        groups.setdefault((record["city"], record["genus"]), []).append(record)
    selected: list[dict[str, Any]] = []
    rng = random.Random(seed)
    for key in sorted(groups):
        values = groups[key]
        rng.shuffle(values)
        selected.extend(values[:per_class])
    return selected


def _lidar_features(path: Path, lon: float, lat: float) -> list[float] | None:
    x, y = project_lonlat(lon, lat, "EPSG:3157")
    with rasterio.open(path) as dataset:
        window = from_bounds(x - 15.0, y - 15.0, x + 15.0, y + 15.0, dataset.transform)
        values = dataset.read(
            1,
            window=window,
            out_shape=(15, 15),
            boundless=True,
            fill_value=np.nan,
            resampling=Resampling.bilinear,
        )
    finite = values[np.isfinite(values)]
    if finite.size < 8:
        return None
    height, width = values.shape
    yy, xx = np.mgrid[0:height, 0:width]
    distance = np.hypot(xx - width / 2.0, yy - height / 2.0)
    inner = values[distance <= 2.5]
    outer = values[(distance > 2.5) & (distance <= 7.5)]
    inner_mean = float(np.nanmean(inner)) if np.isfinite(inner).any() else 0.0
    outer_mean = float(np.nanmean(outer)) if np.isfinite(outer).any() else 0.0
    return [
        float(np.nanmax(finite)),
        float(np.nanpercentile(finite, 90)),
        float(np.nanpercentile(finite, 50)),
        float(np.nanmean(finite)),
        float(np.nanstd(finite)),
        float(np.mean(finite > 2.0)),
        float(np.mean(finite > 5.0)),
        float(np.mean(finite > 10.0)),
        inner_mean,
        outer_mean,
        inner_mean / max(outer_mean, 0.1),
    ]


def _predict_proba(
    model: tuple[np.ndarray, np.ndarray, np.ndarray], matrix: np.ndarray
) -> np.ndarray:
    coefficients, means, scales = model
    standardized = (matrix - means) / scales
    design = np.column_stack([standardized, np.ones(len(standardized))])
    logits = design @ coefficients.T
    shifted = logits - np.max(logits, axis=1, keepdims=True)
    exp = np.exp(shifted)
    return np.asarray(exp / np.sum(exp, axis=1, keepdims=True))


def _confidence_metrics(probabilities: np.ndarray, truth: np.ndarray) -> dict[str, float]:
    confidence = probabilities.max(axis=1)
    predicted = probabilities.argmax(axis=1)
    selected = confidence >= 0.6
    return {
        "mean_confidence": round(float(confidence.mean()), 4),
        "abstain_rate_at_0_60": round(float(1.0 - selected.mean()), 4),
        "accuracy_at_confidence_0_60": round(
            float((predicted[selected] == truth[selected]).mean()) if selected.any() else 0.0,
            4,
        ),
        "selected_count_at_0_60": int(selected.sum()),
    }


def _image_features(chip: np.ndarray) -> list[float]:
    values = chip.astype(np.float64) / 255.0
    mean = values.reshape(-1, 3).mean(axis=0)
    std = values.reshape(-1, 3).std(axis=0)
    p10 = np.percentile(values.reshape(-1, 3), 10, axis=0)
    p90 = np.percentile(values.reshape(-1, 3), 90, axis=0)
    denominator = np.maximum(values[..., 1] + values[..., 0], 1e-6)
    greenness = (values[..., 1] - values[..., 0]) / denominator
    brightness = values.mean(axis=2)
    texture = np.abs(np.diff(brightness, axis=1)).mean()
    return [
        *mean.tolist(),
        *std.tolist(),
        *p10.tolist(),
        *p90.tolist(),
        float(greenness.mean()),
        float(brightness.mean()),
        float(texture),
    ]


def _surrey_chip(
    dataset: Any,  # noqa: ANN401
    inverse: tuple[float, ...],
    x: float,
    y: float,
) -> np.ndarray:
    from evaluate_surrey_image_transfer import CHIP, SOURCE_CHIP

    px, py = importlib.import_module("osgeo.gdal").ApplyGeoTransform(inverse, x, y)
    left = round(px - SOURCE_CHIP / 2)
    top = round(py - SOURCE_CHIP / 2)
    xoff = max(left, 0)
    yoff = max(top, 0)
    xend = min(left + SOURCE_CHIP, dataset.RasterXSize)
    yend = min(top + SOURCE_CHIP, dataset.RasterYSize)
    canvas = np.zeros((SOURCE_CHIP, SOURCE_CHIP, 3), dtype=np.uint8)
    if xend <= xoff or yend <= yoff:
        return np.asarray(Image.fromarray(canvas).resize((CHIP, CHIP), Image.Resampling.BILINEAR))
    payload = dataset.ReadRaster(
        xoff,
        yoff,
        xend - xoff,
        yend - yoff,
        buf_xsize=CHIP,
        buf_ysize=CHIP,
        band_list=[1, 2, 3],
    )
    image = np.frombuffer(payload, dtype=np.uint8).reshape(3, CHIP, CHIP).transpose(1, 2, 0)
    return np.asarray(Image.fromarray(image).resize((CHIP, CHIP), Image.Resampling.BILINEAR))


def run(args: argparse.Namespace) -> dict[str, Any]:
    """Run the remote-sensing genus benchmark.

    Parameters
    ----------
    args : argparse.Namespace
        Parsed arguments.

    Returns
    -------
    dict
        Benchmark report.
    """
    records = _read_records(args.dataset, tuple(args.cities))
    selected = _sample(records, args.sample_per_class, args.seed)
    transformer = Transformer.from_crs("EPSG:4326", "EPSG:32610", always_xy=True)
    for record in selected:
        east, north = transformer.transform(record["lon"], record["lat"])
        record["block"] = f"{math.floor(east / 500)}:{math.floor(north / 500)}"
    classes = tuple(genus for genus in TARGET_GENERA if genus in {r["genus"] for r in selected})
    class_index = {name: index for index, name in enumerate(classes)}
    vancouver_source = vancouver_2022_source(args.vancouver_cache)
    gdal = importlib.import_module("osgeo.gdal")
    surrey_dataset = gdal.Open(str(args.surrey_vrt))
    if surrey_dataset is None:
        raise RuntimeError(f"cannot open {args.surrey_vrt}")
    surrey_inverse = gdal.InvGeoTransform(surrey_dataset.GetGeoTransform())
    features: list[list[float]] = []
    labels: list[int] = []
    blocks: list[str] = []
    cities: list[str] = []
    skipped: Counter[str] = Counter()
    for index, record in enumerate(selected, 1):
        chm_path = args.dataset / record["city"] / CHM_PATHS[record["city"]]
        lidar = _lidar_features(chm_path, record["lon"], record["lat"])
        if lidar is None:
            skipped["lidar"] += 1
            continue
        try:
            if record["city"] == "vancouver_2022":
                chip = vancouver_source.chip(record["lon"], record["lat"], size=96)
            else:
                x, y = project_lonlat(record["lon"], record["lat"], "EPSG:3157")
                chip = _surrey_chip(surrey_dataset, surrey_inverse, x, y)
        except (OSError, ValueError, RuntimeError):
            skipped["imagery"] += 1
            continue
        tabular = [
            record["height_m"],
            math.log1p(max(record["height_m"], 0.0)),
            record["crown_width_m"],
            record["dbh_cm"],
            record["crown_ratio"],
        ]
        features.append(tabular + lidar + _image_features(chip))
        labels.append(class_index[record["genus"]])
        blocks.append(str(record.get("block", "")))
        cities.append(record["city"])
        if index % 250 == 0:
            print(f"features {index}/{len(selected)}", flush=True)
    matrix = np.asarray(features, dtype=np.float64)
    truth = np.asarray(labels, dtype=int)
    unique_blocks = sorted(set(blocks))
    random.Random(args.seed).shuffle(unique_blocks)
    train_end = int(len(unique_blocks) * 0.70)
    validation_end = int(len(unique_blocks) * 0.85)
    split_blocks = {
        "train": set(unique_blocks[:train_end]),
        "validation": set(unique_blocks[train_end:validation_end]),
        "test": set(unique_blocks[validation_end:]),
    }
    indices: dict[str, list[int]] = {"train": [], "validation": [], "test": []}
    for index, block in enumerate(blocks):
        split = next((name for name, values in split_blocks.items() if block in values), "test")
        indices[split].append(index)
    result: dict[str, Any] = {
        "schema_version": "fresh-urban-forest.remote-sensing-genus-benchmark.v1",
        "phase": "P77",
        "cities": list(args.cities),
        "requested_samples": len(selected),
        "usable_samples": len(labels),
        "skipped": dict(skipped),
        "classes": list(classes),
        "class_counts": dict(
            Counter(record["genus"] for record in selected if record["genus"] in classes)
        ),
        "spatial_blocks": len(unique_blocks),
        "split_counts": {name: len(values) for name, values in indices.items()},
        "feature_groups": {
            "tabular": list(TABULAR_FEATURES),
            "lidar": list(LIDAR_FEATURES),
            "image": list(IMAGE_FEATURES),
        },
        "note": (
            "Inventory labels and remote-sensing features; not candidate validation or "
            "species promotion."
        ),
        "models": {},
    }
    tabular_count = len(TABULAR_FEATURES)
    lidar_count = len(LIDAR_FEATURES)
    image_count = len(IMAGE_FEATURES)
    groups = {
        "tabular_only": list(range(tabular_count)),
        "lidar_only": list(range(tabular_count, tabular_count + lidar_count)),
        "image_only": list(
            range(tabular_count + lidar_count, tabular_count + lidar_count + image_count)
        ),
        "fusion": list(range(tabular_count, tabular_count + lidar_count + image_count)),
        "all_features": list(range(tabular_count + lidar_count + image_count)),
    }
    for name, columns in groups.items():
        train = indices["train"]
        model = _fit_multinomial(matrix[train][:, columns], truth[train], len(classes))
        result["models"][name] = {}
        for split in ("validation", "test"):
            split_indices = indices[split]
            probabilities = _predict_proba(model, matrix[split_indices][:, columns])
            result["models"][name][split] = {
                **_metrics(truth[split_indices], probabilities.argmax(axis=1), classes),
                "confidence": _confidence_metrics(probabilities, truth[split_indices]),
            }
    city_values = sorted(set(cities))
    if len(city_values) >= 2:
        source, target = city_values[0], city_values[1]
        source_indices = [index for index, city in enumerate(cities) if city == source]
        target_indices = [index for index, city in enumerate(cities) if city == target]
        result["city_transfer"] = {}
        for name, columns in groups.items():
            model = _fit_multinomial(
                matrix[source_indices][:, columns], truth[source_indices], len(classes)
            )
            probabilities = _predict_proba(model, matrix[target_indices][:, columns])
            result["city_transfer"][name] = {
                "train_city": source,
                "test_city": target,
                **_metrics(truth[target_indices], probabilities.argmax(axis=1), classes),
                "confidence": _confidence_metrics(probabilities, truth[target_indices]),
            }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments.

    Parameters
    ----------
    argv : list of str or None
        Arguments. ``None`` uses ``sys.argv``.

    Returns
    -------
    argparse.Namespace
        Parsed benchmark arguments.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--vancouver-cache", type=Path, required=True)
    parser.add_argument("--surrey-vrt", type=Path, required=True)
    parser.add_argument("--cities", nargs="+", default=["vancouver_2022", "surrey_2025"])
    parser.add_argument("--sample-per-class", type=int, default=250)
    parser.add_argument("--seed", type=int, default=77)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Run the remote-sensing benchmark.

    Parameters
    ----------
    argv : list of str or None
        Arguments. ``None`` uses ``sys.argv``.

    Returns
    -------
    int
        Zero on success.
    """
    run(parse_args(argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
