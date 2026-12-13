# P75 tree species/genus PoC implementation plan

Parent issue: #340
Branch: `feature/p75-species-plan`
Status: complete

## Decision

Proceed with a **hierarchical, inventory-supervised proof of concept**:

1. conifer / deciduous / unknown;
2. selected genera (ash, maple, cherry, oak, cedar, Douglas-fir, alder);
3. species only for targeted operational classes where label support and separability are
   demonstrated (initially Bigleaf maple and red alder).

This is not an LLM self-training project and not a species-level guarantee. The current
conifer/deciduous models are inventory-label screens, not validated off-inventory species
maps. Candidate species stay neutral or hidden until an independent candidate audit passes.

## Scope

### In scope

- Intake and taxonomy crosswalk for public inventory labels.
- Conifer/deciduous baseline refresh with 500 m spatial-block and city holdouts.
- Selected-genus experiment using LiDAR/CHM structure and orthophoto chips.
- Independent candidate audit protocol and sample.
- Calibrated probabilities, confusion matrices, per-class confidence intervals, and support.
- A reproducible report and demo integration only after the gate.
- A spatial/representation review for infrastructure and planning audiences.

### Out of scope

- A guaranteed >90% accuracy target.
- Species-level mapping for rare or unsupported taxa.
- Field validation, ownership claims, private-tree census, survival, or valuation.
- Building the protected/ESA/development-constraint layer (Andrew owns this).
- An i-Tree/CTLA monetary valuation engine.
- Production promotion of unvalidated candidate species.

## Existing baseline

The current shipped evidence is:

- Structural inventory model: 84.1% accuracy; conifer precision 37.7%, recall 79.9%.
- Orthophoto CNN: 80.0% accuracy; conifer precision 84.4%, recall 75.2%.
- LiDAR-crown + image fusion: 81.9% accuracy; conifer precision 82.6%, recall 82.1%.
- Human tree/non-tree candidate audit: 78.2% tree-like precision; not species.
- CHM watershed segmentation: 528,812 crowns; 335,471 Vancouver off-inventory candidates;
  76.6% held-out public-tree recall at 5 m.

The 84.1% structural headline is dominated by deciduous and has low conifer precision. The
current demo intentionally hides candidate species for Surrey, Burnaby, and Coquitlam.

## Class hierarchy and minimum support

| Level | Classes | Minimum before modelling | Promotion rule |
| --- | --- | --- | --- |
| L1 | conifer / deciduous / unknown | Existing labels | Report; no species UI until candidate audit |
| L2 | selected genera | ≥1,000 labels, ≥20 spatial blocks, ≥2 cities if available | Report only if per-class support and calibrated metrics are adequate |
| L3 | targeted species | ≥300 labels and ≥10 blocks per class | Only if independently separable; otherwise unknown |

Initial L2 candidates: *Acer*, *Fraxinus*, *Prunus*, *Quercus*, *Thuja*, *Pseudotsuga*,
*Alnus*. Add taxa only after the taxonomy crosswalk and partner priorities are confirmed.

Known public-label scale:

- Vancouver: 184,152 records; Acer 41,973; Prunus 29,841; Fraxinus 7,960; Quercus 8,954;
  Thuja 6,203; Pseudotsuga 2,706; Bigleaf maple 1,212; red alder 489.
- Surrey: 100,969 records; Acer 22,123; Fraxinus 9,378; Prunus 5,137; Quercus 7,148; Alnus
  840.

These are public-inventory labels, not a private-tree census.

## Data contract

### Training labels

Required fields:

- `tree_id`, `city`, `lon`, `lat`
- `genus`, `species`, `common_name`
- `label_source`, `inventory_date`
- `height_m`, `dbh_cm`, `crown_width_m` (retain measured/imputed flags)
- `spatial_block_500m`, `city_holdout`
- `taxonomy_status` (`accepted`, `synonym`, `unknown`)

Rules:

- Inventory attributes are labels, not independent predictors. Do not train on
  inventory-derived height/crown fields and then claim an independent test.
- Use LiDAR/CHM-derived structure and image chips for model features.
- Keep measured/imputed flags and exclude or flag imputed labels in sensitivity analysis.
- Never train and test on the same tree or the same spatial block.

### Candidate audit

Required fields:

- `candidate_id`, `city`, `lon`, `lat`, `image_date`, `imagery_source`
- `labeler_id`, `label_date`, `independent` (true/false)
- `tree_present`, `genus`, `species`, `unknown`
- `confidence`, `notes`
- `double_label` (true/false), `adjudicated_class`

The audit sample is separate from training labels and never used to fit the classifier.

## Workstreams

### P75.1 Data intake, taxonomy, and benchmark

- Assemble public inventories and licenses.
- Crosswalk common name/genus/species to accepted taxonomy.
- Build 500 m blocks and city holdouts.
- Freeze a versioned training table and a data-quality report.
- Deliverable: `species_training_table.parquet`, taxonomy crosswalk, intake report.

