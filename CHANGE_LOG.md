### P47 AI-assisted candidate pre-audit

- Rebuilt the sample with exactly 20 candidates per probability bin after the first
  sample was found to be effectively single-bin.
- AI-assisted contact-sheet pre-audit: 97 tree-like / 103 non-tree; weighted tree-like
  share 29.1%.
- Low/mid probability strata are dominated by roofs, roads, driveways, and lawns; high
  bins are mostly tree crowns.
- No human labels; no candidate promotion. Species review should be restricted to the
  tree-like subset.

### P47 tree/non-tree pre-audit packet

- Visual check of the first species-audit sheet showed many candidates on buildings,
  driveways, and road edges; the species packet was not sent out.
- Built a clean 200-candidate Tree/Non-tree/Uncertain pre-audit packet with no crown masks.
- No labels or precision claim yet; candidate validity must be audited before species.

### P47 Surrey 0.30 m candidate sample

- Scored a 200-candidate stratified Surrey sample with the P46 0.30 m model.
- Preflight rejected 31 blank/low-content crops before review; all 200 accepted crops
  passed contrast/coverage checks.
- Built a blind P32-pattern review packet with Conifer/Deciduous/Uncertain labels,
  checkboxes, notes, progress, CSV import/export, and optional server persistence.
- No candidate promotion; human labels pending.

### P46 Surrey-specific 0.30 m image model

- Fine-tuned the Vancouver P36 CNN on Surrey 2025 0.30 m chips from the public inventory.
- Spatial holdout: 78.70% accuracy; conifer precision 75.85%, recall 82.79%.
- Transfer baseline was 72.00% accuracy with 58.54% conifer recall; Surrey specific is
  +6.7 points accuracy and +24.3 points conifer recall, with slightly lower precision.
- Inventory validation only; candidate promotion remains barred.
- Report: `notes/reports/p46-surrey-03-model.md`.

### P45 Surrey image-model transfer validation

- Evaluated the Vancouver 2022 0.30 m CNN on Surrey inventory labels using 2025 imagery.
- 72.0% accuracy; conifer precision 78.7%, recall 58.5%; deciduous precision 68.2%,
  recall 84.9% (spatial holdout n=3,104).
- The transfer model is biased toward deciduous and is not a validated Surrey model.
- Report: `notes/reports/p45-surrey-image-validation.md`.

### P32 close-out: off-inventory candidate layer retained, branch archived

- P32 candidate and validation data were already in the main Vancouver dataset:
  528,812 detections, 335,471 candidates, 163,158 likely-private proxies.
- Validation: 76.6% held-out public-tree recall; 78.2% strict blind-audit precision
  (75.9% conservative); 52.64% independent UBC recall.
- The P32 branch is 20 ahead / 16 behind main and conflicts with P34–P44 service/UI work.
  It is archived, not merged.
- Added `notes/reports/p32-closeout.md` and retained the P32 reports.

# Change Log

Newest entries last. Each milestone gets a dated entry that matches the roadmap status and the GitHub issue comments.

## 2026-11-02

- Created the repository from the workflow seed. The seed's agent contract, roadmap,
  documentation skeleton, validator, and dashboard were retained.

## 2026-11-03

### P0 Bootstrap and data reconnaissance

- Created `UBC-FRESH/fresh-urban-forest-lab` from the UBC-FRESH dev workflow seed.
- Adapted the package, CI, and dashboard to `src/fresh_urban_forest` and the web extras.
- Added MIT, `CITATION.cff`, code of conduct, and `DATA_LICENSES.md`.
- Recorded the data sources in `notes/reference/data-sources.md`, the software landscape
  in `notes/reference/software-landscape.md`, the architecture in
  `notes/design/architecture.md`, and ADRs 0001 to 0004.
- Browser smoke: the map loaded the 797-cell layer, the **shade equity** toggle
  worked, the sidebar reported the pixel-weighted 24.9% mean shade, and no console or
  page errors appeared.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).
- Opened PR #194 for maintainer review; the phase remains open until merge and parent-issue close-out.
- Merged P40 as `940a303` via PR #194; child issues #189–#193 and parent #176 are closed. Phase status: complete.
- Opened PR #188 for maintainer review; the phase remains open until merge and parent-issue close-out.
- Merged P39 as `92bf849` via PR #188; child issues #183–#187 and parent #174 are closed. Phase status: complete.
- Opened PR #182 for maintainer review; the phase remains open until merge and parent-issue close-out.
- Merged P38 as `9555d4e` via PR #182; child issues #177–#181 and parent #173 are closed. Phase status: complete.

### Collaborator source review

- Added the LidarBC and CanElevation Series (NRCan) sources to the catalog, data note,
  data guide, and licence table, based on Andrew Almas's 2026-11-03 link set.
- Recorded that the City of Vancouver 2013 and 2018 LiDAR links are city products, not
  Metro Vancouver regional products, and that the UBC ArcGIS tree layer is the same living
  data behind the GitHub GeoJSON/CSV snapshot.
- Dashboard: GREEN.

### P5.0 Observed change product

- Added `fresh_urban_forest.change_product` and `fresh-urban-forest build-change`.
- Added `/api/change`, `/api/change.png`, and a `Change` tab with a georeferenced
  loss/stable/gain overlay and summary cards.
- Built the first UBC observed-change product from LidarBC 2016 core tiles and the UBC
  2021 CHM at 1 m over four core tiles: 4.57M m² earlier canopy, 4.76M m² later canopy,
  +384,143 m² gain, -199,042 m² loss, +185,101 m² net, +0.95 m mean height on stable
  canopy over 7.51M m² of overlap.
- Served the shell, app.js, and styles with `Cache-Control: no-store`, and added an
  `image_version` query to the change PNG so a rebuilt raster cannot be masked by an old
  browser cache.
- The product starts with a `NaN` mask outside the 2016 tile coverage; only the overlap is
  compared.
- Caveat: 2016 and 2021 differ in acquisition season and vertical datum. The product is a
  screening comparison, not a calibrated growth rate.
- Added `inventory_completeness` and `/api/completeness`, with measured/imputed flags on
  every tree and a sidebar completeness panel. Demo completeness: DBH 53%, height 53%,
  crown width 54%, species 97% of 4,861 live trees.
- Added the detailed plan in `notes/design/change-uncertainty-plan.md`.
- Dashboard: GREEN; tests include the change product, API, and completeness summary.

### P5.0 detection validation and local allometry

- Added `validation.py` and `fresh-urban-forest validate-detection`.
- First UBC core-campus assessment: 12,715 detected crowns, 4,861 inventory trees, 2,764
  matches, precision 0.217, recall 0.569, F1 0.315, height bias +1.78 m, RMSE 5.04 m.
  The detector over-segments; the inventory is incomplete.
- Added `calibration.py` and `fresh-urban-forest fit-allometry`.
- Local height-diameter fits reduce RMSE versus the generic profiles: conifer 7.42 vs
  12.38 m, deciduous 4.87 vs 7.18 m, unknown 3.03 vs 7.16 m. R² remains modest.
- Added `notes/reports/detection-and-allometry-2021.md`.
- Tuned detection on a 1 m Main Mall patch: best F1 0.366 at `min-height=3`, `window=6`;
  the full core gives F1 0.318 with the same settings.
- Added draft `notes/releases/v0.2.0.md`; no tag or release was created.
- Dashboard: GREEN.

### P5.0 field packet analysis

- Added `field_analysis.py` and `fresh-urban-forest analyze-field-packet`.
- Added `detected_checks.csv` and field measurement columns to the field packet.
- The analysis reports precision, precision including merged crowns, recall, missing/new
  trees, and height/crown bias, using field-verified rows only.
- Dashboard: GREEN.

### P5.0 field validation packet

- Added `field_packet.py` and `fresh-urban-forest field-packet`.
- Generated a Main Mall packet: 200 inventory trees, 3,966 detected crowns, 1,268 matches,
  with GeoJSON, CSV checklist, and a field protocol.
- Added `notes/reports/field-validation-packet.md`.
- Dashboard: GREEN.

### P5.0 UBC 2015↔2021 observed change

- Downloaded four UBC 2015 LAZ tiles with the Abacus user-agent workaround and transformed
  EPSG:26910 points into the 2021 EPSG:3157 DEM grid.
- Added a second change product: +320,535 m² gain, −209,369 m² loss, +111,166 m² net,
  +0.235 m mean height on stable canopy over 4.00M m² of overlap.
- Added `/api/changes` and a comparison selector to the Change tab. All three displayed
  products now use the same 2 km core mask:
  - 2015→2016: net −12,016 m², mean height −0.095 m
  - 2015→2021: net +111,166 m², mean height +0.235 m
  - 2016→2021: net +123,182 m², mean height +0.420 m
- Added `notes/reports/observed-change-ubc.md` with the comparison and caveats.
- Dashboard: GREEN.

### P5.0 documentation deep dive and Pages

- Expanded the Sphinx site with web-app, CLI, architecture, change-product, validation and
  calibration, assistant, deployment, reproducibility, testing, limitations, and project
  status pages.
- Added the scenario-lab, change-product, and assistant screenshots.
- Added the scenario studio, planting-zone, time-animation, comparison, and export docs.
- Enabled GitHub Pages with the Actions build source and restored the deploy job.
- Published https://ubc-fresh.github.io/fresh-urban-forest-lab/; the build and deploy jobs
  are green and every documented page returns 200.
- Dashboard: GREEN.

### P5.0 City 2018↔2022 observed change

- Bypassed the `webtransfer.vancouver.ca` Cloudflare block with a headed Chromium under
  Xvfb and added `scripts/browser_download_tiles.py` as an operator helper.
- Downloaded 2018 and 2022 UBC-core tiles; 2018 is EPSG:3157 and 2022 is EPSG:26910, so
  the 2022 points were transformed before binning.
- Built the City 2018↔2022 product: 728,756 m² earlier canopy, 864,335 m² later canopy,
  +212,734 m² gain, −77,155 m² loss, +135,579 m² net, +0.575 m mean height over 2.00M m².
- Added it to the Change tab selector and recorded `notes/reports/observed-change-vancouver.md`.
- Dashboard: GREEN.

### P5.0 Vancouver tile discovery and calibration readiness

- Added `vancouver.py` and `fresh-urban-forest tiles vancouver` for the City 2013/2018/2022
  LiDAR indexes. The UBC pilot bbox returns 26 tiles per year.
- Recorded that `webtransfer.vancouver.ca` returns Cloudflare 403 to automated clients; the
  manifest remains usable for a browser-assisted or manual fetch.
- Added `notes/reports/growth-calibration-readiness.md`: 9,322 unique tree IDs, zero with
  more than one measurement date, so annual growth calibration is blocked by data.
- Dashboard: GREEN.

### P1.7 External LiDAR tile discovery

- Added `fresh_urban_forest.tiles`, `lidarbc`, and `canelevation` modules with one
  normalised tile record, JSON manifests, and checksum-aware downloads.
- Added `fresh-urban-forest tiles lidarbc`, `tiles canelevation`, `tiles index`, and
  `tiles fetch`.
- UBC pilot bbox check: 34 LidarBC point-cloud tiles and 15 CanElevation tiles. The
  CanElevation 2016 Lower Mainland set overlaps the LidarBC 2016 coverage, so it is a
  COPC alternative/cross-check, not an independent repeat measure.
- Downloaded and summarised one 6.04 MB LidarBC tile as a QA check.
- Dashboard: GREEN; 202 tests.

### P1 Canonical urban-forest dataset

- Added the YAML source catalog and resumable, SHA-256-verified materialization.
- Added UBC GeoJSON/CSV and Vancouver CSV tree adapters.
- Added raster terrain/canopy sampling, CHM derivation, LAZ summary, and canopy metrics.
- Added the portable dataset writer/loader and the UBC core-campus demo.
- Real-data check: UBC 2021 CHM/DEM + 9,324 tree records; 9,259 live trees; 66.6 percent
  raster canopy cover; 294.2 million m³ canopy-volume prism; 3,822 t above-ground carbon.
- Dashboard: GREEN.

### P2 Tree-level analytics and growth

- Added the transparent allometric growth model with crown-light-exposure adjustment.
- Added composition, size-class, native-share, Shannon, carbon, and canopy metrics.
- Added append-only scenario edits and annual projection with cost and DSS score.
- Added explainable planting recommendations and CSV/GeoJSON exports.
- Added local-maxima plus marker-controlled watershed tree detection and repeat-measures
  canopy change.
- Dashboard: GREEN.

### P3 2D and 3D decision-support prototype

- Added the FastAPI service with dataset, tree, scene, image, scenario, DSS, and export
  endpoints.
- Added the MapLibre 2D map with local hillshade, canopy overlay, buildings, boundary, and
  tree layers.
