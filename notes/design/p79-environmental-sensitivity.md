# P79 environmental sensitivity layer integration plan

Parent issue: #348
Branch: `feature/p79-environmental-sensitivity-plan`
Status: pr-open

## Decision

Start with a **private technical staging integration only**. The package is explicitly not
cleared for operational use or redistribution, all 97 source licences are unverified, legal
status is unassessed, confidence is unrated, and sensitive-species restrictions require
review.

No public API, UI, canonical data, tag, or release change is allowed in this phase.

## Product-role decision

This is a **partner planning/context layer**, not a core FRESH model input. It does not
improve tree detection, species classification, segmentation, or valuation. Its initial role
is private review and soft flags for BC Hydro siting/routing and, later, optionally planting
scenario review. It is not a hard exclusion mask.

## Goals

1. Preserve source provenance and draft/review status.
2. Produce city-clipped private derivatives for Vancouver, Surrey, Burnaby, and Coquitlam.
3. Provide a compact private map/tile derivative rather than exposing the 2.5 GB GeoPackage.
4. Compute descriptive context intersections with existing tree candidates without merging
   populations.
5. Define a promotion gate for any later public or partner-facing use.

## Workstreams

### P79.1 Source, licence, and sensitive-record gate

- Obtain source-custodian confirmation for all 97 sources or exclude unresolved records.
- Review sensitive-species disclosure restrictions and remove/restrict records as required.
- Confirm source currency, designation meaning, and whether any record is legally
  prohibitive, advisory, or informational.
- Resolve the missing `Provisional_Parks_NOT_APPROVED` package or explicitly exclude it.
- Deliverable: source decision register with approved/hold/excluded records.

### P79.2 Canonical private staging

- Read the three GeoPackage layers without changing source fields.
- Add the staging fields in `notes/reference/environmental-sensitivity-data-contract.md`.
- Validate CRS, geometry type, feature IDs, nulls, duplicates, and geometry validity.
- Preserve the original package externally; write only compact derivatives to the dataset.
- Deliverable: private staged GeoPackage/GeoJSON and QA report.

### P79.3 City derivatives and web performance

- Clip to each current app boundary in EPSG:3005.
- Preserve category/source/designation fields; do not dissolve across sources.
- Build topology-safe simplified vector tiles or PMTiles per city.
- Keep original geometry available only if the licence review permits it.
- Deliverable: private city tile/GeoJSON derivatives and coverage summary.

### P79.4 Candidate context intersections

The first fit test found 43,233 Vancouver, 63,947 Surrey, 244,943 Burnaby, and 29,643
Coquitlam candidates in at least one clipped category. These are descriptive review signals,
not identity or area claims. The candidate layer and sensitivity polygons both overlap and
remain screening/draft products.

- Intersect off-inventory candidate points or equivalent-radius areas with each category.
- Do not use P78 crown polygons for area totals.
- Keep significant-tree points separate from official inventory and off-inventory
  candidates.
- Report counts and overlap area by city/category/source with the overlap caveat.
- Deliverable: separate context table; no candidate mutation or identity merge.

### P79.5 Private API/UI capability

- Add `has_environmental_sensitivity` only for staged private datasets.
- Add summary and tile/GeoJSON routes behind the capability flag.
- Default the layer off; use a distinct visual style and source/date/draft legend.
- Candidate popups may show context categories, but must state that legal status is not
  assessed and the layer is not a routing or clearance decision.
- Deliverable: private operator UI; no public exposure.

### P79.6 QA and promotion gate

- Geometry validity and topology checks.
- Source/category/jurisdiction coverage and city clipping checks.
- Duplicate and overlap accounting.
- Licence and sensitive-record review status.
- Performance and tile-size checks.
- Explicit review of every caveat and non-claim.
- Deliverable: promotion/no-promotion decision.

## Proposed repository map

| Work | Location |
| --- | --- |
| Staging/QA model | `src/fresh_urban_forest/environmental_sensitivity.py` |
| Package audit | `scripts/audit_environmental_sensitivity_package.py` |
| City derivative builder | `scripts/build_environmental_sensitivity.py` |
| Candidate intersection | `scripts/intersect_environmental_sensitivity.py` |
| API capability/routes | `src/fresh_urban_forest/service.py` |
| Private UI | `src/fresh_urban_forest/web/static/` |
| Tests | `tests/test_environmental_sensitivity.py`, `tests/test_service_environmental_sensitivity.py` |
| Docs | `docs/reference/environmental-sensitivity.rst` |

No implementation code is added in this planning phase.

## Acceptance criteria

- Every retained feature has provenance, category, review status, licence status, and
  geometry QA status.
- No unresolved licence or sensitive-record issue is exposed publicly.
- City derivatives are clipped and performance-tested.
- Overlap is never presented as unique area.
- Candidate intersections remain separate and descriptive.
- No legal clearance, prohibition, ownership, absence, or routing claim.
- Public/partner promotion requires a separate approval gate.

## RACI

| Activity | Greg/agent | Andrew | Source custodians / BC Hydro |
| --- | --- | --- | --- |
| Package staging and QA | R/A | C | C |
| Licence and sensitive-record review | C | R/A | C |
| Designation/legal interpretation | C | R | A |
| Candidate context integration | R/A | C | C |
| Operational use decision | C | R | A |

R = responsible, A = accountable, C = consulted.

## Risks and stop conditions

- **97/97 licences unverified:** no public or partner redistribution.
- **Sensitive species:** exclude or restrict records before any map derivative.
- **Legal status unassessed:** never label a feature prohibited/approved without review.
- **Intentional overlaps:** never sum source areas as unique.
- **Missing provisional parks:** do not substitute another parks layer.
- **Province-wide source:** do not expose unclipped data in city apps.
- **2.5 GB source:** do not ship raw GeoPackage through the web API.
- **No infrastructure/outage data:** do not claim conflict or routing analysis.

## Non-claims

No ownership, legal clearance, development approval, removal probability, absence of
sensitivity, infrastructure-conflict conclusion, survival, or field-validation claim.
