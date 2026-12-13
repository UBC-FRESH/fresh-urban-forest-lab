# P77 existing-data LiDAR/imagery genus benchmark

Status: implementation complete; PR #345 open for approval.

## Data and features

- Existing Vancouver/Surrey processed inventories.
- 250 records per genus per city requested; 3,311 usable samples after CHM coverage
  filtering (189 LiDAR windows lacked sufficient finite values).
- Seven target genera; 500 m spatial blocks; 894 blocks.
- LiDAR/CHM features: height distribution, canopy fractions, inner/outer crown means.
- RGB orthophoto features: channel moments, percentiles, greenness, brightness, texture.
- No NIR/4-band signal was available in the existing benchmark.

## Spatial test results

| Model | Test accuracy | Balanced accuracy | Macro-F1 | Mean confidence |
| --- | ---: | ---: | ---: | ---: |
| Inventory attributes | 32.2% | 31.4% | 0.247 | 0.166 |
| LiDAR/CHM only | 25.9% | 24.7% | 0.178 | 0.176 |
| RGB imagery only | 30.6% | 30.0% | 0.251 | 0.191 |
| LiDAR + RGB fusion | **34.8%** | **33.6%** | **0.286** | 0.202 |
| All features diagnostic | 41.6% | 39.2% | 0.358 | 0.212 |

The all-features row includes inventory attributes and is therefore a diagnostic upper-ish
baseline, not an independent remote-sensing result. The remote-sensing fusion result is
34.8% test accuracy.

## City transfer

Train Surrey, test Vancouver:

- Inventory attributes: 14.1% accuracy
- LiDAR/CHM only: 14.6%
- RGB imagery only: 21.4%
- LiDAR + RGB fusion: 21.4%
- All-features diagnostic: 21.0%

Transfer is weak across all feature groups.

## Calibration and abstention

No model produced a confidence above 0.60 for the validation/test samples in the spatial
benchmark; the abstention rate at that threshold was 100%. The models are not calibrated
enough to support high-confidence genus labels. A forced genus label would be misleading.

## Interpretation

This is a **negative/limited result**:

- Existing CHM and RGB features improve over the same-sample inventory-attribute baseline
  only modestly (34.8% vs 32.2% for remote-sensing fusion versus tabular).
- The strongest result is the all-features diagnostic, but it includes inventory attributes
  and is not an independent candidate model.
- City transfer is poor.
- Confidence is too low for high-confidence genus assignment.

Therefore the result does **not** justify candidate-species promotion or a species-level
claim. A next genus attempt would need better crown features, calibrated probabilities,
NIR/4-band imagery if available, and independent candidate validation.

## Reproduction

```bash
cd /path/to/fresh-urban-forest-lab
PYTHONPATH=/path/to/src:/path/to/scripts python \
  /path/to/scripts/build_remote_sensing_genus_benchmark.py \
  --dataset /path/to/data/processed \
  --out /path/to/notes/reports/p77-remote-sensing-genus-benchmark.json \
  --vancouver-cache /path/to/data/raw/imagery_cache/vancouver_2022 \
  --surrey-vrt /path/to/data/processed/surrey_2025/fullres.vrt \
  --sample-per-class 250 --seed 77
```

## Limits

- Inventory labels, not off-inventory candidate labels.
- RGB only; no NIR/4-band data.
- Existing CHM products are not a calibrated per-tree point-cloud segmentation.
- No field validation, precision/recall claim, ownership, survival, or canonical change.