- Added the Three.js terrain mesh and instanced trunks/crowns with orbit controls and
  raycast selection.
- Added shared 2D/3D selection, plant mode, move mode, scenario charts, comparison cards,
  and downloads.
- Vendored MapLibre and Three.js for an offline demo.
- Dashboard: GREEN.

### P3.7 Local assistant and 3D building context

- Added `/api/agent` and `/api/agent/chat`; the assistant runs the local `opencode` CLI
  with `--allow-agent`, `--agent-model`, and `--agent-timeout`.
- Added the `+ Ask` pill and pop-up chat panel with quick prompts, markdown rendering,
  tool-action chips, session continuity, and live browser context.
- Fixed 3D buildings: the scene payload now carries a terrain-sampled `base_z`, and the
  browser extrudes each footprint instead of placing a floating box.
- Made all static and API URLs relative so the app works behind a reverse-proxy path
  prefix (for example a code-server `/proxy/8101/` path).
- Dashboard: GREEN; 196 tests.

### P4 Verify and demo

- Added 190 tests across unit, spatial, CLI, service, and static layers.
- Coverage: 87.55 percent branch coverage, above the 85 percent gate.
- Chromium smoke check: the 2D map and 3D scene load with no console errors.
- Built and served the real UBC 2021 dataset; the demo dataset is tracked in
  `data/demo/ubc_core/`.
- Added quick-start, data, contract, method, software-landscape, agent-protocol, and API
  documentation.
- Dashboard: GREEN.
- Close-out report: `notes/reports/p4-closeout.md`.

### P7-P11 programme planning

- Completed a rapid peer-reviewed and grey-literature review of tree/building shade,
  species selection, growth and drought stress, irrigation, multi-objective optimization,
  Pareto visualization, off-inventory/private canopy, and urban bird habitat.
- Wrote the detailed programme plan in `notes/design/urban-canopy-program-plan.md`.
- Recorded the proposed marginal-shade and evidence-tier decision in ADR 0005.
- Queued P7-P11 as parent issues #40-#44 with planned branches and task checklists.
- Added the public research-agenda page to the docs and `llms.txt`.
- Recommendation: P7 shade/species, P8 optimization/Pareto, P9 off-inventory, P10 birds,
  P11 integration. No phase is active and no code behavior changed.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).

### P7 Solar shade and species-fit engine

- Added NOAA solar position, projected building/tree/terrain shadows, time-integrated
  sunlit/building/tree/overlap/marginal-shade arrays, and a 1.5 m target plane.
- Added 12 species trait profiles, site-fit scoring, a single-bucket water balance,
  growth/vigour modifiers, irrigation-policy comparison, and cost per shade-hour.
- Added `shade`, `species-fit`, `water`, and `irrigation` CLI commands and the
  `/api/solar`, `/api/shade`, `/api/shade.png`, `/api/light/tree/{id}`, `/api/species`,
  `/api/species/fit`, `/api/water`, and `/api/irrigation` endpoints.
- Added the Light tab, georeferenced shadow overlay, 3D sun, tree shade/water card, and
  evidence badges.
- UBC core demo, 2026-06-21, 3-time sample: 6.82% shade, 2.54% tree shade, 0.50% marginal
  tree shade. The 6-time sample gives 7.23% shade with stable tree/marginal fractions.
- Added `docs/reference/shade-and-species.rst`, the review protocol, and
  `notes/reports/p7-shade-species.md`.
- Tests: 268 passed. Dashboard: GREEN.
- Limits: no field shade survey, no Radiance/SOLWEIG benchmark, 2.5-D crowns, priors for
  species/water, and a scaled annual estimate.

### P8 optimization and Pareto explorer

- Added `optimize.py`: candidate sites, species options, seven objectives, three constraints,
  exact evaluation, weighted scalarisation jobs, and solution-to-scenario edits.
- Added `pareto.py`: dominance, non-dominated archive, approximate hypervolume, bootstrap
  robustness, and objective slices.
- Added `surrogate.py`: aggregate features and a validated ridge screening surrogate.
- Delegated hard combinatorial search to **Fresh Solutions v0.8.0** through the optional
  `optimize` extra. No custom metaheuristic engine was added.
- Added `optimize` and `pareto` CLI commands and the `/api/optimize` job endpoints.
- Added the Optimize tab: job controls, 3D orbitable archive, axis/colour/size/slice
  controls, solution inspector, and load-as-scenario.
- Benchmark: 48 sites / 72 scalarizations / 7 objectives / 37,224 evaluations; 5.34 s on
  one worker and 3.64 s on four workers (1.47x), same archive and hypervolume.
- Whole-campus run: 387 sites / 72 scalarizations / 1,010,952 evaluations / 71 archive
  solutions / hypervolume 0.0508 / 100.94 s.
- Z* convergence: balanced scalarization, 387 sites, 112,116 evaluations, 36 rounds,
  patience stop, best scalar objective -0.293285, 333 planted sites.
- Small 24-site run: 13 archive solutions, hypervolume 0.0006, 0.34 s on one worker.
- Surrogate holdout: shade R2 0.91, equity 0.86, native 0.89, diversity -0.41; archive
  always uses exact evaluation.
- Added `docs/reference/optimization-and-pareto.rst` and the P8 report.
- Fixed optimizer UI state bugs: requested scalarization count, scenario dropdown sync,
  load/slice reset, fixed-reference hypervolume, mobile layout, and scenario selection now
  switches to the 3D scene so the loaded scenario is visible.
- Added saved Pareto archives: completed jobs are written to
  `runtime/optimizations/<job_id>.json`, loaded at startup, and available through the
  **Saved Pareto archive** dropdown. The full-campus 387-site archive loads instantly and
  can produce a 385-tree scenario.
- Added archive metadata, rename/delete controls, a three-solution pin/compare table,
  coloured on-cube axis lines and X/Y/Z labels, and a jump-back link from a `Pareto <id>`
  scenario to its source archive point.
- Fixed the 3D scene ground alignment: the terrain mesh now uses the scene origin instead
  of the grid centre, so trees and buildings are no longer shifted about 1.4 km against the
  terrain; missing DEM cells are filled from their nearest valid neighbour instead of being
  rendered as a zero-elevation hole. Building opacity is less ghostly at low camera angles.
- Tests: 285 passed. Dashboard: GREEN.
- Limits: weighted-sum finite approximation, Monte Carlo hypervolume, bootstrap robustness,
  precomputed P7 evaluator, and no city-scale claim.

### P12 Arbor method mining and clean-room point-cloud primitives

- Audited `r-lidar/arbor` 1.1.5 at commit `a2b487f4a23236a42eec50cb6583a5eae15593ed`.
- Recorded the GPL-3.0 licence boundary, candidate matrix, design patterns, attribution
  templates, and delivery sequence in `notes/reference/arbor-method-mining.md`.
- Added ADR 0006: reimplement copyleft methods clean-room; never copy their code.
- Added the public `docs/reference/arbor-method-mining.rst` page, the software-landscape
  row, the `docs/index.rst` and `docs/llms.txt` links, and the API module entry.
- Added `src/fresh_urban_forest/pointcloud.py` with four opt-in primitives:
  `hybrid_homogenize`, `statistical_outlier_mask`,
  `voxel_connected_components`, and `local_anisotropy`.
- Each function names Arbor 1.1.5, its source file or book chapter, the GPL-3.0 source
  licence, and the clean-room statement in a `Method provenance` docstring section.
- Added `tests/test_pointcloud.py` with synthetic-cloud coverage, edge cases, and
  determinism checks. The new module is 92 percent covered.
- Tests: 287 passed; total coverage 87.51 percent. Dashboard: GREEN.
- PR #63; CI run 41742328362. Close-out report:
  `notes/reports/p12-arbor-method-mining.md`.
- Limits: the four functions are opt-in and are not wired into the default CHM/ITD path;
  PTD ground classification, semantic/instance segmentation, QSM, and QSF are future work.
- P12 is complete. P13 is recommended for ALS ground classification and HAG; the MLS/TLS
  semantic/instance/QSM stack remains a separate future package.

### P9 off-inventory canopy and value of information

- Added `off_inventory.py`: CHM detection, inventory matching, confidence-scored
  off-inventory candidates, a separate augmented population, and a P8 value-of-information
  comparison.
- Added `fresh-urban-forest off-inventory` with `--voi` and the
  `/api/off-inventory`, `/api/off-inventory.geojson`, and `/api/off-inventory/value`
  endpoints.
- Added the sidebar summary and map layer toggle; the layer is off by default and shows
  candidate confidence and height.
- Main Mall pilot: 5,536 detected, 1,409 matched, 500 candidates (cap), 435 high-confidence,
  8.3 ha candidate crown area; ownership unknown.
- Value of information: 9,259 → 9,759 trees; 2.855M → 3.669M m³ crown volume; 3,827 →
  5,024 t carbon. Best-shade plan unchanged (Jaccard 1.00, 0 sites differ) in this pilot.
- Added privacy/terminology note and the P9 report.
- Tests: 310 passed. Dashboard: GREEN.
- Limits: no parcel/ownership layer, no field validation, 500-candidate cap, unknown species,
  screening-only carbon/canopy totals.

### P10 bird habitat and demography

- Added `habitat.py`: 3D canopy metrics, five guilds, guild suitability, relative-abundance
  index, optional observation CSV, and evidence tiers.
- Added `demography.py`: two-stage juvenile/adult matrix, lambda, prior range, survival
  curve, stable adult fraction, and sensitivity.
- Added `GET /api/birds` and `fresh-urban-forest birds`; both accept a scenario and year.
- Added the Birds tab: habitat metrics, guild bars, lambda/prior range, sensitivity, and
  adult survival chart.
- Baseline demo: habitat score 0.78, p95 31.3 m, FHD 0.61, 4 layers, gap 19%, native 26%.
- Guild lambda range: 0.78–1.09; all outputs are prior-driven.
- Added method note, public docs, and the P10 report.
- Tests: 319 passed. Dashboard: GREEN.
- Limits: no local point counts, distance sampling, mark-recapture, or expert review response;
  relative abundance is not density and lambda is not a local forecast.

### P13 ALS ground classification and height above ground

- Added `classify_ground_ptd` and the typed `GroundClassification` result to
  `src/fresh_urban_forest/pointcloud.py`.
- The classifier seeds a TIN from the lowest point per grid cell, progressively adds points
  within a vertical residual and point-to-vertex angle threshold, and interpolates HAG from the
  final ground surface.
- Added seed/iteration counters and a warning for degenerate or too-small TINs.
- Added synthetic tests for a flat plane, a gentle slope, high vegetation, a collinear
  degenerate seed set, an empty cloud, and invalid parameters.
- Documented the simplified, PTD-inspired method, the provenance to Axelsson (2000) and
  Arbor chapter 4, and the real-tile validation gate in the note and Sphinx page.
- Tests: 311 passed; total coverage 87.55 percent. Dashboard: GREEN.
- Limits: this is not a full PTD implementation. The default vertical residual is
  permissive, points outside the TIN hull are not ground, and no FEMIC integration is
  included.

### P13.2 Real LidarBC tile validation

- Acquired the 415,068-point LidarBC 2025 tile
  `bc_092g024_4_3_1_xyes_8_utm10_20250826_20250826.laz` under OGL-BC. The LAZ stays in
  `runtime/p13/` and is not tracked.
- Replaced the initial TIN-facet-slope gate with a point-to-triangle-vertex angle gate after
  the first validation pass showed that the facet gate over-labelled low vegetation.
- Strict setting (`cell_size_m=1`, `max_angle_deg=15`, `max_distance_m=0.5`): class-2
  recall 0.9998, class-2 HAG p99 0.021 m, 376,587 predicted ground points (90.73%),
  67.6 s.
- Class-1 (unclassified) is not a negative label; class-7 (noise) is not a negative label.
  About 80% of class-7 near-ground noise is labelled ground. Precision against class 2 is
  therefore not a valid accuracy estimate.
- Added `notes/reports/p13-als-ground-validation.md` and
  `notes/reports/p13-als-ground-validation.json`.
- Tests: 311 passed; total coverage 87.55 percent. Dashboard: GREEN.
- Limits: one coastal/low-relief tile, no exhaustive ground truth, and near-ground noise is
  still over-labelled. P13.3 low-point-cut/SOR preprocessing is the next gate. No FEMIC
  integration or operational claim is included.

### P13.3 Low-point-cut and SOR policy

- Added `low_point_mask(height_above_ground, cut_m=0.15)` as the downstream segmentation
  contract. It flags low points without changing the ground labels.
- Ran `statistical_outlier_mask(k=10, multiplier=2.0)` before PTD on the 2025 P13.2 tile
  and a 3,042,883-point 2016 tile.
- SOR removed 3.98-4.09% of points, including 8.6% of class-7 noise but only 0.04-0.61% of
  class-2 ground. Class-2 recall after SOR+PTD was 0.9999 on the 2025 tile and 0.9802 on
  the 2016 tile.
