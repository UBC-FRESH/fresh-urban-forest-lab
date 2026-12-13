# P76 existing-data genus benchmark

Status: implementation complete; PR #343 open for approval.

## Data support

- Vancouver + Surrey processed inventories.
- 149,658 records with complete height, crown width, DBH, and crown ratio.
- Seven target genera:
  - Acer 64,095
  - Prunus 34,978
  - Fraxinus 17,338
  - Quercus 16,101
  - Thuja 10,448
  - Pseudotsuga 5,264
  - Alnus 1,434
- 1,279 spatial blocks at 500 m.

## Spatial benchmark

70/15/15 split by 500 m block. Model: class-weighted multinomial logistic regression on
inventory height, log height, crown width, DBH, and crown ratio.

| Metric | Validation | Test |
| --- | ---: | ---: |
| Accuracy | 25.2% | **22.6%** |
| Balanced accuracy | 37.9% | **32.8%** |
| Macro-F1 | 0.225 | **0.191** |

Per-class test results:

| Genus | Support | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: |
| Acer | 9,888 | 0.00 | 0.00 | 0.00 |
| Prunus | 5,378 | 0.52 | 0.60 | 0.55 |
| Fraxinus | 2,670 | 0.14 | 0.46 | 0.21 |
| Quercus | 2,804 | 0.00 | 0.00 | 0.00 |
| Thuja | 1,240 | 0.61 | 0.46 | 0.53 |
| Pseudotsuga | 692 | 0.00 | 0.00 | 0.00 |
| Alnus | 182 | 0.02 | 0.77 | 0.04 |

City transfer (train Surrey, test Vancouver): accuracy **2.7%**, balanced accuracy 15.0%,
macro-F1 0.026.

## Interpretation

This is a negative result for inventory attributes alone: height, crown, DBH, and crown
ratio do not separate these genera. Quercus and Pseudotsuga were never predicted, and Acer
collapsed. The experiment confirms that the genus PoC needs actual LiDAR/CHM and imagery
features, not just inventory tabular attributes, and still needs independent validation.

The result is not an off-inventory candidate model and must not be used to promote species
in the demo.

## Reproduction

```bash
PYTHONPATH=src:scripts python scripts/build_species_benchmark.py \
  --dataset /srv/shared-data/gep/ws4/fresh-urban-forest-lab/data/processed \
  --out notes/reports/p76-genus-benchmark.json \
  --cities vancouver_2022 surrey_2025 \
  --min-support 500 --seed 76
```

## Limits

- Inventory labels are public-tree records, not private-tree labels.
- Inventory attributes are not independent predictors.
- No LiDAR or orthophoto features; no candidate validation.
- No canonical data, demo, tag, or release change.
