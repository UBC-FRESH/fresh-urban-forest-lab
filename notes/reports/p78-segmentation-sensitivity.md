# P78 segmentation sensitivity and valuation-input audit

Status: implementation complete; PR #347 open for approval.

## Segmentation variants

Existing P32 experiments on the fixed 1,000-tree sample:

| Variant | Detected crowns | Public-tree recall | 95% CI |
| --- | ---: | ---: | --- |
| baseline | 528,812 | 76.6% | 73.9–79.1% |
| variable-1 | 413,981 | 63.8% | 60.8–66.7% |
| variable-2 | 696,362 | 71.3% | 68.4–74.0% |
| peak-location | 527,824 | 71.3% | 68.4–74.0% |

The baseline remains the strongest public-tree recall. Larger windows reduce crowns and
recall; smaller windows over-segment; peak-location does not improve matching.

## Current candidate products

- 335,471 candidates.
- 333,752 crown polygons; 1,719 candidates have no polygon.
- 336,346 point-support rows.
- Confidence ≥0.5: 209,578; ≥0.6: 129,312; ≥0.7: 76,134.
- Point support ≥500: 287,925; ≥1,000: 237,109; ≥2,000: 173,182.

The human tree/non-tree audit is 78.18% strict precision (95% 71.1–84.7%) and 75.89%
conservative precision (68.8–82.6%). This is not a species or valuation audit.

## Polygon area sensitivity

Polygon area is approximated in local metres from WGS84.

- Median polygon/candidate area ratio: **0.993**.
- p90 ratio: 0.993; p95: 1.016.
- 446 polygons are >1.5× the candidate area; 1,606 are <0.67×.
- Polygon area total: 30,012,583 m².
- Candidate equivalent-area total: 28,142,004 m².
- Difference: **+1,870,579 m²**.
- Largest outliers: 940,360 m² and 882,729 m² polygons for candidate areas of 84 m² and
  80 m², respectively.

The polygon layer therefore contains severe overreach artifacts despite the median agreement.
It must not be used for area totals or valuation inputs without an explicit polygon-area QA
filter. The candidate equivalent-radius area remains the safer current input.

## Attribute envelopes

The current candidate-table screening envelopes are:

- height: ±20%;
- crown radius: ±25%;
- DBH: ±35%;
- crown volume: ±50%;
- carbon: ±50%.

These are fixed screening envelopes, not calibrated confidence intervals. Current totals are
screening candidate-table totals, not a total-tree inventory.

## Valuation-input conclusion

No monetary valuation engine or i-Tree benefit-transfer engine is present. The available
inputs are height, crown area, crown volume, carbon, and shade proxies. Polygon area is
method-sensitive and currently unsafe for valuation totals without QA. Any appraisal must
state its method, parameters, and uncertainty separately.

## Reproduction

```bash
PYTHONPATH=src:scripts python scripts/build_segmentation_sensitivity.py \
  --dataset /path/to/data/processed/vancouver_2022 \
  --out /path/to/notes/reports/p78-segmentation-sensitivity.json
```

## Limits

- Existing CHM/watershed products only; no field-measured crowns.
- Polygon area uses a local metre approximation.
- No monetary valuation, ownership, survival, or field-validation claim.
- No canonical data, demo, tag, or release change.