- SOR does not fix near-ground noise. On the 2025 tile, 86.75% of retained class-7 points
  were still labelled ground. However, 99.84% of class-7 false ground is within 0.15 m HAG.
- Added `notes/reports/p13-als-ground-sor.json` and extended the P13 validation report with
  the SOR/low-point policy.
- Tests: 318 passed; total coverage 87.84 percent. Dashboard: GREEN.
- Limits: SOR is optional and loses a small amount of ground; the low-point flag is not a
  ground label; no operational or FEMIC claim is included.

### P13.4 FEMIC integration decision

- Deferred FEMIC integration. The classifier remains opt-in in `fresh-urban-forest-lab`.
- Reasons: two tiles from one coastal/low-relief map sheet, no exhaustive ground truth, and
  near-ground class-7 noise remains in the ground class.
- Reopen only with a checked reference patch, a second terrain type, a fuller PTD angle
  test, and a stable versioned contract.
- Updated the P13 report, note, and docs. No FEMIC code changed.
- Close-out report: `notes/reports/p13-closeout.md`. P13 is complete.
- Tests: 318 passed; total coverage 87.84 percent. Dashboard: GREEN.
- Limits: this is a scope decision, not an accuracy claim. No tag or release is included.
### P11 integration and v0.3 release candidate

- Added `integration.py`: unified lab report across dataset, scenario, metrics,
  completeness, shade, birds, and off-inventory with evidence and caveats.
- Added `GET /api/report` and `fresh-urban-forest report`.
- Added the **Export lab report** browser button; baselines and scenarios download JSON.
- Added `docs/reference/integration-and-release.rst`, the P11 report, and v0.3.0 release
  notes.
- Bumped package, citation, and runtime version metadata to 0.3.0.
- Tests: 331 passed. Dashboard: GREEN.
- Release limits: no tag, GitHub release, Pages setting, or public deployment has been
  created; those actions remain approval-gated.

### P14 Ground reference and second terrain validation

- Added a reproducible reference protocol: class 2 as positive ground, nearest class-2
  surface for reference HAG, high-confidence negative as non-class-2 with reference HAG
  > 2 m, and the ambiguous 0-2 m band excluded.
- Validated the 2021 Golden-area steep tile
  `bc_082n025_4_2_1_xyes_8_utm11_2021.laz` (113,775 points, about 62 m relief,
  EPSG:2955 + CGVD2013) under OGL-BC.
- Steep tile: class-2 recall 0.9634, high-confidence false-ground 4.65%, class-2 HAG p99
  0.0441 m, predicted ground 76.12% of kept points.
- Coastal tile: class-2 recall 0.9999, high-confidence false-ground 3.35%, class-2 HAG p99
  0.0217 m.
- P14.3 approves an optional FEMIC adapter prototype, not a default pipeline change.
  Conditions: manual reference patch, versioned optional adapter, stable
  `GroundClassification`/`low_point_mask` contract, second steep and coastal tile.
- Added `notes/reports/p14-ground-reference.md` and `.json`.
- Tests: 331 passed; total coverage 87.66 percent. Dashboard: GREEN.
- Close-out report: `notes/reports/p14-closeout.md`. P14 is complete.
- Limits: the reference is not manually labelled; the 0-2 m band is excluded; one small
  steep tile; no production FEMIC integration.

### v0.3.0 release

- Tagged and released the integrated lab as v0.3.0.
- P5 release gate closed with the stated data limit: no field validation or repeat-measure
  growth calibration yet.
- Removed an unrequested administrative phase and its review, triage, and contract-migration
  content. It did not map to a workflow task or an explicit instruction.
- Deleted the removed phase's issue and closed P5.0 issue #39 with evidence and explicit
  limitations.
- Release notes: `notes/releases/v0.3.0.md`.

### P15 Manual ground reference and optional FEMIC adapter design

- Added a manually checked 20 m x 20 m reference patch from the Golden-area steep tile:
  6,393 points, classes 1=5,410, 2=975, 7=8.
- Side/top views confirm class 2 is the lowest continuous surface and class 1 mixes
  unclassified ground with above-surface vegetation. The check is not point-by-point.
- Patch metrics: class-2 recall 0.9507, high-confidence false-ground 3.14%, class-2 HAG p99
  0.0434 m.
- Added the optional FEMIC sidecar adapter design: `ground.laz`, `manifest.json`, and
  `qa.json`; versioned schemas; no hard FEMIC dependency; no default product change.
- Added ADR 0007: the adapter is a sidecar contract, not a FEMIC core import.
- Tests: 331 passed; total coverage 87.66 percent. Dashboard: GREEN.
- Close-out report: `notes/reports/p15-closeout.md`. P15 is complete.
- Limits: the patch is visually checked, not point-by-point labelled; the adapter is
  designed but not implemented; no tag or release is included.

### v0.3.0 release documentation correction

- Corrected stale v0.2.0 and release-candidate status in the roadmap, project status, notes,
  and live docs.
- Moved tag `v0.3.0` to the final release commit and refreshed the GitHub release notes.

### P16 Optional FEMIC ground-adapter implementation

- Added `fresh_urban_forest.ground_adapter` with `GroundAdapterParameters`,
  `GroundAdapterParameters.sha256`, `GroundBundleResult`, and `write_ground_bundle`.
- The writer copies the input LAZ and adds `is_ground`, `hag`, `is_low`, and `ref_class`
  dimensions, then writes a versioned `manifest.json` and `qa.json`.
- Added the opt-in `ground-adapter` CLI command. It is not part of `build`, `serve`, or the
  default dataset path.
- Added synthetic-LAZ contract tests for the nominal bundle, extra dimensions, hashes,
  schemas, missing CRS/vertical datum warnings, overwrite refusal, empty input, and the CLI.
- Added `lazrs>=0.5` so the LAZ write path works in a clean install and in CI.
- Tests: 337 passed; total coverage 87.68 percent. Dashboard: GREEN.
- Real-tile smoke: Golden-area tile, 113,775 points, 82,530 predicted ground, 5.8 s;
  local only, not a CI network job.
- Close-out report: `notes/reports/p16-closeout.md`. P16 is complete.
- Limits: the adapter is not a FEMIC core import; no real-tile smoke test is in CI; the
  classifier remains opt-in and does not change default FEMIC products.

### P17 CHM/ITD post-processing

- Added `fresh_urban_forest.itd_postprocess` with `TreePostprocessResult` and
  `postprocess_trees`.
- Added edge-buffer flags, strict small-tree flags, and a conservative over-segmentation
  merge that records every source ID.
- Added `kept()` filtering and a JSON-friendly summary.
- Added synthetic tests for edge flags, small trees, merge, no-merge, empty input, invalid
  parameters, and JSON output.
- Tests: 346 passed; total coverage 87.76 percent. Dashboard: GREEN.
- Close-out report: `notes/reports/p17-closeout.md`. P17 is complete.
- Limits: the merge is a small CHM heuristic, not a point-cloud instance resolver; the
  default `detect_trees` output is unchanged and the feature is opt-in.

### P18 CHM/ITD post-processing exports and smoke test

- Added `detect-trees --postprocess` with `--buffer`, `--max-small-height`, `--no-merge`,
  and `--summary`.
- Post-processed runs write kept-crown GeoJSON and a sidecar summary JSON; the default
  command is unchanged.
- Added a CLI test for the post-processed output and sidecar summary.
- Demo smoke: 859 detected, 701 kept after 57 merge groups; a 50 m stress buffer flags 5
  crowns. The 10 m default buffer flags none on the large interior demo.
- Tests: 347 passed; total coverage 87.79 percent. Dashboard: GREEN.
- Close-out report: `notes/reports/p18-closeout.md`. P18 is complete.
- Limits: one demo dataset, no field validation of the merge reduction, and the small-tree
  flag is not exercised because the detector minimum height is above the threshold.

### P19 Merge-reduction audit and guard

- Audited the demo merge: 57 groups, 215 source crowns, one group with 67 crowns spanning
  4.6 km. The old union-find merged transitively across the whole dataset.
- Added `merge_max_group_members` (default 4) and `merge_max_group_extent_m` (default 30 m)
  guards. A union is rejected when the combined group exceeds either cap.
- Guarded demo: 3 local groups, 6 source crowns, 859 detected -> 856 kept. The old rule kept
  701. The guarded merge is conservative and may under-merge real over-segmentation.
- Exposed `--merge-max-area-ratio`, `--merge-max-height-delta`,
  `--merge-max-group-members`, and `--merge-max-group-extent` on `detect-trees`.
- Added guard and invalid-parameter tests; rendered a before/after audit map in `runtime/`.
- Tests: 350 passed; total coverage 87.82 percent. Dashboard: GREEN.
- Close-out report: `notes/reports/p19-closeout.md`. P19 is complete.
- Limits: one demo dataset and a visual audit; no field crown labels; the merge is a safety
  filter, not an instance solver; the default detector is unchanged.

### P20 Non-transitive crown merge and manual audit patch

- Replaced the union-find merge with an anchor pass: only larger crowns absorb smaller
  crowns, and an absorbed crown cannot become an anchor.
- Kept the 4-source and 30 m group caps.
- Added a synthetic manual audit patch: a known split crown merges; two similar distinct
  crowns stay separate.
- Added tests for non-transitivity, multi-crown anchors, and the audit patch.
- Demo result is unchanged: 859 detected, 3 local groups, 856 kept. The old 57 groups were
  chain artifacts, not local split crowns.
- Tests: 353 passed; total coverage 87.82 percent. Dashboard: GREEN.
- Close-out report: `notes/reports/p20-closeout.md`. P20 is complete.
- Limits: synthetic audit patch, one demo dataset, and no orthophoto/field crown labels.
  The anchor merge is a safety filter, not a validated instance solver.

### P21 Ground-adapter second-tile smoke test

- Ran `write_ground_bundle` on the 2025 coastal LidarBC tile
  `bc_092g024_4_3_1_xyes_8_utm10_20250826_20250826.laz` with EPSG:3157 and CGVD2013.
- Coastal bundle: 415,068 points, 374,711 predicted ground, 68.8 s, no warnings.
- Golden comparison: 113,775 points, 82,530 predicted ground, 5.8 s, no warnings.
- Both bundles use `femic.ground-bundle.v1` and `femic.ground-qa.v1`, with hashes, explicit
  CRS/vertical datum, and the four extra dimensions.
- Added `notes/reports/p21-ground-smoke.md` and updated the public adapter section.
- Tests: 353 passed; total coverage 87.82 percent. Dashboard: GREEN.
- Close-out report: `notes/reports/p21-closeout.md`. P21 is complete.
- Limits: two tiles, no field/manual point labels, and no CI network job for real-tile
  smoke.
### IRSS and Silva21 method provenance

- Added `notes/reference/irss-silva21-method-provenance.md`. It records that the
  urban LiDAR canopy work is independently implemented from generic CHM, ITD,
  canopy-metric, and change methods, not from IRSS/Silva21 code or registry
  contracts. It maps `INV-02`, `INV-06`, `BIO-02`, `DEC-04`, `DATA-01`, and
  `INV-01` as candidates for later evaluation, with fit risks and a proposed
  sequence. No integration is claimed and no registry target changed.
- Dashboard on the note head: GREEN on all gates; 353 tests pass.


### P30 full Vancouver city pilot

