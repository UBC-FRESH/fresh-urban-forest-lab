"""Audit existing LiDAR crown-segmentation and valuation-input sensitivity.

The script reads the current Vancouver off-inventory products and produces a sensitivity
report. It does not build a new segmentation model, compute monetary valuation, or modify
canonical data.
"""

from __future__ import annotations

import argparse
import gzip
import json
import math
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np

VARIANT_COUNTS = {
    "baseline": 528812,
    "variable-1": 413981,
    "variable-2": 696362,
    "peak-location": 527824,
}


def _read_json(path: Path) -> Any:  # noqa: ANN401
    if path.suffix == ".gz":
        with gzip.open(path, "rt", encoding="utf-8") as handle:
            return json.load(handle)
    return json.loads(path.read_text(encoding="utf-8"))


def _quantiles(values: list[float]) -> dict[str, float]:
    if not values:
        return {}
    ordered = sorted(values)

    def at(fraction: float) -> float:
        index = min(len(ordered) - 1, max(0, round(fraction * (len(ordered) - 1))))
        return round(ordered[index], 3)

    return {
        "min": round(ordered[0], 3),
        "p10": at(0.10),
        "median": round(float(np.median(ordered)), 3),
        "p90": at(0.90),
        "p95": at(0.95),
        "max": round(ordered[-1], 3),
        "mean": round(float(np.mean(ordered)), 3),
    }


def _ring_area_m2(coordinates: list[list[float]]) -> float:
    points = np.asarray(coordinates, dtype=np.float64)
    if points.ndim != 2 or points.shape[1] < 2 or len(points) < 3:
        return 0.0
    longitude = points[:, 0]
    latitude = points[:, 1]
    longitude_origin = float(longitude.mean())
    latitude_origin = float(latitude.mean())
    east = (longitude - longitude_origin) * 111_320.0 * math.cos(math.radians(latitude_origin))
    north = (latitude - latitude_origin) * 110_540.0
    return float(abs(np.sum(east * np.roll(north, -1) - np.roll(east, -1) * north)) / 2.0)


def _geometry_area_m2(geometry: dict[str, Any]) -> float | None:
    kind = geometry.get("type")
    coordinates = geometry.get("coordinates")
    if kind == "Polygon" and isinstance(coordinates, list):
        exterior = _ring_area_m2(coordinates[0]) if coordinates else 0.0
        holes = sum(_ring_area_m2(ring) for ring in coordinates[1:])
        return max(exterior - holes, 0.0)
    if kind == "MultiPolygon" and isinstance(coordinates, list):
        total = 0.0
        for polygon in coordinates:
            if not polygon:
                continue
            exterior = _ring_area_m2(polygon[0])
            holes = sum(_ring_area_m2(ring) for ring in polygon[1:])
            total += max(exterior - holes, 0.0)
        return total
    return None


def _variant_table(dataset: Path) -> list[dict[str, Any]]:
    baseline = _read_json(dataset / "off_inventory_validation.json")["public_tree_recall"]
    variants = {
        "baseline": baseline,
        "variable-1": _read_json(dataset / "off_inventory_validation_var.json"),
        "variable-2": _read_json(dataset / "off_inventory_validation_var2.json"),
        "peak-location": _read_json(dataset / "off_inventory_validation_peak.json"),
    }
    rows = []
    for name, payload in variants.items():
        rows.append(
            {
                "variant": name,
                "detected_crowns": VARIANT_COUNTS[name],
                "sample_size": payload["sample_size"],
                "hit_count": payload["hit_count"],
                "recall": payload["recall"],
                "wilson_low": payload["wilson_low"],
                "wilson_high": payload["wilson_high"],
                "median_match_distance_m": payload["nearest_distance_p50_m"],
                "p95_match_distance_m": payload["nearest_distance_p95_m"],
            }
        )
    return rows


def _attribute_totals(features: list[dict[str, Any]]) -> dict[str, float]:
    fields = (
        "height_m",
        "height_low_m",
        "height_high_m",
        "crown_area_m2",
        "crown_radius_m",
        "dbh_cm",
        "crown_volume_m3",
        "crown_volume_low_m3",
        "crown_volume_high_m3",
        "carbon_kg",
        "carbon_low_kg",
        "carbon_high_kg",
    )
    totals: dict[str, float] = dict.fromkeys(fields, 0.0)
    for feature in features:
        properties = feature.get("properties", {})
        for field in fields:
            value = properties.get(field)
            if isinstance(value, (int, float)):
                totals[field] += float(value)
    return {field: round(value, 3) for field, value in totals.items()}


