# P79 environmental sensitivity package audit

Status: package inspected; integration plan complete in PR #349.

## Source package

- `BC_Hydro_Environmental_Sensitivity_V1_DRAFT.zip`
- SHA-256: `d1300bae480a34f14097544b4714bb860c030ebdbfb3b68187219ef15e48b077`
- 2.65 GB compressed; 4.77 GB uncompressed; 121 files.
- Primary GeoPackage: 2.52 GB, EPSG:3005 BC Albers.
- Package status: **draft for technical review; not cleared for operational use or
  redistribution**.

## Layers

| Layer | Geometry | Records |
| --- | --- | ---: |
| environmental_polygon | MultiPolygon | 747,337 |
| environmental_line | MultiLineString | 5 |
| environmental_point | MultiPoint | 1,365 |

All feature IDs are unique in the three layers.

## Categories

| Category | Polygon records | Summed polygon area (ha; overlaps allowed) |
| --- | ---: | ---: |
| ecologically_significant | 687,250 | 142,906,495 |
| protected_area | 27,637 | 40,347,405 |
| environmental_development_constraints | 20,407 | 111,620 |
| public_greenspace | 12,039 | 172,828 |
| significant_trees | 4 | 4,361 |

Point records: 686 ecologically significant, 605 significant trees, 74 public greenspace.
Line records: 5 environmental-development constraints.

The area values are source-feature sums and **must not** be interpreted as unique area.
Overlaps are intentional.

## Review and provenance status

Every polygon, line, and point currently carries:

- `LEGAL_STAT = Not assessed`
- `CONFIDENCE = Not rated`
- `RELEASE_STATUS = Draft - review required`

Polygon review status:

- 715,636 provisional
- 31,701 overlap/designation review

Source register:

- 97 sources
- 97/97 licence statuses: **Not verified for redistribution**
- 92 provisional; 5 overlap/designation review

Source decisions:

- 85 candidate
- 7 compare
- 3 hold
- 3 exclude provisional

The package also states that no mapped feature does not imply absence of sensitivity, no
removal probability or legal clearance is assigned, and no numerical sensitivity score is
provided.

## City clipping audit

Spatial clipping to the current app boundaries in EPSG:3005 gives:

| City | Clipped polygons | Lines | Points | Summed clipped polygon area (ha; overlap allowed) |
| --- | ---: | ---: | ---: | ---: |
| Vancouver | 357 | 0 | 0 | 2,072.7 |
| Surrey | 4,497 | 0 | 421 | 41,042.5 |
| Burnaby | 4,138 | 0 | 0 | 11,649.0 |
| Coquitlam | 3,029 | 5 | 74 | 33,840.1 |

The package has no `City of Vancouver` jurisdiction value; Vancouver coverage comes from
regional/federal sources and must be selected spatially, not by jurisdiction text.

## Important gaps

- README references `Provisional_Parks_NOT_APPROVED`, but no such GeoPackage layer appears
  in the package. Do not infer that it is included or approved.
- No outage data or infrastructure-conflict layer is included.
- Source currency, designations, licences, and sensitive-species disclosure restrictions
  require custodian review.
- The package is province-wide; the current app instances require city clipping.

## Integration gate

Private technical staging is possible. Public redistribution, public API/UI exposure, and
operational use are **not** approved until:

1. source licences are verified or restricted records are removed;
2. sensitive-species disclosure restrictions are reviewed;
3. designations and currency are reviewed by source custodians;
4. legal status remains explicitly unassessed unless a qualified reviewer changes it;
5. the missing provisional-parks package is resolved or explicitly excluded.

Machine-readable audit: `notes/reports/p79-environmental-sensitivity-audit.json`.


## Candidate-context fit test

A first descriptive point intersection was run against the existing off-inventory candidate
layers. These are not identity matches and the sensitivity features/categories overlap.

| City | Candidates | Unique candidates in any category | Fraction |
| --- | ---: | ---: | ---: |
| Vancouver | 335,471 | 43,233 | 12.9% |
| Surrey | 209,353 | 63,947 | 30.5% |
| Burnaby | 355,845 | 244,943 | 68.8% |
| Coquitlam | 106,692 | 29,643 | 27.8% |

Burnaby has the largest apparent overlap, including 203,288 candidates in environmental
development-constraint polygons and 194,330 in ecologically significant polygons. This is a
review signal, not a conclusion: the candidate layer is itself screening-only, polygons
overlap, and the sensitivity package is draft/unverified.

Machine-readable result: `notes/reports/p79-candidate-context-audit.json`.

## Product-role recommendation

The package is **not** a useful training input for tree detection, species classification,
segmentation, or valuation. Its natural role is a partner-specific planning/context overlay:

- flag candidate trees and work areas for review;
- identify protected/significant-tree context;
- support BC Hydro siting/routing review;
- optionally add a soft review constraint to planting scenarios after source/legal review.

It should not become a core FRESH model input or a hard exclusion mask. Public integration
remains blocked by licence, legal-status, confidence, and sensitive-record review.