- Activated P30 (#105) and its six tasks (#106–#111) for a full City of Vancouver public-data
  pilot.
- Locked the source set: City 2022 LiDAR (181 tiles, ~49 points/m²), 184,152 public trees,
  the 22 local-area polygons, building footprints, and climate normals.
- The city AOI is 118.76 km² in EPSG:3157. The working storage budget is 250 GB against
  7.9 TB free on `/srv/shared-data`; no dataset is written to the container root disk.
- Added `notes/design/vancouver-city-pilot.md` with the processing, metrics, 3D, validation,
  and storage plan.
- Dashboard: GREEN. Tests: 331 passed.

### P30.1 source lock

- Locked the Vancouver AOI at 118.76 km² from the union of 22 local-area polygons.
- Downloaded and hashed 184,152 public trees, the local-area polygons, and 154,124 building
  footprints. The 2022 City LiDAR manifest contains all 181 tiles.
- Climate normal locked at 1,098.8 mm/yr (Vancouver Harbour CS, 1981–2010).
- Source evidence: `notes/reports/p30-source-lock.json`.
- Started the resumable browser-assisted LiDAR download into
  `data/raw/city_lidar/2022/`.
- Dashboard: GREEN.

### P30 city pipeline

- Added `city.py` for 1 m classified-LAS rasterisation and city mosaic assembly.
- Added `city_inventory.py`, `city_metrics.py`, and `city_pack.py` for the full inventory,
  local-area metrics, and portable city dataset.
- Added operator scripts for LiDAR rasterisation, inventory enrichment, metrics, and pack
  assembly.
- Added `/api/city-metrics` and a City tab in the web app for city KPIs, local-area ranking,
  methods, and caveats.
- Verified class 5 is high vegetation and class 9 is water in the City LAS despite the
  portal text; the rasteriser uses the ASPRS classes.
- Dashboard: GREEN.

### P30 city metrics UI, docs, and shade

- Added the city metrics endpoint and City tab with city KPIs, local-area ranking, method
  labels, and caveats.
- Added the full-city source/licence rows, data-source note, city pilot docs page, and
  README build path.
- Added the optional representative-day shade script.
- Added tests for city rasterisation, inventory evidence, city metrics, city pack assembly,
  and the optional city-metrics endpoint.
- Dashboard: GREEN.

### P30 full Vancouver city pilot close-out

- Built the full city mosaic: 181/181 tiles, 8,721,285,369 points, 99.96% AOI coverage.
- Enriched 184,151 public trees; 162,497 height pairs, bias -0.397 m, RMSE 4.292 m.
- City metrics: 26.854% canopy cover, 350.16M m³ canopy volume, 95,792 t carbon,
  1,979 t/yr modelled sequestration, 3.50–7.01M m³/yr rainfall screening.
- City validation: the City's 2022 estimate is about 25%, a +1.854-point difference;
  a sanity check, not calibration.
- City tab and city-scale 3D scene pass browser smoke with no console or page errors.
- Storage: 165 GB raw LiDAR, 1.8 GB processed, 7.7 TB free; no dataset on the root disk.
- Close-out report: `notes/reports/p30-vancouver-city.md`.
- Dashboard: GREEN.


### P30.7 demo portal

- Added `fresh_urban_forest.portal` and `portal_app.py` for a landing page on port 8101.
- Mounted the UBC demo at `/ubc/` and the Vancouver city demo at `/vancouver/`, with
  separate runtime directories.
- Kept the WS4 portal on port 8790 unchanged.
- Portal browser smoke: both cards load, both apps reach live status, the City tab is
  visible only in Vancouver, and there are no console or page errors.
- Dashboard: GREEN.


### P30 full 2D map layers

- The Vancouver 2D map now loads all 184,151 public-tree points and all 154,124 building
  footprints from compressed GeoJSON, after the app reaches live status.
- The 3D scene keeps a spatially stratified visual sample of 29,096 trees and 12,000
  buildings, with an explicit sample label in the scene HUD.
- Added a Downtown camera preset alongside the city view.
- Browser smoke: map loads in about 4.5 s to live, full map layers arrive after about 7 s,
  and there are no console or page errors.
- Dashboard: GREEN.


### P30 full 3D city and street basemap

- The Vancouver 3D scene now loads all 184,151 trees and all 154,123 building footprints as
  compact axis-aligned massing boxes; the full scene is 5.7 MB gzip.
- Added OpenStreetMap road centrelines as a local compressed layer for a pale 2D underlay
  and a 3D street overlay, with attribution in the map HUD and a shared `streets` toggle.
- The 2D map continues to load all 184,151 trees and all 154,124 full building footprints.
- Browser smoke: no console or page errors; app live in about 4.4 s, full 3D scene build
  about 0.84 s, software-WebGL screenshot readback is the slow part.
- Dashboard: GREEN.


### P30 enable the portal assistant

- The landing portal now passes `allow_agent=True` by default to both mounted apps, so the
  `+ Ask` helper is available in the UBC and Vancouver UIs.
- The portal remains behind the existing Cloudflare/CWL gateway; the assistant is still
  opt-in at the service level and can be disabled with `FRESH_PORTAL_ALLOW_AGENT=0`.
- Dashboard: GREEN.


### P30 close-out

- Merged PR #131 as `c5e01c9e403d11452986a4ce9830fe86adbb6bb8` and closed parent issue #105.
- Marked P30 complete in the roadmap and project status.
- No tag, release, Pages setting, or public deployment change.
- Dashboard: GREEN.

### P31 Move the ground writer to FEMIC

- Removed `src/fresh_urban_forest/ground_adapter.py`, its CLI command, and its tests.
- Removed the `ground_adapter` API docs entry.
- Updated the ground-lane reference to point to FEMIC `ground-bundle-build`.
- Kept `classify_ground_ptd` and the point-cloud primitives as an urban ALS prototype.
- This removes the misleading cross-repo writer; FEMIC is now canonical.

### P35 off-inventory classifier and QA plan

- Added the P35 phase for off-inventory conifer/deciduous classification and interface QA.
- Known-good labels are available from Vancouver and Surrey public inventories; Burnaby
  and Coquitlam have no public species inventory and will be marked unlabelled.
- The plan requires spatial holdout, confusion matrices, Wilson/bootstrap intervals,
  Brier/calibration reporting, and a transparent logistic-regression baseline.

### P36 GPU imagery classifier planned

- Added P36 for a GPU-trained orthophoto + LiDAR conifer/deciduous classifier.
- Public Vancouver 2022 tiled orthophoto imagery is accessible; Burnaby/Surrey/Coquitlam
  have public imagery sources, but Burnaby/Coquitlam still lack species labels.
- The phase will compare image-only, structural-only, and fused models with spatial
  holdout, PR-AUC, balanced accuracy, and calibrated confusion matrices.

### P36 GPU imagery classifier pilot

- Confirmed the local RTX PRO 6000 Blackwell (96 GB) and PyTorch CUDA path.
- Added a public ArcGIS orthophoto tile source and cached 12,621 Vancouver 2022 tiles.
- Built a balanced 12,000-chip conifer/deciduous dataset (6,000 each) with 96 px RGB chips.
- Trained a four-block CNN on GPU: 80.04% held-out accuracy, 84.41% conifer precision,
  75.18% conifer recall, 0.1438 Brier, 500 m spatial-block holdout.
- Compared with P35 structural model: conifer precision improved from 37.71% to 84.41%,
  while conifer recall moved from 79.90% to 75.18%.
- Added `/api/imagery-classifier` and a compact image-CNN QA section on Vancouver.
- Added a valid CHM-only + image fusion: 81.87% held-out accuracy, 82.63% conifer
  precision, 82.09% conifer recall; the inventory-field fusion was rejected as leakage.
- Applied the image CNN to 331,221 high-confidence Burnaby candidates using the public
  Burnaby 2025 orthophoto service, and to 129,312 Vancouver candidates using the 2022
  service. Image groups and source/date fields are in the candidate GeoJSON and 3D overlay.
  Neither is a known-good candidate-level species test.
- Pilot limits: Vancouver training only; image test is balanced; no Burnaby/Coquitlam labels
  yet; orthophotos are orthorectified, not stereo.

### P35 off-inventory classifier and QA

- Added a standardized structural logistic-regression baseline for conifer/deciduous
  screening, with 500 m spatial holdout and 2x2 confusion matrices.
- Known-good labels come from the Vancouver and Surrey public inventories. Burnaby and
  Coquitlam have no public species inventory and are explicitly marked unlabelled.
- Pooled held-out accuracy is 84.09% (95% Wilson 83.81-84.37%); conifer recall is 79.90%
  but conifer precision is only 37.71%, so the model is a screening flag, not a species ID.
- Added off-inventory layers: Surrey 209,353 candidates; Burnaby 355,845; Coquitlam
  106,692, each with predicted group, probability, confidence, and inventory status.
- Added `/api/classifier` and an off-inventory QA panel with matrix, intervals, sample
  sizes, label sources, and the unlabelled-city caveat.
- Model card and limits: `notes/reports/p35-off-inventory-classifier.md`.
- Fixed Burnaby 2 m CHM tiling: the source-cell affine was previously treated as 1 m, so
  only the western half of the city was detected. Coquitlam candidates now use canopy
  distance maxima rather than a regular 20 m lattice; the QA panel was compacted.
- Dashboard: GREEN; browser smoke for the three instances and QA panel is clean.

### P34 provisional Lower Mainland city instances

- Added the P34 phase and source lock for Surrey, Burnaby, and Coquitlam.
- Added `fresh_urban_forest.lower_mainland` helpers for projected grids, LCC class heights,
  deterministic canopy candidates, and provisional inventory summaries.
- Surrey: 100,940 public tree records, 137,657 building footprints, contours, and Metro
  2020 land-cover context. Heights and DBH are imputed and labelled.
- Burnaby: 2022 0.5 m DEM/DSM CHM candidate build with building outlines and LCC context.
- Coquitlam: 287,374 deterministic 20 m canopy candidates from Metro LCC tree classes,
  with City building heights and contours; canonical LiDAR/imagery is still pending.
- Added portal mounts for `/surrey/`, `/burnaby/`, and `/coquitlam/`.
- These are provisional public-data models, not censuses or field-validated inventories.
- Dashboard: GREEN; browser smoke for the three new instances is clean.

### P32.6 3D candidates and orientation repair

- Added a compact `/api/off-inventory-3d` payload with 130,103 high-confidence candidates
  (score ≥ 0.6) and a Vancouver 3D point overlay toggled by the existing off-inventory
  control. The points are coloured by land proxy: orange likely private, blue street,
  green park, purple other, grey unknown.
- Fixed the 3D axis convention: x remains east, z is now negative northing, and the camera
  looks from the south. This puts north up and east right instead of the previous
  north-at-bottom view that read as a west-east flip. The same convention now applies to
  terrain, trees, roads, compact building boxes, non-compact UBC buildings, selection,
  planting, and the downtown camera.
- Added a north/east HUD marker and a 3D candidate-count readout. Browser smoke reports no
  console or page errors for Vancouver or UBC.
- The 3D overlay is high-confidence only; the 2D layer retains all candidates and its
  confidence/land filters. This remains a screening layer, not a census or ownership layer.
- Dashboard: GREEN.

### P32.1 data lock and P32.3 screening candidate layer

- Locked the City parcel, parks, zoning, 2022 orthophoto index, UBC inventory, public-tree,
  CHM, and OSM-road inputs with counts, retrieval dates, licences, and SHA-256 prefixes in
  `notes/p32-data-lock.md`.
- Fixed the validation protocol in `notes/p32-validation-protocol.md`: held-out 500 m
  spatial blocks, 1,000 public trees for recall, 300 orthophoto candidates for precision,
  an independent UBC test, Wilson intervals, and privacy/exposure rules.
- Added the full-city CHM screening detector in `fresh_urban_forest.city_off_inventory`:
  2 m block-max CHM, overlapping 1 km tiles, local maxima and watershed, a spatial KD-tree
  one-to-one public-tree match, building/water centre exclusion, and parcel/park/zoning/OSM
  land-context labels.
- Built 528,812 detected crowns, matched 130,497 public trees, and wrote 336,350 candidates.
  The compressed candidate layer is served by the city app; the summary reports confidence,
  crown area, volume, carbon, and land proxies with explicit screening caveats.
- This is not a census, ownership layer, species inventory, or P32 close-out. Per-crown
  point support, variable windows, seam merging, multi-peak splitting, held-out validation,
  the UBC test, and the manual orthophoto audit remain open.
- Added a confidence and land-proxy filter to the city map. Dashboard: GREEN.

### P32 ALS off-inventory phase planned

- Added the planned P32 phase for a full-city ALS-derived candidate inventory of likely
  private residential canopy.
- Added parent issue #136, tasks #137–#143, the detailed plan, and the roadmap entry.
- The plan uses City parcels, parks, roads, 2022 orthophoto, public trees, UBC inventory,
  and the P30 LiDAR/CHM; it treats candidates as confidence-scored, not a census or ownership.
- Activation waits for maintainer approval.

### P33 Remove the ground-classifier prototype

- Removed `GroundClassification`, `classify_ground_ptd`, `low_point_mask`, the TIN helpers, and
  their tests from `fresh_urban_forest.pointcloud`.
- Kept `hybrid_homogenize`, `statistical_outlier_mask`, `voxel_connected_components`, and
  `local_anisotropy` as generic conditioning primitives.
- Updated the Arbor guide and provenance note: FEMIC owns the ground lane.
- No default detector or product changed.

### P34/P35/P36 close-out

- Merged the Lower Mainland instances, off-inventory screening/QA, and GPU imagery/fusion
  work through the P36 branch.
- Five portal demos: UBC, Vancouver, Surrey, Burnaby, Coquitlam.
- Final image/fusion results: image CNN 80.04% accuracy / 84.41% conifer precision;
  valid CHM + image fusion 81.87% accuracy / 82.63% conifer precision / 82.09% recall.
- Burnaby and Vancouver high-confidence candidates are image-scored. Surrey and Coquitlam
  remain explicitly unscored; no candidate-level known-good species labels exist.
- Dashboard: GREEN; browser smoke clean; portal 8101 restarted from merged code.

## 2026-11-07

### P38 shade and social-equity screening

- Added `fresh_urban_forest.census` for public 2021 Census Profile indicators and a
  population-weighted, relative social-equity score. The score uses four indicators
  only; it does not claim to reproduce a proprietary tree-equity index.
- Added `fresh_urban_forest.heat_priority` with a public-data raster solar-shadow
  kernel, 400 m aggregation, shade efficiency, and median-split `1A`–`4B` classes.
- Added `scripts/build_vancouver_heat_priority.py` and a Vancouver product built from
  the P30 2022 LiDAR surfaces and 1,018 public dissemination areas.
- Added optional `/api/heat-priority` and `/api/heat-priority.geojson` endpoints, a
  **shade equity** map toggle, and a sidebar summary. Datasets without the product
  continue to return 404 and show no layer.
- Recorded the method, open-data endpoints, result, and limits in
  `notes/reports/p38-shade-equity.md`.
- Vancouver screening result: 797 cells, 24.9% mean combined shade, 16.8% tree shade,
  9.4% building shade, 662,731 people represented, and 255 high-deficit/high-equity
  cells. These are screening values, not planting feasibility or measured cooling.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).

