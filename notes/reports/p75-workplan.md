# Tree species/genus PoC — one-page workplan

**For:** Andrew Almas / Diamond Head / BC Hydro Tree Mapping Project  
**Status:** scoped, not started  
**Prepared:** 2026-12-12

## Objective

A focused, independently validated proof of concept for:

1. conifer / deciduous / unknown;
2. selected operational genera (ash, maple, cherry, oak, cedar, Douglas-fir, alder);
3. Bigleaf maple and red alder as targeted classes if support allows.

No blanket >90% or species-level guarantee.

## Workplan

| When | Work | Output |
| --- | --- | --- |
| Dec 15–19 | Confirm class hierarchy, data owners, licences | signed scope/data request |
| Jan 5–16 | Inventory/imagery/LiDAR intake; taxonomy crosswalk; spatial blocks | data-quality report; training table |
| Jan 5–16 | Refresh conifer/deciduous baseline | confusion matrices, CIs, calibration |
| Jan 19–Feb 6 | Selected-genus experiment | genus model card/report |
| Jan 19–Feb 20 | Independent candidate audit | 500 labels; audit report |
| Feb 23–Mar 6 | Integration/decision | demo/report; promote or stay neutral |

Assumes data by **Jan 9, 2027**. Later data means descope to conifer/deciduous QA.

## Data needed

- Public inventories with genus/species, including Burnaby/Coquitlam if available.
- LiDAR/CHM dates and products.
- Orthophoto date, resolution, and bands; 4-band/NIR if available.
- Independent candidate-validation labels or a reviewer commitment.
- Protected/ESA/development-constraint layer (Andrew; separate workstream).
- Confirmed priority list: which genera/species matter for operations.

## Acceptance

- 500 m spatial-block and city holdouts, no tree/chip leakage.
- Confusion matrix, per-class precision/recall/F1 with 95% intervals, support, Brier and
  reliability.
- Independent candidate audit, with at least 10% double-labelled and adjudicated.
- Unknown/abstain displayed; no forced species.
- No candidate species UI until the audit gate.

## Not included

Field validation, ownership, private-tree census, survival, monetary valuation, or a
protected-area layer. Those need separate agreements and data.
