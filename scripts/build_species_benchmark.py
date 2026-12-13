"""Build an existing-data taxonomy audit and inventory-attribute genus benchmark.

This script uses only the processed public inventories already in the workspace. It is a
label-support and inventory-attribute separability benchmark, not an off-inventory candidate
model. It does not modify canonical data or the demo.
"""

from __future__ import annotations

import argparse
import gzip
import json
import math
import random
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np
from pyproj import Transformer
from scipy.optimize import minimize
from scipy.special import logsumexp

TARGET_GENERA = (
    "Acer",
    "Fraxinus",
    "Prunus",
    "Quercus",
    "Thuja",
    "Pseudotsuga",
    "Alnus",
)
FEATURE_NAMES = (
    "height_m",
    "log_height",
    "crown_width_m",
    "dbh_cm",
    "crown_ratio",
)


def _read_records(dataset: Path, cities: tuple[str, ...]) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for city in cities:
        path = dataset / city / "map_trees.json.gz"
        if not path.is_file():
            continue
        with gzip.open(path, "rt", encoding="utf-8") as handle:
            payload = json.load(handle)
        for feature in payload.get("features", []):
            properties = feature.get("properties", {})
            coordinates = feature.get("geometry", {}).get("coordinates", [])
            if len(coordinates) < 2:
                continue
            genus = str(properties.get("genus", "")).strip().title()
            if genus not in TARGET_GENERA:
                continue
            if properties.get("status", "alive") != "alive":
                continue
            values = []
            for field in ("height", "crown_width", "dbh_cm", "crown_ratio"):
                value = properties.get(field)
                try:
                    values.append(float(value))
                except (TypeError, ValueError):
                    values.append(math.nan)
            if any(not math.isfinite(value) for value in values):
                continue
            records.append(
                {
                    "tree_id": str(properties.get("tree_id", "")),
                    "city": city,
                    "genus": genus,
                    "lon": float(coordinates[0]),
                    "lat": float(coordinates[1]),
                    "height_m": values[0],
                    "crown_width_m": values[1],
                    "dbh_cm": values[2],
                    "crown_ratio": values[3],
                    "measured": properties.get("measured", {}),
                }
            )
    return records