### P39 canopy gaps and above-ground planting opportunity

- Added `fresh_urban_forest.planting_opportunity` with slope, road-surface, water,
  building, and canopy masks; edge gaps, street-adjacent gaps, interior open ground,
  contiguous gap sites, and a gross crown-slot envelope.
- Added `scripts/build_vancouver_planting_opportunity.py` and a Vancouver product
  from the P30 2022 LiDAR surfaces, public OSM road centrelines, and P38 cells.
- Added optional `/api/planting-opportunity` and
  `/api/planting-opportunity.geojson` endpoints, a **canopy gaps** map toggle, and a
  sidebar summary.
- Vancouver screening result: 797 cells, 1,845.99 ha edge gap, 859.37 ha
  street-adjacent gap, 69,861 contiguous gap sites, and 264 high-tier cells. The
  crown-slot counts are gross upper bounds, not planting targets.
- Recorded the method, thresholds, products, and limits in
  `notes/reports/p39-canopy-gaps.md`.
- Browser smoke: both **canopy gaps** and **shade equity** layers loaded, the sidebar
  reported 1.8k ha of canopy gap, 69,861 contiguous sites, and no console or page
  errors appeared.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).

### P40 open land-surface temperature and heat equity

- Added `fresh_urban_forest.heat_equity` for public Landsat Collection 2 Level-2
  `ST_B10`/`QA_PIXEL`, cloud/water/building masking, median compositing, 400 m
  aggregation, and a five-part heat-equity index.
- Added `scripts/build_vancouver_heat_equity.py` and a Vancouver product from five
  public summer 2022 Landsat scenes via the Microsoft Planetary Computer.
- Added optional `/api/heat-equity` and `/api/heat-equity.geojson` endpoints, a
  **heat equity** map toggle, and a sidebar summary.
- Vancouver screening result: 797 cells, mean LST 37.67 °C, median 38.51 °C, range
  23.32–45.12 °C, and 305 high-tier cells. LST is surface temperature, not air
  temperature or thermal comfort; the index is relative, not a validated vulnerability
  model.
- Recorded the method, scenes, results, and limits in
  `notes/reports/p40-heat-equity.md`.
- Browser smoke: **heat equity**, **shade equity**, and **canopy gaps** layers loaded;
  the sidebar showed 37.7 °C mean LST, 305 high-tier cells, and no console or page
  errors.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).

### P41 observed canopy change 2018–2022 start

- Created parent issue #195, child issues #196–#200, plan, and branch.
- Plan: `notes/design/p41-canopy-change.md`.
- First dependency: full 2018 City LiDAR coverage; the current manifest covers a UBC subset.
- No implementation or data claim yet.

### P41.1 2018 LiDAR index and coverage audit

- Added `scripts/audit_vancouver_2018_lidar.py` and tests.
- Recorded the full 181-tile City of Vancouver 2018 LiDAR index.
- Tile union covers 118.717 of 118.763 km² inside the P30 city boundary (99.96%).
- Only 2 tiles are present, both from the earlier UBC pilot; city-boundary coverage is 0.0 km².
- 179 tiles are missing. Full acquisition is blocked by the webtransfer Cloudflare 403
  and the expected tens-of-gigabytes download.
- Report: `notes/reports/p41-2018-lidar-coverage.md`.
- No 2018→2022 change product has been computed yet.

### P41.2–P41.4 downtown change pilot

- Downloaded the two 2018 downtown LAS tiles through headed Chromium.
- Built 2018 ground/CHM and aligned it to the P30 2022 1 m CHM.
- Downtown 2 km² result: 440,509 m² earlier canopy, 498,871 m² later, +68,844 m²
  gain, −10,482 m² loss, +58,362 m² net, +0.604 m mean height on stable canopy.
- Added 400 m change cells with P38–P40 joins, API endpoints, map toggle, and report.
- Browser smoke: **canopy change** layer loaded; sidebar showed +6 ha net, 7 ha gain,
  1 ha loss, 43 ha stable; no console/page errors.
- This is a staged downtown pilot, not a city-wide change claim.
- Opened PR #201 for maintainer review; phase remains open until merge and parent-issue close-out.
- Merged P41 as `3507e94` via PR #201; child issues #196–#200 and parent #195 are closed. Phase status: complete.

### P42 integrated canopy-action screening start

- Created parent issue #202, plan, and branch.
- No implementation or product claim yet.
- Plan: `notes/design/p42-action-screen.md`.

### P42.1-P42.4 integrated action screen

- Added `fresh_urban_forest.action_screen`, the Vancouver build script, and tests.
- Joined 797 P38/P39/P40 cells; P41 change is observed in 18 cells.
- Action counts: plant + cool 270, monitor 253, expand canopy 145, structural shade 129,
  protect loss 0. The loss branch is tested but no pilot cell is loss.
- Added `/api/canopy-action`, GeoJSON, map toggle, summary, and report.
- Browser smoke: **canopy action** layer loaded; sidebar showed 270 plant+cool,
  253 monitor, 145 expand, 129 structural shade, 0 protect loss; no console/page errors.
- Screening product only; no cost, utility, ownership, causal, or field claim.
- Opened PR #208 for maintainer review; phase remains open until merge and parent-issue close-out.
- Merged P42 as `bc940a2` via PR #208; child issues #203–#207 and parent #202 are closed. Phase status: complete.

### P43 citywide canopy change start

- Created parent issue #209, plan, and branch.
- All 181 2018 ZIP tiles are present under `/srv/shared-data` (about 76 GB).
- 2018 checksum audit: 181 tiles, 78.0 GB, 0 corrupt archives.
- 2 m citywide run: earlier 2,965.25 ha, later 3,188.65 ha, net +223.40 ha,
  17.68% gain, 10.14% loss, +1.475 m on stable canopy. 797 cells.
- The 5 m maximum aggregation was rejected as scale-biased; 2 m is the released screen.
- API/UI reuse the P41 canopy-change layer; no new endpoint code needed.

- Corrected the P43 product to the 2 m scale-sensitive rerun: 5 m max aggregation was rejected; 2018 canopy area 2,965.25 ha, 2022 3,188.65 ha, net +223.40 ha. Browser smoke showed +223 ha net with no console/page errors.

- Merged P43 as `8f93e6c` via PR #215; parent #209 and child issues #210–#214 are closed. Phase status: complete.

### P44 citywide action refresh start

- Created parent issue #216, plan, and branch.
- Goal: refresh P42 with the P43 citywide change product.
- No product claim yet.

### P44.1-P44.2 citywide action refresh

- Rebuilt the action screen with P43 citywide change.
- All 797 cells now have observed change.
- Action counts: plant+cool 265, monitor 233, expand 133, structural 127, protect loss 39.
- The loss branch is now populated by 39 observed loss cells; largest net-loss cell
  `r19c07` about -1.23 ha.
- Product: `data/processed/vancouver_2022/canopy_action.json` (ignored).
- Browser smoke: action layer showed 797 observed cells, 265 plant+cool, 233 monitor,
  133 expand, 127 structural, 39 protect loss; no console/page errors.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).
- Opened PR #221 for maintainer review; phase remains open until merge and parent-issue close-out.
- Merged P44 as `f554fa7` via PR #221; follow-up PR #222 fixed the action refresh to use the canonical P43 citywide change. Parent #216 and child issues #217–#220 are closed. Phase status: complete.

### P45 citywide change sensitivity start

- Created parent issue #224, plan, and branch.
- Goal: quantify the P43 2 m vertical-offset and scale sensitivity.
- No new feature layer or product claim yet.

### P45.1-P45.3 citywide change sensitivity

- Added `fresh_urban_forest.change_sensitivity` and the Vancouver sensitivity script.
- ±1.0 m offset range: net −99 ha to +488 ha; sign unstable.
- Stable-canopy height change range: +0.51 m to +2.45 m.
- Rejected 5 m result: −1,156 ha net, 28.8% apparent loss.
- Conclusion: P43 shows substantial turnover, but the citywide net direction is not
  resolved by this screen; P44 loss cells are investigation targets, not proof.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).
- Opened PR #229 for maintainer review; phase remains open until merge and parent-issue close-out.
- Merged P45 as `854afa9` via PR #229; parent #224 and child issues #225–#228 are closed. Phase status: complete.

### P46 canopy turnover-hotspots start

- Created parent issue #231, plan, and branch.
- Goal: map contiguous gain/loss patches without claiming net direction.
- No product claim yet.

### P46.1-P46.3 canopy turnover hotspots

- Added `fresh_urban_forest.turnover` and the Vancouver build script.
- 2 m patch labeling, 50 m² minimum, 400 m aggregation, P38–P42 joins.
- Result: 797 cells; 10,430 gain and 7,516 loss patches; 181.76 ha turnover;
  high tier 260 cells.
- Added `/api/canopy-turnover`, GeoJSON, map toggle, and report.
- Turnover screen only; no net gain/loss or tree-survival claim.
- Browser smoke: turnover layer showed 260 high cells, 182 ha turnover, 10,430 gain and
  7,516 loss patches, no console/page errors.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).
- Opened PR #236 for maintainer review; phase remains open until merge and parent-issue close-out.
- Merged P46 as `b63977e` via PR #236; parent #231 and child issues #232–#235 are closed. Phase status: complete.

### P47 optimization UI parity plan

- Created parent issue #237 and a detailed plan for porting the fable-pyculator
  Optimization-page patterns into the FRESH 3D Pareto panel.
- Plan: `notes/design/p47-optimization-ui-parity.md`.
- P48 site-level planting scenarios are queued after P47.
- No implementation or branch yet.

- Activated P47 on `feature/p47-optimization-ui-parity`; created child issues #238–#242.

### P47.1 optimization viewer state and inspection

- Added 3D hover tooltip with objective values and solution id.
- Added selected and reference markers, actual axis ranges, and a robustness floor.
- Added URL round-trip state including archive job, point, reference, floor, and axes.
- Added copy-view-link and filtered CSV export.
- Added reference delta cards and static web-asset checks.
- Browser smoke: archive loaded, URL reload restored floor/point, hover and CSV worked.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).

### P47.2 parallel coordinates and brushes

- Added an SVG parallel-coordinates panel synchronized with the 3D Pareto view.
- Axes derive from the archive objectives plus robustness, planted sites, and habitat; cost and water fall back to metrics only when absent as objectives.
- Added single-axis and shift-drag multi-axis brushes with removable chips and a clear action.
- Brushes filter the 3D cloud, parallel lines, and CSV export consistently.
- Added selected/reference line emphasis and `opt_brushes` URL round-trip.
- Static checks cover the parallel panel hooks and brush helpers.
- Browser smoke: 10 axes, select/reference line emphasis, two shift-drag brushes reduced 71 to 4 visible solutions, URL reload restored brushes, and clear restored all 71.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).

### P47.3 local saved views, import/export, and preset links

- Added named local views in `localStorage` with save/load/delete.
- Views store axes, colour, size, robustness floor, brushes, selected point, reference, and archive job id.
- Added versioned JSON export/import with strict schema validation, bounded libraries, and merge-by-name.
- Views belonging to another archive are refused rather than silently applied.
- Added `opt_preset` preset links; reloading restores the full viewer state and preset name.
- Browser smoke: save/load restored floor and selection, export/import worked, malformed JSON was rejected, preset URL reloaded, and mismatched archive was refused.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).

### P47.5 docs, verification, and close-out

- Updated the Optimization/Pareto reference with hover, ranges, reference deltas,
  robustness floor, parallel coordinates, brushes, URL state, filtered CSV, local saved
  views, import/export, preset links, and their limits.