### P75.2 Conifer/deciduous QA refresh

- Rebuild structural, image, and fusion baselines with current labels.
- Report confusion matrices, per-class precision/recall/F1, 95% intervals, Brier,
  reliability, support, and per-city results.
- Keep candidate species hidden until the audit gate.
- Deliverable: `conifer_deciduous_report_v2.json` and a short method note.

### P75.3 Selected-genus experiment

- Extract LiDAR/CHM structural features and image chips.
- Train a hierarchical classifier with an unknown/abstain class.
- Compare genus-only, image-only, structural-only, and fusion variants.
- Report per-class support and per-city performance; no rare-class promotion.
- Deliverable: `genus_report.json`, model card, confusion matrices.

### P75.4 Independent candidate audit

- Draw a stratified candidate sample across city, confidence, land context, and predicted
  class.
- Target **500 completed labels**; double-label at least 10% and adjudicate disagreements.
- Report tree/non-tree and genus/species confusion with Wilson intervals.
- Do not use candidate labels to train the first model.
- Deliverable: `candidate_species_audit.json`, label manifest, audit report.

### P75.5 Integration and workplan

- Add species fields only behind a capability flag.
- Show unknown/neutral where confidence or validation is insufficient.
- Review spatial representations: heatmaps, grids, individual crown polygons, conflict
  overlays.
- Deliverable: demo capability, user-facing caveats, partner report.

## Validation design

- 500 m spatial blocks; 20% held out.
- Leave-one-city-out when at least two labelled cities exist.
- Group by source image/tile to avoid chip leakage.
- Calibrate probabilities; report reliability and Brier score.
- Bootstrap or Wilson intervals with class support.
- Separate inventory-label validation from candidate validation.
- Report per-city and per-stratum heterogeneity; do not pool away domain shift.
- No accuracy claim without support and an independent test.

## Candidate promotion gate

A species/genus layer may be shown only if all are true:

1. Independent candidate audit completed.
2. Per-class lower confidence bound and support are adequate for the intended decision.
3. Unknown/abstain is displayed, not forced into a species.
4. The UI carries the screening caveat and data dates.
5. No ownership, private-tree, or field-validation claim.
6. The canonical inventory remains unchanged.

Otherwise the candidate layer stays neutral and the experiment remains a report.

## Implementation map

| Work | Repository location |
| --- | --- |
| Taxonomy and training table | `scripts/build_species_training_table.py` |
| Hierarchical classifier | `src/fresh_urban_forest/species_classifier.py` |
| Image/LiDAR features | `src/fresh_urban_forest/imagery.py`, `classifier.py` |
| Training/reporting | `scripts/train_species_classifier.py` |
| Candidate audit | `scripts/evaluate_species_candidates.py` |
| API/UI capability | `src/fresh_urban_forest/service.py`, `web/static/` |
| Tests | `tests/test_species_classifier.py`, `tests/test_service_species.py` |
| Docs | `docs/reference/species-poc.md` |

No production code is added in this planning phase.

## Milestones and gates

| Milestone | Target | Gate |
| --- | --- | --- |
| M0 scope/data request | 2026-12-19 | Class hierarchy and data owners agreed |
| M1 data intake + baseline | 2027-01-16 | Data-quality report; no leakage |
| M2 genus experiment | 2027-02-06 | Minimum support met or descope |
| M3 independent audit | 2027-02-20 | 500 labels; double-label check |
| M4 report/demo review | 2027-03-06 | Promotion gate decision |
| Partner review | March 2027 | Scope next phase |

Timeline assumes data arrives by **2027-01-09**. If not, M2/M3 are descoped to the
conifer/deciduous QA refresh.

## RACI

| Activity | Greg/agent | Andrew | Diamond Head/partners |
| --- | --- | --- | --- |
| Class hierarchy | R | A | C |
| Inventory/imagery/LiDAR access | C | A/R | C |
| Model and QA | R/A | C | C |
| Independent candidate labels | C | A | R |
| Protected/ESA layer | C | R/A | C |
| Demo/report | R/A | C | C |

R = responsible, A = accountable, C = consulted.

## Risks and stop conditions

- **No Burnaby/Coquitlam labels:** no per-city genus claim; report as unvalidated.
- **No 4-band/NIR imagery:** use RGB; report the missing signal.
- **Class support below threshold:** report “insufficient support,” do not train a rare class.
- **Spatial leakage:** stop and rebuild blocks if any tree/chip crosses splits.
- **Candidate audit not independent:** no species UI promotion.
- **Data arrives after 2027-01-09:** descope to conifer/deciduous QA.
- **Taxonomy conflicts:** freeze a crosswalk and report unresolved taxa as unknown.
- **Partners request >90% or species-level guarantee:** decline until independently
  demonstrated.

## Non-claims

No field validation, private-tree census, ownership, survival, monetary valuation, or
guaranteed accuracy. The canonical inventory and current demo remain unchanged during the
planning phase.