def _fit_multinomial(
    matrix: np.ndarray,
    labels: np.ndarray,
    class_count: int,
    *,
    l2: float = 1.0,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Fit a standardized weighted multinomial logistic model."""
    means = matrix.mean(axis=0)
    scales = matrix.std(axis=0)
    scales[scales == 0] = 1.0
    standardized = (matrix - means) / scales
    design = np.column_stack([standardized, np.ones(len(standardized))])
    counts = np.bincount(labels, minlength=class_count).astype(np.float64)
    weights = np.where(counts > 0, len(labels) / (class_count * counts), 0.0)
    sample_weights = weights[labels]
    one_hot = np.eye(class_count)[labels]

    def objective(flat: np.ndarray) -> tuple[float, np.ndarray]:
        coefficients = flat.reshape(class_count, design.shape[1])
        logits = design @ coefficients.T
        log_probs = logits - logsumexp(logits, axis=1, keepdims=True)
        weighted_log_likelihood = np.sum(sample_weights * np.sum(one_hot * log_probs, axis=1))
        loss = -float(weighted_log_likelihood / sample_weights.sum())
        loss += 0.5 * l2 * float(np.sum(coefficients[:, :-1] ** 2))
        probs = np.exp(log_probs)
        delta = (probs - one_hot) * sample_weights[:, None] / sample_weights.sum()
        gradient = delta.T @ design
        gradient[:, :-1] += l2 * coefficients[:, :-1]
        return loss, gradient.ravel()

    initial = np.zeros(class_count * design.shape[1])
    result = minimize(
        objective,
        initial,
        method="L-BFGS-B",
        jac=True,
        options={"maxiter": 500},
    )
    coefficients = result.x.reshape(class_count, design.shape[1])
    return coefficients, means, scales


def _predict(
    model: tuple[np.ndarray, np.ndarray, np.ndarray],
    matrix: np.ndarray,
) -> np.ndarray:
    coefficients, means, scales = model
    standardized = (matrix - means) / scales
    design = np.column_stack([standardized, np.ones(len(standardized))])
    return np.argmax(design @ coefficients.T, axis=1)


def _metrics(truth: np.ndarray, predicted: np.ndarray, classes: tuple[str, ...]) -> dict[str, Any]:
    size = len(classes)
    matrix = np.zeros((size, size), dtype=int)
    for actual, guess in zip(truth, predicted, strict=True):
        matrix[int(actual), int(guess)] += 1
    precision: list[float] = []
    recall: list[float] = []
    f1: list[float] = []
    for index in range(size):
        true_positive = matrix[index, index]
        predicted_total = matrix[:, index].sum()
        actual_total = matrix[index, :].sum()
        p = true_positive / predicted_total if predicted_total else 0.0
        r = true_positive / actual_total if actual_total else 0.0
        precision.append(float(p))
        recall.append(float(r))
        f1.append(float(2 * p * r / (p + r)) if p + r else 0.0)
    accuracy = float(np.trace(matrix) / max(matrix.sum(), 1))
    return {
        "accuracy": round(accuracy, 4),
        "balanced_accuracy": round(float(np.mean(recall)), 4),
        "macro_f1": round(float(np.mean(f1)), 4),
        "confusion_matrix": matrix.tolist(),
        "classes": list(classes),
        "support": [int(matrix[index, :].sum()) for index in range(size)],
        "precision": [round(value, 4) for value in precision],
        "recall": [round(value, 4) for value in recall],
        "f1": [round(value, 4) for value in f1],
    }


def run(args: argparse.Namespace) -> dict[str, Any]:
    """Run the taxonomy and genus benchmark.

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
    if not records:
        raise RuntimeError("no matching inventory records")
    transformer = Transformer.from_crs("EPSG:4326", "EPSG:32610", always_xy=True)
    for record in records:
        east, north = transformer.transform(record["lon"], record["lat"])
        record["block"] = f"{math.floor(east / 500)}:{math.floor(north / 500)}"
    class_counts = Counter(record["genus"] for record in records)
    classes = tuple(
        genus for genus, count in class_counts.most_common() if count >= args.min_support
    )
    if len(classes) < 2:
        raise RuntimeError("fewer than two classes meet minimum support")
    records = [record for record in records if record["genus"] in classes]
    class_index = {name: index for index, name in enumerate(classes)}
    blocks = sorted({record["block"] for record in records})
    random.Random(args.seed).shuffle(blocks)
    train_end = int(len(blocks) * 0.70)
    validation_end = int(len(blocks) * 0.85)
    split_blocks = {
        "train": set(blocks[:train_end]),
        "validation": set(blocks[train_end:validation_end]),
        "test": set(blocks[validation_end:]),
    }
    matrices: dict[str, list[list[float]]] = {"train": [], "validation": [], "test": []}
    labels: dict[str, list[int]] = {"train": [], "validation": [], "test": []}
    split_counts: dict[str, Counter[str]] = {
        "train": Counter(),
        "validation": Counter(),
        "test": Counter(),
    }
    for record in records:
        split = next(
            (name for name, values in split_blocks.items() if record["block"] in values),
            "test",
        )
        matrices[split].append(
            [
                record["height_m"],
                math.log1p(max(record["height_m"], 0)),
                record["crown_width_m"],
                record["dbh_cm"],
                record["crown_ratio"],
            ]
        )
        labels[split].append(class_index[record["genus"]])
        split_counts[split][record["genus"]] += 1
    train_x = np.asarray(matrices["train"], dtype=np.float64)
    train_y = np.asarray(labels["train"], dtype=int)
    model = _fit_multinomial(train_x, train_y, len(classes))
    result: dict[str, Any] = {
        "schema_version": "fresh-urban-forest.species-genus-benchmark.v1",
        "phase": "P76",
        "cities": list(args.cities),
        "record_count": len(records),
        "classes": list(classes),
        "class_counts": {name: int(class_counts[name]) for name in classes},
        "excluded_classes": {
            name: int(count) for name, count in class_counts.items() if name not in classes
        },
        "spatial_block_m": 500,
        "spatial_blocks": len(blocks),
        "split_counts": {name: dict(counts) for name, counts in split_counts.items()},
        "features": list(FEATURE_NAMES),
        "feature_caveat": "Inventory attributes only; this is not an independent candidate model.",
        "evaluation": {},
    }
    for split in ("validation", "test"):
        truth = np.asarray(labels[split], dtype=int)
        predicted = _predict(model, np.asarray(matrices[split], dtype=np.float64))
        result["evaluation"][split] = _metrics(truth, predicted, classes)
    # City transfer: train Vancouver, test Surrey.
    city_names = sorted({record["city"] for record in records})
    if len(city_names) >= 2:
        source, target = city_names[0], city_names[1]
        source_records = [record for record in records if record["city"] == source]
        target_records = [record for record in records if record["city"] == target]
        source_x = np.asarray(
            [
                [
                    record["height_m"],
                    math.log1p(max(record["height_m"], 0)),
                    record["crown_width_m"],
                    record["dbh_cm"],
                    record["crown_ratio"],
                ]
                for record in source_records
            ],
            dtype=np.float64,
        )
        target_x = np.asarray(
            [
                [
                    record["height_m"],
                    math.log1p(max(record["height_m"], 0)),
                    record["crown_width_m"],
                    record["dbh_cm"],
                    record["crown_ratio"],
                ]
                for record in target_records
            ],
            dtype=np.float64,
        )
        source_y = np.asarray([class_index[record["genus"]] for record in source_records])
        target_y = np.asarray([class_index[record["genus"]] for record in target_records])
        city_model = _fit_multinomial(source_x, source_y, len(classes))
        city_pred = _predict(city_model, target_x)
        result["city_transfer"] = {
            "train_city": source,
            "test_city": target,
            **_metrics(target_y, city_pred, classes),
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
    parser.add_argument("--cities", nargs="+", default=["vancouver_2022", "surrey_2025"])
    parser.add_argument("--min-support", type=int, default=500)
    parser.add_argument("--seed", type=int, default=76)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Run the benchmark command.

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