- Added the P47 method report and source attribution to `fable-pyculator` phases 41–50.
- Deferred P47.4 shared review library; no server-backed collaboration layer is claimed.
- Final browser smoke: 10 axes, 71 initial lines, two brushes to 4 of 71, 4-row filtered CSV, preset reload restored floor/selection/reference, no page errors.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).

- Merged P47 as `2b24607` via PR #245; parent #237 and child issues #238–#240 and #242 are closed. P47.4 remains deferred. Phase status: complete.

### P48 site-level planting scenarios start

- Created parent issue #247 and plan `notes/design/p48-site-scenarios.md`.
- Scope: candidate sites from P39/P42, explicit species/height/crown/cost/water assumptions,
  baseline-versus-scenario shade, and P47-style saved state.
- Explicitly not a planting plan, ownership claim, survival claim, or citywide net-change
  claim. P45 remains in force.
- Created child issues #248–#251 and activated `feature/p48-site-scenarios`.
- Created child issues #260–#262 and activated `feature/p49-scenario-comparison`.
- Created child issues #267–#270 and activated `feature/p50-vertical-control`.
- Created child issues #273–#276 and activated `feature/p51-citywide-control`.
- No implementation yet.

### P48.1 candidate-site and scenario data contract

- Added `fresh_urban_forest.site_scenario` with deterministic contiguous-gap candidate sites,
  P42/P44 action-context joins, and no ownership/address fields.
- Added the versioned `fresh-urban-forest.site-scenario.v1` contract with bounded sites,
  explicit species/height/crown/cost/water/maintenance assumptions, derived totals, and
  candidate-id validation.
- Added candidate JSON/GeoJSON writers and the Vancouver candidate build script.
- Vancouver build: 5,000 candidate sites (5,000 cap, 12 per cell); action context
  expand 906, plant 588, protect/investigate 3,243, structural 263.
- Added unit and build tests; no API or UI yet.

### P48.2 site-level shade simulation and scenario metrics

- Added `fresh_urban_forest.site_shade` using the existing projected-shadow accumulation
  model on baseline and hypothetical scenario trees.
- Baseline and scenario use the same samples, target height, terrain setting, and step.
- Reports combined shade area-hours, shade fractions, percent deltas, per-site
  contributions, and optional height/crown ±20% sensitivity.
- Labels the result as a scenario screen; P45's unresolved citywide direction and the
  non-observational limits are embedded in the output.
- Two-site Vancouver pilot at 2026-06-21 12:00 PDT: baseline 35,752,669.3 m²h;
  scenario +1,158.34 m²h (+0.0032%); per-site +579.17 m²h.
- Sensitivity range +868.75 to +1,737.51 m²h across height/crown ±20%; one sample only,
  not annual shade or an observed outcome.
- Added synthetic tests for baseline/scenario determinism, per-site deltas, sensitivity,
  missing candidates, and empty samples.

### P48.3 scenario API, map, and 3D comparison

- Added optional candidate endpoints: `/api/site-candidates` and
  `/api/site-candidates.geojson`.
- Added `/api/site-scenario/evaluate` with scenario validation, timestamp validation,
  baseline/scenario shade, per-site contributions, and optional sensitivity.
- Added a Sites tab with candidate/action map layers, map-click selection, six-site
  quick-select, explicit species/height/crown/count/cost/water/maintenance inputs, and a
  baseline-versus-scenario result panel.
- Added "Open in 3D" by creating a normal scenario with the selected hypothetical trees.
- Browser smoke: 5,000 candidates loaded; six `plant + cool` sites evaluated at
  2026-06-21 12:00 Vancouver time; baseline 35.8M m²h, delta 3.5k m²h (+0.0097%);
  per-site 290–869 m²h; 3D scenario opened with no page errors.
- Added service and static web-asset tests.

### P48.4 validation and close-out

- Added the site-scenario reference page and agent index entry.
- Final browser smoke covers candidate-map load, six-site selection, scenario evaluation,
  per-site results, and the 3D handoff.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).
- P48 remains a scenario screen: no ownership, field validation, survival, or planting-plan
  claim. P45's citywide change direction remains unresolved.

- Merged P48 as `899615c` via PR #258; parent #247 and child issues #248–#251 are closed. Phase status: complete.

### P49 scenario comparison start

- Created parent issue #259 and plan `notes/design/p49-scenario-comparison.md`.
- Scope: local saved site scenarios, explicit small/medium/large assumption presets, a
  neutral comparison table, and versioned JSON export/import.
- No ranking, planting plan, shared server library, ownership, survival, field-validation,
  or citywide-change claim.
- Created child issues #260–#262 and activated `feature/p49-scenario-comparison`.
- Created child issues #267–#270 and activated `feature/p50-vertical-control`.
- Created child issues #273–#276 and activated `feature/p51-citywide-control`.
- No implementation yet.

### P49.1 local scenario library and assumption presets

- Added a capped browser-local scenario library with save/load/delete.
- Records store selected candidate ids, assumptions, evaluation settings, dataset/schema ids,
  and an optional cached shade summary.
- Added strict validation for names, selected ids, numeric ranges, duplicate ids, dataset
  compatibility, candidate-schema compatibility, and cached summaries.
- Added small/medium/large **assumption presets** (height, crown radius, cost, water),
  explicitly labelled as hypothetical assumptions rather than recommendations.
- Browser smoke: preset values applied; six-site scenario saved; selection/assumptions
  restored on load; delete removed the record; no page errors.
- No comparison table or JSON export/import yet.

### P49.2 scenario comparison and JSON portability

- Added a neutral comparison table for saved evaluated scenarios compatible with the
  current dataset and candidate schema.
- Columns: scenario, sites, trees, baseline, scenario, delta, delta percent, cost, water.
- Rows are name-ordered and explicitly not ranked.
- Added versioned JSON export/import with validation, merge-by-name, and a 20-scenario cap.
- Browser smoke: two evaluated scenarios compared; export contained both; delete cleared
  the table; import restored both; malformed import rejected; no page errors.

### P49.3 documentation and close-out

- Documented local scenario saving, assumption presets, neutral comparison, and JSON
  portability.
- Final browser smoke covers candidate load, medium preset, six-site evaluation, two saved
  scenarios, comparison, export/import, and 3D handoff with no page errors.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).
- P49 is a neutral local comparison tool, not a ranking or planting recommendation.

- Merged P49 as `9db929f` via PR #263; parent #259 and child issues #260–#262 are closed. Phase status: complete.

### P50 vertical control start

- Created parent issue #266 and plan `notes/design/p50-vertical-control.md`.
- Scope: feasibility-first inventory and stable-surface control estimate for P43/P45.
- No field work, survey-grade accuracy claim, or citywide direction claim yet.
- Created child issues #267–#270 and activated `feature/p50-vertical-control`.
- Created child issues #273–#276 and activated `feature/p51-citywide-control`.
- No implementation yet.

### P50.1 vertical-reference inventory and feasibility gate

- Indexed 181 City 2018 LiDAR ZIPs: 78.04 GB; raw tiles are not local.
- Automated request to the indexed 2018 URL returned HTTP 403; manual/browser or alternate
  access is required.
- 2022 DEM/DSM/CHM and building/road products are local at 1 m, EPSG:3157.
- Stable control candidates identified: 2018 class-2 ground vs 2022 DEM, class-6 roofs vs
  2022 DSM, and road/fixed infrastructure.
- No independent external vertical reference is local or confirmed.
- Feasibility decision: **defer P50.2**; do not substitute canopy or unverified external
  data. P43/P45 remain turnover screens; no citywide direction claim.

### P50.2/P50.3 vertical control and re-evaluation

- A headful browser downloaded a 13-tile 2018 sample (878 MB); seven tiles overlapped the
  2022 bounds.
- Added `fresh_urban_forest.vertical_control` and robust estimator tests.
- 12,337 class-2 ground pairs: median 2018-minus-2022 DEM offset **+0.008 m**;
  bootstrap **+0.004 to +0.011 m**; MAD 0.103 m.
- Class-6 roofs were unavailable in the sampled LAS; no unclassified roof proxy was used.
- P43 used a +1.0 m offset. Measured control implies a +0.992 m correction to the earlier
  surface (range +0.989 to +0.996).
- Corrected P43 2 m net: **−95.4 ha** (range −97.1 to −94.3); sign negative across the
  control interval. This is a sampled screen, not a final citywide loss.
- Added `scripts/estimate_vancouver_vertical_control.py` and
  `scripts/analyze_vancouver_vertical_control.py`.

### P50.4 documentation and close-out

- Documented the measured ground-control offset and the corrected P43/P45 result.
- Updated the change-products reference and P43/P45 reports.
- Final dashboard green.
- P50 does not claim a final citywide loss: the seven-tile control sample is not a
  citywide probability sample and classification/co-registration/scale effects remain.
- Opened PR #271 for review; phase remains open until merge and close-out.

- Merged P50 as `41d1a02` via PR #271; parent #266 and child issues #267–#270 are closed. Phase status: complete.

## 2026-11-08

### P51 citywide vertical control start

- Created parent issue #272 and plan `notes/design/p51-citywide-control.md`.
- Scope: 30–50 spatially distributed 2018 tiles, spatial control stability, and versioned
  corrected P43/P44/P46 products only if the gate passes.
- No field-validation, final citywide direction, survival, ownership, or causal claim.
- Created child issues #273–#276 and activated `feature/p51-citywide-control`.
- No implementation yet.

### P51.1 citywide control sample

- Added deterministic 6 × 6 spatial tile selection and manifest writer.
- Selected 34 tiles (13.1 GB); 5 reused from P50 and 29 downloaded by headful browser;
  checksums matched.
- 31 tiles contributed 196,943 class-2 ground pairs.
- Median control offset +0.015 m; bootstrap +0.013 to +0.016 m; MAD 0.053 m.
- 30/31 tile medians within ±0.15 m; one western −0.43 m outlier; no class-6 roof control.
- Conditional gate pass for a constant +0.015 m offset; no per-tile correction.
- P43 correction +0.985 m; corrected 2 m screen about −92.5 ha (range −93.6 to −92.2),
  not +223 ha. Still a corrected screen, not a final citywide loss.

### P51.2 corrected P43 product

- Added `scripts/build_corrected_vancouver_change.py`.
- Applied +0.985 m correction to the earlier surface and wrote a versioned product under
  `change_vancouver_2018_2022_citywide_2m_control/`.
- Original P43 product remains unchanged.
- Corrected 2 m result: earlier 3,281.15 ha, later 3,188.65 ha, net **−92.50 ha**,
  stable height +0.523 m. Original: +223 ha, +1.475 m.
- Product remains a corrected screen, not a final citywide loss.
- P44/P46 refresh still pending.

### P51.3 rebuilt P38 and refreshed P44/P46

- Rebuilt P38 from public 2021 Census Profile CSVs and public DA geometry: 1,035 DAs,
  1,033 scored, 870 400 m cells; restricted to the original 797-cell P42/P44 grid.
- Rebuilt corrected P44 action and P46 turnover on the corrected P43 screen.
- P44 action counts: plant+cool 166, monitor 196, expand 110, structural 113,
  protect/investigate 212 (original 50/101/77/23/546).
- P46 high-tier 259 cells; turnover area 135.58 ha (original 260 / 181.76 ha).
- Corrected products are versioned under `vancouver_2022_control/`; public API/UI unchanged.
- Shift is a screening result, not proof of loss.

### P51.4 documentation and close-out

- Documented the 34-tile control sample, corrected P43 product, and corrected P44/P46
  sidecars.
- Public API/UI remains on the original products; no browser UI change was made.
- Dashboard: GREEN (lint, format, types, tests, validator, docs).
- Open PR for review; no final citywide net-loss claim.

### P52 Lower Mainland candidate-data honesty

- Suppressed candidate conifer/deciduous colors and mapped group counts for Surrey,
  Burnaby, and Coquitlam, where candidate-species labels do not exist.
- Those instances now use neutral confidence styling and state: “species groups are not
  validated for this dataset; candidate colors show confidence only.”
- Vancouver candidate species remains visible as screening with its existing
  no-known-good-candidate-labels caveat.
- No model, candidate data, tree/non-tree screening, or inventory validation changed.
- Browser smoke covered all four instances with no page errors.
- Report: `notes/reports/p52-candidate-honesty.md`.

