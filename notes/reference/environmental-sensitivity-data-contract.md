# Environmental sensitivity data contract

Status: proposed; no public redistribution.

## Required source fields

Preserve all source fields from the draft package:

- `FEATURE_ID`
- `record_key`
- `category`
- `CATEGORY_LABEL`
- `archive_layer`, `archive_row`, `source_layer`
- `source_id`, `source_title`, `source_url`, `source_file`
- `jurisdiction`, `designation`, `review_status`
- `LEGAL_STAT`, `CONFIDENCE`, `RELEASE_STATUS`
- `AREA_HA`

## Added staging fields

- `source_licence_status`
- `source_effective_date` when available
- `sensitive_record`
- `disclosure_restriction`
- `city_clip`
- `source_package_version`
- `source_package_sha256`
- `geometry_qa_status`
- `provenance_hash`

## Allowed categories

- `ecologically_significant`
- `environmental_development_constraints`
- `protected_area`
- `public_greenspace`
- `significant_trees`

Do not collapse categories or dissolve across distinct sources/designations.

## Geometry rules

- Source CRS: EPSG:3005.
- City products use the current app boundary in the same CRS.
- Preserve original geometry externally.
- Web derivatives may be simplified only with topology checks and a documented tolerance.
- Do not sum overlapping features as unique area.
- Do not infer absence outside mapped features.

## Candidate-context rules

- Off-inventory candidates remain a separate population.
- Use candidate points or equivalent-radius areas for context intersections; do not use the
  P78 polygon layer for area totals.
- Significant-tree points remain separate from official inventory and off-inventory
  candidates.
- Output intersections are descriptive context, not identity, ownership, legal clearance, or
  a routing decision.