def run(args: argparse.Namespace) -> dict[str, Any]:
    """Run the sensitivity audit.

    Parameters
    ----------
    args : argparse.Namespace
        Parsed arguments.

    Returns
    -------
    dict
        Sensitivity report.
    """
    dataset = args.dataset
    candidate_payload = _read_json(dataset / "off_inventory.geojson.gz")
    features = candidate_payload.get("features", [])
    polygons = _read_json(dataset / "off_inventory_crown_polygons.geojson.gz").get("features", [])
    support = _read_json(dataset / "off_inventory_point_support.json.gz")
    summary = _read_json(dataset / "off_inventory.json")
    city_metrics = _read_json(dataset / "off_inventory_city_metrics.json")
    human = _read_json(dataset / "off_inventory_human_scores.json")
    filtered = _read_json(dataset / "off_inventory_audit_scores_filtered.json")
    by_id = {
        str(feature.get("properties", {}).get("candidate_id")): feature for feature in features
    }
    area_ratios: list[float] = []
    polygon_areas: list[float] = []
    candidate_areas: list[float] = []
    area_rows: list[dict[str, Any]] = []
    unsupported_geometries = 0
    for feature in polygons:
        properties = feature.get("properties", {})
        candidate_id = str(properties.get("candidate_id"))
        candidate = by_id.get(candidate_id)
        polygon_area = _geometry_area_m2(feature.get("geometry", {}))
        if polygon_area is None:
            unsupported_geometries += 1
            continue
        polygon_areas.append(polygon_area)
        if candidate is None:
            continue
        candidate_area = candidate.get("properties", {}).get("crown_area_m2")
        if not isinstance(candidate_area, (int, float)) or candidate_area <= 0:
            continue
        candidate_areas.append(float(candidate_area))
        ratio = polygon_area / float(candidate_area)
        area_ratios.append(ratio)
        area_rows.append(
            {
                "candidate_id": candidate_id,
                "polygon_area_m2": round(polygon_area, 3),
                "candidate_area_m2": round(float(candidate_area), 3),
                "ratio": round(ratio, 3),
                "confidence": properties.get("confidence"),
                "land_class": properties.get("land_class"),
            }
        )
    confidence_counts: dict[str, int] = {}
    for threshold in (0.5, 0.6, 0.7):
        confidence_counts[str(threshold)] = sum(
            float(feature["properties"].get("confidence", 0)) >= threshold for feature in features
        )
    support_counts: dict[str, int] = {}
    for threshold in (500, 1000, 2000):
        support_counts[str(threshold)] = sum(
            float(feature["properties"].get("point_count", 0)) >= threshold for feature in features
        )
    support_by_class = Counter(
        str(feature.get("properties", {}).get("support_class", "unknown")) for feature in features
    )
    land_counts = Counter(
        str(feature.get("properties", {}).get("land_class", "unknown")) for feature in features
    )
    report: dict[str, Any] = {
        "schema_version": "fresh-urban-forest.segmentation-sensitivity.v1",
        "phase": "P78",
        "dataset": str(dataset),
        "candidate_count": len(features),
        "polygon_count": len(polygons),
        "point_support_rows": len(support),
        "variant_comparison": _variant_table(dataset),
        "attribute_schema": summary.get("attribute_schema", {}),
        "attribute_totals": _attribute_totals(features),
        "city_metrics": city_metrics,
        "polygon_area_comparison": {
            "matched_polygon_count": len(area_ratios),
            "missing_polygons": max(len(features) - len(polygons), 0),
            "polygon_area_total_m2": round(float(sum(polygon_areas)), 3),
            "candidate_area_total_m2": round(float(sum(candidate_areas)), 3),
            "area_difference_total_m2": round(float(sum(polygon_areas) - sum(candidate_areas)), 3),
            "unsupported_geometry_count": unsupported_geometries,
            "polygon_area_m2": _quantiles(polygon_areas),
            "candidate_area_m2": _quantiles(candidate_areas),
            "polygon_to_candidate_area_ratio": _quantiles(area_ratios),
            "ratio_above_1_5": sum(value > 1.5 for value in area_ratios),
            "ratio_below_0_67": sum(value < 0.67 for value in area_ratios),
            "largest_polygon_outliers": sorted(
                area_rows, key=lambda row: row["ratio"], reverse=True
            )[:10],
            "note": "Polygon area is approximated with local metre conversion from WGS84.",
        },
        "confidence_counts": confidence_counts,
        "support_counts": support_counts,
        "support_class_counts": dict(support_by_class),
        "land_class_counts": dict(land_counts),
        "human_audit": human,
        "filtered_audit": filtered,
        "valuation_status": {
            "monetary_engine": False,
            "inputs": [
                "height",
                "crown_area",
                "crown_volume",
                "carbon",
                "shade proxies",
            ],
            "note": "These are screening inputs, not a tree appraisal.",
        },
        "caveats": [
            "Crown polygons are watershed segments, not field-measured boundaries.",
            "Attribute ranges are fixed screening envelopes, not calibrated confidence intervals.",
            "Crown area is summed and can overlap; it is not unique canopy area.",
            "No monetary valuation, ownership, survival, or field-validation claim.",
        ],
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments.

    Parameters
    ----------
    argv : list of str or None
        Arguments. ``None`` uses ``sys.argv``.

    Returns
    -------
    argparse.Namespace
        Parsed arguments.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Run the sensitivity audit.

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