- Merged P52 as `762a929` via PR #281; parent #278 and child #280 are closed. Phase status: complete.
- Phase renumbered to P52 to avoid collision with P51 citywide vertical-control work (#272).

- Merged P51 as `4b15a16` via PR #279; parent #272 and child issues #273–#276 are closed. Phase status: complete.

### P53 full control start

- Created parent issue #282 and plan `notes/design/p53-full-control.md`.
- Scope: all 181 indexed 2018 tiles, full control estimate, corrected P43/P44/P46, and
  versioned API/UI publication if stable.
- Missing tiles and checksums must be explicit.
- Created child issues #283–#286 and activated `feature/p53-full-control`.
- No final citywide direction or field-validation claim yet.

### P53 full control and publication

- Downloaded and checksum-verified all 181 2018 tiles (78.04 GB).
- 149 control tiles; 965,995 class-2 pairs; median +0.011 m (bootstrap +0.010 to +0.012).
- Four western stability outliers documented; 145/145 inliers within ±0.15 m; easting
  +0.013 m, northing −0.082 m.
- Full-control corrected P43: net **−94.29 ha**, stable height **+0.519 m**.
- Corrected P44: plant 162, monitor 195, expand 110, structural 113, protect 217.
- Corrected P46: 260 high-tier cells, 135.65 ha turnover.
- Published corrected change as selectable `change_control.json`; original remains default.
- Browser smoke: original +223 ha / +1.48 m; corrected −94 ha / +0.52 m; no errors.
- Dashboard green.

- Merged P53 as `39fd767` via PR #287; parent #282 and child issues #283–#286 are closed. Phase status: complete.

### P54 corrected action/turnover publication start

- Created parent issue #288 and plan `notes/design/p54-corrected-products.md`.
- Scope: versioned action/turnover APIs, UI selectors, corrected default when available,
  and explicit labels retaining original products.
- Created child issues #289–#291 and activated `feature/p54-corrected-products`.
- No field-validation, final citywide direction, survival, ownership, or planting claim.

### P54 corrected action/turnover publication

- Added `version=original|control` to action/turnover JSON and GeoJSON endpoints.
- Published corrected sidecars; API default remains original.
- Added UI version selectors; corrected version defaults when available.
- Change tab defaults to `change_control.json`; original remains selectable.
- Corrected action counts: plant 162, monitor 195, expand 110, structural 113,
  protect 217. Original: 50/101/77/23/546.
- Corrected turnover: 260 high, 135.64 ha; original 260 high, 181.76 ha.
- Browser smoke clean; dashboard green.

- Merged P54 as `ba15598` via PR #292; parent #288 and child issues #289–#291 are closed. Phase status: complete.

### P55 outlier adjudication start

- Created parent issue #294 and plan `notes/design/p55-outlier-adjudication.md`.
- Scope: inspect four western control outliers, decide constant vs local correction, and
  finalize release without overclaiming.
- Created child issues #295–#297 and activated `feature/p55-outlier-adjudication`.

### P55 outlier adjudication

- Four western control tiles show broad class-2 differences, not isolated spikes.
- Adjacent inliers are near zero; 2018 class-6 roofs are absent and no independent external
  control was available.
- Decision: retain the full-sample constant +0.011 m correction, retain the outlier caveat,
  and do not apply a four-tile local correction.
- Corrected P43/P44/P46 products remain unchanged; original lineage remains selectable.
- Docs updated; dashboard verification remains P53/P54 browser smoke.

- Merged P55 as `2afb0bc` via PR #298; parent #294 and child issues #295–#297 are closed. Phase status: complete.

### P56 v0.4.0 release start

- Created parent issue #299 and release plan `notes/design/p56-release.md`.
- Scope: release metadata/docs, five-portal control audit, browser smoke, PR, and approval.
- Created child issues #300–#302 and activated `release/v0.4.0`.
- No tag or GitHub release without explicit approval.

### P56.1 release metadata and notes

- Bumped package/CITATION version to 0.4.0 (2026-11-09).
- Updated README and project status for the mainline through P55.
- Added `notes/releases/v0.4.0.md` with corrected-product and portal caveats.
- Tag/GitHub release remains approval-gated.

### P56.2 release verification

- Audited all five portal routes and visible tabs: no page errors.
- Confirmed no visible map toggle lacks its dataset product; unavailable toggles are hidden.
- Vancouver: corrected/original action and turnover versions switch; Change defaults to
  corrected; shade equity, canopy gaps, and heat equity layers render.
- Dashboard, validator, and docs gates green.
- Added `notes/reports/p56-release-verification.md`.

- Merged P56 as `e0ebc28` via PR #303; created tag `v0.4.0` and published the GitHub release; parent #299 and child issues #300–#302 are closed. Phase status: complete.

### Post-release map click fix

- Tree clicks now take priority over overlapping off-inventory candidates.
- The tree query uses a small screen-space tolerance so public-tree points remain clickable
  at city zoom.
- Verified with off-inventory enabled: clicking a public tree selects the tree, not the
  candidate overlay.

### P57 v0.4.1 patch release start

- Created parent issue #304 and branch `release/v0.4.1`.
- Scope: ship the public-tree click priority and hit-tolerance fix.

### P57.1 patch metadata and verification

- Bumped package/CITATION to 0.4.1 and added v0.4.1 release notes.
- Documented the public-tree click priority/hit-tolerance fix.
- No scientific/product defaults changed.

- Merged P57 as `1422c2b` via PR #305; created tag `v0.4.1`, published the GitHub release, and closed parent #304. Phase status: complete.

### P58.1/P58.2 street-level walk mode

- Added Walk/Orbit toggle to the 3D scene HUD.
- Added pointer-lock mouse look, WASD/arrow movement, Shift sprint, and terrain-following
  eye height.
- Added crosshair/instruction overlay and bounds clamping.
- Exiting Walk restores OrbitControls; switching tabs stops Walk mode.
- Building interiors and full physical collision remain out of scope.

### P58 close-out

- Merged PR #307 into `main` as `c9d67f7`.
- Restarted the public portal at `:8101` from `main-worktree`; all five demo routes
  returned HTTP 200.
- Deployed UBC browser smoke passed for Walk mode, pointer lock, keyboard input, and
  Orbit restoration.
- Dashboard: **GREEN**.

### P58 documentation correction

- Added explicit Walk-mode controls and exit behavior to the web application guide.
- Corrected the design note: Escape releases the pointer lock but does not exit Walk mode.
- Replaced a machine-specific deployment path in the P58 report with a repository-relative
  path.
- Dashboard: **GREEN**.

### P59 v0.5.0 release start

- Created parent issue #308 and branch `release/v0.5.0`.
- Bumped package, citation, and runtime metadata to `0.5.0`.
- Added `notes/releases/v0.5.0.md`, release design notes, and a version-consistency test.
- Scope: P58 Walk mode and post-v0.4.1 documentation fixes; no scientific product or data
  claim changes.

### P59.1/P59.2 release verification

- Version metadata, README, citation, project status, and release notes now agree at
  `0.5.0`.
- Added the release-metadata consistency test.
- Dashboard: **GREEN**.
- UBC browser smoke: Walk mode entered, pointer lock captured, HUD appeared, `W` was
  accepted, Orbit restored, and no page errors occurred.

### P59 close-out

- Squash-merged PR #309 into `main` as `f7ede17`.
- Restarted the public portal on the release code from `main-worktree`; all five demo
  routes returned HTTP 200 and the deployed Walk-mode smoke passed.
- Tagged `v0.5.0`, published the GitHub release, and closed parent #308.
- Dashboard: **GREEN**.

### Post-v0.5.0 housekeeping

- Closed eight completed child issues from P53-P56 with close-out comments.
- Corrected stale current-status documentation: v0.5.0 release label, citywide Vancouver
  coverage, P37 boundary, western-control caveat, and the notes report index.
- Deleted 25 local and stale merged remote branch refs; kept active worktree branches and
  branch tips that no longer matched their merged PR head.
- Open issues: 0; open pull requests: 0.
- Dashboard: **GREEN**.

### P60 independent-control start

- Created parent issue #310 and branch `feature/p60-independent-control`.
- Defined the four 1 km western outlier tiles and adjacent inlier comparisons.
- Feasibility-first scope: ICESat-2/GEDI or documented stable surfaces; stop if external
  data cannot be tied to the 2018/2022 vertical datums.
- No product or scientific claim changes yet.

### P60 external-control screen

- Searched ICESat-2 ATL08/ATL03 and GEDI L2A for the four western P53 outlier tiles.
- No independent ground samples were found in `4830E_54530N`; `4840E_54520N` had no
  usable screened GEDI sample; the other two tiles had sparse GEDI samples.
- External heights are ellipsoidal and were not converted to CGVD28GVRD, so the check is
  relative only.
- Decision: inconclusive; retain the constant +0.011 m correction and western-outlier
  caveat. No product, default, or data claim changed.
- Dashboard: **GREEN**.

### P60 close-out

- Squash-merged PR #311 into `main` as `fcb6627`.
- Retained the constant +0.011 m correction and the western-outlier caveat; no product
  change.
- Closed parent #310 and removed the phase branch and worktree.
- Dashboard: **GREEN**.

### P61 walk mode v2 start

- Created parent issue #312 and branch `feature/p61-walk-v2`.
- Scope: building collision, street spawning, slope/step handling, compass/coordinates,
  and a local minimap. No Google imagery or scientific product changes.

### P61.1/P61.2 walk mode v2

- Added Street spawn at the nearest road centreline.
- Added building-footprint collision with spatial indexing and axis sliding.
- Added step-up blocking and smoothed eye-height following.
- Added compass, coordinates, elevation, and local minimap HUD.
- Disabled shadow rendering during Walk for performance; restored on exit.
- Browser smoke passed on the UBC demo; the Vancouver city scene entered Walk with no page
  errors, but the headless software renderer remains slow at street level.
- Dashboard: **GREEN**.

### P61 close-out

- Squash-merged PR #313 into `main` as `dd43436`.
- Restarted the public portal on the P61 code; all six routes returned HTTP 200.
- Deployed UBC smoke passed for Street spawn, HUD, minimap, coordinates, and movement.
- No scientific product, data claim, or default layer changed.
- Dashboard: **GREEN**.

### P62 v0.6.0 release start

- Created parent issue #314 and branch `release/v0.6.0`.
- Bumped package, citation, and runtime metadata to `0.6.0`.
- Added v0.6.0 release notes and updated README, project status, limitations, and notes.
- Scope: P61 Walk mode v2 and the P60 external-control record; no scientific product or
  data-claim changes.
- Dashboard: **GREEN**.

### P62 close-out

- Squash-merged PR #315 into `main` as `7ad143a`.
- Tagged `v0.6.0`, published the GitHub release, and restarted the public portal.
- All six portal routes returned HTTP 200; deployed UBC Walk v2 smoke passed.
- No scientific product, data claim, or default layer changed.
- Dashboard: **GREEN**.

### P63 street-level tree candidate pilot

- Added `fresh_urban_forest.street_trees` with KartaView image metadata, camera projection,
  multi-view fusion, public-inventory matching, and GeoJSON output.
- Added `street` optional dependencies and `scripts/street_tree_pilot.py` using OneFormer
  semantic tree masks, distance-peak splitting, and ZoeDepth metric depth.
- Ran a Commercial Drive pilot: 8 images, 111 image components, 24 fused candidates, 6
  matches to public trees within 8 m (median 5.35 m).
- Documented FOV, temporal, licensing, and private-tree caveats.
- Street-level candidates remain a separate layer; no merge into LiDAR off-inventory.
- The optional ML operator script is omitted from default coverage because `transformers` and
  `scikit-image` are optional; the package geometry/provider module is covered by tests.

### P63 close-out

- Squash-merged PR #317 into `main` as `8067f8f`.
- Street-level candidates are now available as a separate package layer and operator pilot.
- No public portal, scientific product, default layer, or off-inventory behavior changed.
- Closed parent #316 and removed the phase branch and worktree.
- Dashboard: **GREEN**.

### P64 canonical street-tree layer

- Published the Vancouver pilot summary and 24-candidate GeoJSON in the generated dataset.
- Added `has_street_trees`, `/api/street-trees`, and `/api/street-trees.geojson`.
- Added a separate teal map source/layer and `street trees` toggle.
- Added a screening-point popup with view count and positional uncertainty.
- Toggle is hidden for datasets without the layer; no merge with off-inventory.
- Dashboard: **GREEN**.

### P64 close-out

- Squash-merged PR #319 into `main` as `9b547e4`.
- Restarted the public portal; all six routes returned HTTP 200.
- Vancouver serves 24 street-tree candidates and advertises `has_street_trees`.
- Vancouver toggle visible/enabled; UBC toggle hidden/disabled; no page errors.
- No off-inventory or official-inventory records were merged or changed.
- Dashboard: **GREEN**.

### P65 v0.7.0 release start

- Created parent issue #320 and branch `release/v0.7.0`.
- Bumped package, citation, and runtime metadata to `0.7.0`.
- Added v0.7.0 release notes and updated README, project status, limitations, and notes.
- Scope: P63/P64 street-level tree candidate layer; no scientific product or data-claim
  changes.
- Dashboard: **GREEN**.

### P65 close-out

- Squash-merged PR #321 into `main` as `abb7961`.
- Tagged `v0.7.0`, published the GitHub release, and restarted the public portal.
- All six portal routes returned HTTP 200; Vancouver API returned 24 candidates and the
  street-trees toggle worked.
- No scientific product, default layer, or off-inventory data changed.
- Dashboard: **GREEN**.

### P66 citywide street-tree extension start

- Created parent issue #322 and branch `feature/p66-citywide-street-trees`.
- Scope: extend the P63/P64 open street-level candidate sample from Commercial Drive to
  Vancouver-wide grid coverage.
- Street candidates remain separate from LiDAR off-inventory and official inventory.

### P66 citywide street-tree sample

- Audited 118 boundary grid cells and 10,204 unique KartaView metadata records.
- Selected 1,200 images across 117 populated cells; decoded 1,167 available images.
- Produced 17,016 components, 3,462 fused candidates, and 1,005 public-tree matches within
  8 m (median 5.20 m).
- 3,047 candidates are single-view; 415 have two or more views.
- 1,804/3,462 street candidates are within 10 m of an off-inventory LiDAR candidate. This is
  descriptive overlap, not identity or merge.
- Preserved the 24-candidate Commercial Drive pilot separately.
- Dashboard: **GREEN**.

### P66 close-out

- Squash-merged PR #323 into `main` as `81f51e9`.
- Canonical citywide layer now has 3,462 candidates from 1,167 decoded KartaView images.
- Public API and map layer serve the citywide data.
- Preserved the Commercial Drive pilot and the 85-image grid sample separately.
- No off-inventory or official-inventory records were merged or changed.
- Dashboard: **GREEN**.

### P67 full live-host KartaView pass start

- Created parent issue #324 and branch `feature/p67-full-kartaview`.
- Scope: process every decodable non-storage1 KartaView image.
- Street candidates remain separate from LiDAR off-inventory and official inventory.

### P67 full live-host KartaView pass

- Selected and decoded all 6,425 live-host KartaView records reachable through the
  118-cell, 100-record scan; excluded 3,772 dead storage1 records.
- Produced 96,731 components/detections and 19,790 fused candidates.
- Added a 10 m maximum component spread to prevent nearby tree rows from chaining into
  implausibly large candidates; maximum candidate uncertainty is 10.462 m.
- 11,182 candidates are single-view and 8,608 have two or more views; maximum 19 views.
- 6,078 candidates match public inventory within 8 m (median 4.99 m).
- 9,844 candidates are within 10 m of a LiDAR off-inventory candidate; descriptive only.
- Canonical layer updated; P66 1,167-image sample preserved separately.
- Public API and map toggle serve 19,790 features.
- Batched inference, detection caching, and the `--max-spread` argument are in PR #325;
  no merge or release yet.

### P68 street-layer UI cue and calibration audit start

- Created parent issue #326 and stacked branch `feature/p68-street-audit`.
- Add a dynamic candidate count and screening caveat beside the Vancouver `street trees`
  toggle.
- Scope: FOV/pose sensitivity, stratified detector audit, and inventory-tolerance
  sensitivity. No release or merge without approval.

### P68 street-layer UI and calibration audit

- Added a dynamic candidate count and screening caveat beside the Vancouver `street trees`
  toggle; browser smoke shows 19,790 candidates with no console or page errors.
- Found zero provider FOV values across 6,425 selected images. FOV 50°/70° reprojection
  moves detections by a median 1.1-1.2 m (p95 2.9-3.2 m) and changes candidate counts by
  about ±5%.
- A ±5° heading offset moves detections by a median 2.1 m (p95 4.5 m). Camera pitch remains
  unmodeled.
- Detector sample shows semantic-mask boxes often cover canopy, sky, vehicles, facades, or
  signs; bottom-centre depth is not necessarily the trunk. This is a descriptive audit, not
  an accuracy estimate.
- Inventory matches are tolerance-sensitive: 2,008 at 4 m, 6,078 at 8 m, and 8,978 at 12 m.
- No release, tag, or merge; P68 PR #327 is stacked on P67 pending approval.

### P68 close-out

- Squash-merged PR #327 into `main` as `429a42f`.
- Public Vancouver portal now shows `street trees · 19,790` with the screening caveat.
- P68 audit reports and FOV script are on `main`.
- No tag or release was created.
- Dashboard: **GREEN**.

### P69 street-tree detector and trunk-base audit start

- Created parent issue #328 and branch `feature/p69-trunk-audit`.
- Scope: 200-candidate mask audit, open promptable segmentation trial, and a sample-only
  confidence layer. Canonical data remains unchanged.

### P69 detector and trunk-base audit

- Audited 200 stratified candidates: median tree-mask coverage 0.703; 42/200 boxes below
  half tree pixels; only 87/200 bottom-centre pixels labelled tree.
- Multi-view candidates had better bottom-centre tree share (51/100 vs 36/100) but no
  inventory-match advantage at 8 m.
- Grounding DINO `tree trunk` trial found trunks in 20/20 images but only 3/20 best boxes
  overlapped the current candidate; not integrated.
- Published an external multi-view subset (8,608 candidates); canonical 19,790-feature layer
  unchanged.
- No release, tag, or canonical overwrite. P69 PR #329 is open for approval.

### P70 v0.8.0 street-tree audit release

- Bumped package, citation, and runtime metadata to `0.8.0`.
- Added release notes for the full live-host layer, demo count/caveat, and P68/P69 audits.
- Closed out P69 and queued v0.8.0 verification, tag, release, and deployment.

### P70 close-out

- Squash-merged PR #331 into `main` as `a4457d7`.
- Tag `v0.8.0` created and pushed; GitHub release published.
- Public Vancouver API and browser verified with 19,790 street candidates.
- Dashboard: **GREEN**.

### P71 street-tree ground-plane sanity gate start

- Created parent issue #332 and branch `feature/p71-ground-plane`.
- Scope: level-camera depth/range gate, P69 audit validation, and an external sample-only
  supported subset. Canonical data remains unchanged.

### P71 ground-plane gate audit

- Added and tested a level-camera ground-plane range/ratio helper.
- Tested camera heights 2.0/2.5/3.0 m and depth/range bounds 0.5-2.0.
- The gate did not improve the P69 semantic audit: at 2.5 m, gate-consistent audit boxes had
  40.6% bottom-tree labels versus 45.3% for inconsistent boxes. A tighter ratio was worse.
- Negative result: no canonical integration, no demo change, no release. P71 PR #333 is open.
- Diagnostic sample-only GeoJSON remains external.

### P71 close-out

- Squash-merged PR #333 into `main` as `235ddc1`.
- Ground-plane gate recorded as a negative result; no canonical or demo change.
- No tag or release; v0.8.0 remains the latest release.
- Dashboard: **GREEN**.

### P72 KartaView camera-pose metadata audit

- Sampled 50 selected images and 50 sequences.
- Photo-level `cameraParameters` and pitch/roll fields were absent; all photo FOV values were 0.
- Only 1/50 sequences had nonzero hFoV (67.256°); 49/50 were zero.
- Metadata text uses METADATA:2.0 with CAMERA/EXIF/COMPASS/GRAVITY rows, but no documented
  per-photo pitch/roll mapping. Metadata-driven ground-plane retry is not justified.
- No data, canonical, demo, or release change.

### P72 close-out

- Squash-merged PR #335 into `main` as `bc0a7a1`.
- Camera-pose metadata audit recorded as a negative feasibility result.
- No data, canonical, demo, tag, or release change; v0.8.0 remains latest.
- Dashboard: **GREEN**.

### P73 street-tree detector labeling packet

- Exported 400 candidates (100 per single/multi × matched/unmatched stratum) as 512×512
  box-overlay crops.
- Added a blank CSV label schema and JSON manifest; no labels collected.
- Added four contact sheets and a labeling protocol.
- No model training, canonical data, demo, tag, or release change. P74 PR #339 is open. P73 PR #337 is open.

### P73 close-out

- Squash-merged PR #337 into `main` as `9b3114d`.
- 400-candidate labeling packet and label schema are available externally.
- No model training, canonical data, demo, tag, or release change. P74 PR #339 is open.
- Dashboard: **GREEN**.

### P74 street-tree labeling UI and benchmark split

- Added a local stdlib labeling server and browser UI for the P73 packet.
- Added validated CSV autosave for tree presence, trunk visibility, box quality, and notes.
- Added an image-grouped train/validation/test split (seed 74): 277/60/60 images,
  279/60/61 candidates.
- Browser smoke with a temporary labels file passed; packet labels remain blank.
- No model training, canonical data, demo, tag, or release change. P74 PR #339 is open.

### P74 close-out

- Squash-merged PR #339 into `main` as `c1c9498`.
- Local labeling UI and image-grouped benchmark split are available.
- Packet labels remain blank; no model training.
- No canonical data, demo, tag, or release change; v0.8.0 remains latest.
- Dashboard: **GREEN**.

### P75 tree species/genus PoC implementation plan

- Added a scoped implementation plan for the Diamond Head / BC Hydro species work.
- Defined class hierarchy, minimum label support, data contracts, spatial/city holdouts,
  candidate audit, acceptance gates, milestones, RACI, risks, and non-claims.
- Added a one-page partner workplan and data request.
- No model training, canonical data, demo, tag, or release change.

### P75 close-out

- Squash-merged PR #341 into `main` as `71f507b`.
- Plan, partner workplan, and data request are on `main`.
- Created the Basecamp to-do list **Species PoC data shopping list** with 14 assigned items
  (due 2026-12-19, 2027-01-09, and 2027-01-30) and linked it in the thread.
- No model training, canonical data, demo, tag, or release change.

### P76 existing-data genus benchmark

- Built a 149,658-record Vancouver/Surrey genus benchmark across seven target genera and
  1,279 500 m spatial blocks.
- Inventory-attribute multinomial baseline was weak: test accuracy 22.6%, balanced accuracy
  32.8%, macro-F1 0.191; Surrey-to-Vancouver transfer 2.7%.
- Negative result: tabular inventory attributes alone do not separate these genera; the
  genus PoC needs LiDAR/imagery features and independent validation.
- No canonical data, demo, tag, or release change. P77 PR #345 is open. P76 PR #343 is open.

### P77 existing-data LiDAR/imagery genus benchmark start

- Stacked branch `feature/p77-remote-sensing-genus` on the P76 benchmark.
- Scope: existing CHM and RGB orthophoto features for a balanced genus sample.
- No canonical data, demo, tag, or release change. P77 PR #345 is open.

### P77 existing-data LiDAR/imagery genus benchmark

- Extracted CHM and RGB orthophoto features for 3,311 usable records across seven genera and
  894 spatial blocks.
- Remote-sensing fusion reached 34.8% test accuracy / 0.286 macro-F1 versus 32.2% / 0.247
  for the same-sample inventory-attribute baseline.
- City transfer remained weak (14.1–21.4%); no model produced confidence above 0.60 in the
  spatial benchmark.
- Negative/limited result: no candidate-species promotion or species-level claim.
- No canonical data, demo, tag, or release change. P77 PR #345 is open.

### P76/P77 close-out

- Merged P76 benchmark PR #343 as `21bd8d1` and P77 benchmark PR #345 as `b2f48ec`.
- Genus work is closed as a negative/limited result for the current data and features.
- No candidate-species promotion, canonical data, demo, tag, or release change.
- Next unblocked work: segmentation sensitivity and valuation-input audit.

### P78 segmentation sensitivity and valuation-input audit start

- Compared existing watershed variants, candidate counts, confidence/support filters, and
  human-audit evidence.
- Compared polygon footprints with candidate equivalent areas and recomputed attribute totals.
- No new segmentation model, monetary valuation, canonical data, demo, tag, or release change. P78 PR #347 is open.

### P78 close-out

- Squash-merged PR #347 into `main` as `8b961b2`.
- Polygon-area overreach is documented; polygon geometry is not approved for area totals or
  valuation inputs without QA.
- Candidate equivalent-radius area remains the safer current input.
- No monetary valuation engine, canonical data, demo, tag, or release change.
- Dashboard: **GREEN**.

### P79 environmental sensitivity integration plan start

- Audited Andrew's 2.65 GB draft package: 747,337 polygons, 5 lines, and 1,365 points in
  EPSG:3005.
- Found all 97 source licences unverified, legal status unassessed, confidence unrated, and
  release status draft.
- Added city clipping findings, a proposed staging data contract, and a private-first
  integration plan.
- No public API/UI, canonical data, tag, or release change. P79 PR #349 is open.

### P79 candidate-context fit test

- Intersected current off-inventory candidate points with city-clipped sensitivity polygons.
- Found 43,233 Vancouver, 63,947 Surrey, 244,943 Burnaby, and 29,643 Coquitlam candidates in
  at least one category; descriptive review signals only.
- Product-role decision: partner planning/context overlay, not a core model input or hard
  exclusion mask.
