# P78 segmentation sensitivity and valuation-input audit

Parent issue: #346
Branch: `feature/p78-segmentation-sensitivity`
Status: complete

## Goal

Quantify how existing LiDAR crown-segmentation choices affect height, crown area, crown
volume, carbon, and downstream valuation inputs using current Vancouver off-inventory
products.

## Scope

- Compare documented segmentation variants and recall/candidate-count trade-offs.
- Compare polygon footprint area with the candidate table's equivalent crown area.
- Recompute attribute envelopes and candidate totals from existing products.
- Quantify confidence/support filtering and existing human-audit precision evidence.
- Report stable versus method-sensitive inputs.
- No new segmentation model, monetary valuation engine, canonical data change, tag, or
  release.

## Tasks

- [ ] P78.1 Variant and candidate-product audit
- [ ] P78.2 Polygon/area and attribute sensitivity report
- [ ] P78.3 Docs/tests/PR and approval gate
