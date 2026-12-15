# Notes

Notes are the persistent, agent-friendly context for this project. They hold what a future reader, human or agent, needs and cannot get from the code, the issues, or the changelog alone.

- `notes/adr/NNNN-slug.md`: decisions. One decision per file. Never rewrite an accepted ADR; supersede it with a new one. Start from `adr/0000-template.md`.
- `notes/reference/`: facts with provenance. Record where each fact came from, how it was read, and what is uncertain.
- `notes/`: focused plans that are too long for `ROADMAP.md`. Link each one from its roadmap task, and keep it current while the task is active.
- `notes/reports/`: the close-out report for each phase. Start from `reports/phase-closeout-template.md`. The report is the evidence for the maintainer's approval.

Keep private material out of this directory.

## Current notes

- `design/architecture.md`: the layer diagram, contracts, and deliberate simplifications.
- `design/change-uncertainty-plan.md`: observed change, completeness, validation, and calibration plan.
- `design/urban-canopy-program-plan.md`: the completed P7-P11 programme for shade, species fit, optimization, off-inventory canopy, and birds.
- `design/vancouver-city-pilot.md`: P30 full-city Vancouver data lock, storage budget, processing design, metrics, and acceptance criteria.
- `design/als-offinventory-inventory.md`: P32 planned ALS off-inventory/private-canopy inventory, validation, privacy, and app plan.
- `reference/literature-review-shade-optimization-biodiversity.md`: rapid peer-reviewed and grey-literature review, novelty assessment, and citations.
- `reference/irss-silva21-method-provenance.md`: what the urban LiDAR canopy methods owe to IRSS/Silva21 (currently no direct integration), the implemented/derived distinction, and a candidate map for future work.
- `reference/shade-review-protocol.md`: P7.1 search protocol, screening log, capability comparison, and frozen claim.
- `reports/detection-and-allometry-2021.md`: first detection validation and local allometry results.
- `reports/field-validation-packet.md`: Main Mall field packet and verification/analysis protocol.
- `reports/observed-change-ubc.md`: same-mask 2015↔2016, 2015↔2021, and 2016↔2021 observed-change products.
- `reports/observed-change-vancouver.md`: City 2018↔2022 product and browser-assisted tile retrieval.
- `reports/p8-optimization-pareto.md`: Fresh Solutions scalarisation benchmark, surrogate error, archive, and Pareto explorer.
- `reports/p8-benchmark-evidence.json`: machine-readable whole-campus and convergence evidence.
- `reports/p9-off-inventory.md`: Main Mall off-inventory pilot, privacy, and value-of-information results.
- `reference/off-inventory-terminology.md`: terminology, land-class proxy, privacy, and refresh workflow.
- `reference/bird-habitat-methods.md`: guild scope, structural metrics, demographic priors, and evidence tiers.
- `reports/p10-birds.md`: bird habitat, guild relative abundance, prior lambda, and limits.
- `reports/p11-integration.md`: unified report, integration limits, and v0.3.0 release.
- `releases/v0.3.0.md`, `releases/v0.4.0.md`, `releases/v0.4.1.md`,
  `releases/v0.5.0.md`, `releases/v0.6.0.md`, `releases/v0.7.0.md`, and
  `releases/v0.8.0.md`: tagged release
  notes.
- `reports/growth-calibration-readiness.md`: why the current inventory cannot support growth calibration.
- `reports/p12-arbor-method-mining.md`: P12 close-out, licence evidence, gate results, and the P13 recommendation.
- `reports/p13-als-ground-validation.md` and `.json`: P13.2 real LidarBC tile validation, class-2 recall, HAG, and noise caveats.
- `reports/p13-als-ground-sor.json`: P13.3 SOR before/after metrics and low-point policy evidence.
- `reports/p13-closeout.md`: P13 close-out, acceptance evidence, CI, and the P14 recommendation.
- `reports/p14-ground-reference.md` and `.json`: P14 class-2 reference, steep-tile validation, and the optional FEMIC decision.
- `reports/p14-closeout.md`: P14 close-out, acceptance evidence, and the P15 recommendation.
- `reports/p15-ground-reference.md` and `.json`: P15 manual 20 m patch check and the optional-adapter decision.
- `design/femic-ground-adapter.md`: optional sidecar adapter contract, bundle schema, failure modes, and test strategy.
- `adr/0007-optional-femic-ground-adapter.md`: accept the sidecar contract; no default FEMIC change.
- `reports/p15-closeout.md`: P15 close-out, acceptance evidence, and the P16 recommendation.
- `reports/p16-ground-adapter.md`: P16 implementation, contract tests, and the real-tile smoke result.
- `reports/p16-closeout.md`: P16 close-out and the P17 recommendation.
- `reports/p17-closeout.md`: P17 close-out and the P18 recommendation.
- `reports/p18-itd-postprocess-smoke.md`: P18 demo smoke counts and CLI export details.
- `reports/p18-closeout.md`: P18 close-out and the P19 recommendation.
- `reports/p19-merge-audit.md`: P19 chain-collapse audit, guard evidence, and new demo counts.
- `reports/p19-closeout.md`: P19 close-out and the P20 recommendation.
- `reports/p20-anchor-merge.md`: P20 anchor rule, synthetic audit patch, and demo comparison.
- `reports/p20-closeout.md`: P20 close-out and the P21 recommendation.
- `reports/p21-ground-smoke.md`: P21 coastal-tile bundle smoke and Golden comparison.
- `reports/p21-closeout.md`: P21 close-out and the P22 recommendation.
- `reports/p30-vancouver-city.md`: full Vancouver city pilot close-out, metrics, validation, performance, storage, and limits.
- `reports/p38-shade-equity.md` through `reports/p59-release.md`: P38–P59 phase
  reports covering shade, gaps, heat, observed change, action/turnover, vertical control,
  optimization, site scenarios, release verification, Walk mode, and v0.5.0.
- `reports/post-v0.5.0-housekeeping.md`: issue closure, current-status docs, and merged
  branch cleanup.
- `reports/p60-independent-control.md` and `.json`: ICESat-2/GEDI coverage screen for the
  four western vertical-control tiles and the inconclusive decision.
- `reports/p61-walk-v2.md`: building collision, street spawn, step handling, compass, and
  local minimap for Walk mode.
- `reports/p62-release.md`: v0.6.0 Walk v2 release verification.
- `reports/p63-vancouver-pilot.md` and `reports/p63-pilot-summary.json`: street-level tree
  candidate pilot, method, licences, and caveats.
- `reports/p64-street-tree-layer.md`: canonical map layer, API, toggle, and browser smoke.
- `reports/p65-release.md`: v0.7.0 street-tree-layer release verification.
- `reports/p66-citywide-street-trees.md`, `reports/p66-citywide-summary.json`, and
  `reports/p66-coverage-summary.json`: citywide KartaView coverage and street-tree sample.
- `reports/p67-full-kartaview.md`, `reports/p67-citywide-summary.json`, and
  `reports/p67-coverage-summary.json`: full live-host KartaView pass, bounded fusion,
  canonical layer, and coverage.
- `reports/p68-street-audit.md`, `reports/p68-fov-sensitivity.json`,
  `reports/p68-inventory-sensitivity.json`, and `reports/p68-detector-sample.json`:
  street-layer UI count/caveat, FOV/heading audit, detector sample, and inventory-tolerance
  sensitivity.
- `reports/p69-trunk-audit.md`, `reports/p69-mask-audit.json`,
  `reports/p69-trunk-trial.json`, and `reports/p69-confidence-sample.json`: 200-candidate
  mask audit, trunk-detection trial, and multi-view screening subset.
- `reports/p70-release.md`: v0.8.0 release verification.
- `reports/p71-ground-gate.md`, `reports/p71-ground-gate.json`, and
  `reports/p71-ground-gate-tight.json`: negative ground-plane gate audit.
- `reports/p72-pose-audit.md`, `reports/p72-pose-metadata.json`, and
  `reports/p72-sequence-fov.json`: KartaView camera-pose metadata feasibility audit.
- `reports/p73-label-packet.md`, `reports/p73-label-packet.json`, and
  `reports/p73-label-manifest.json`: 400-candidate detector labeling packet.
- `reports/p74-labeler.md` and `reports/p74-benchmark-split.json`: local labeling UI and
  image-grouped benchmark split.
- `reports/p75-workplan.md`: partner-facing species/genus PoC workplan.
- `reference/species-poc-data-request.md`: inventory, imagery, LiDAR, and candidate-audit
  data request.
- `reports/p76-species-benchmark.md` and `reports/p76-genus-benchmark.json`: existing-data
  genus support and inventory-attribute benchmark.
- `reports/p77-remote-sensing-genus.md` and
  `reports/p77-remote-sensing-genus-benchmark.json`: LiDAR/CHM + RGB genus benchmark.
- `reports/p78-segmentation-sensitivity.md` and
  `reports/p78-segmentation-sensitivity.json`: segmentation variants, polygon-area QA, and
  valuation-input sensitivity.
- `reports/p79-environmental-sensitivity-audit.md` and
  `reports/p79-environmental-sensitivity-audit.json`: Andrew's draft package audit and city
  clipping findings.
- `reports/p79-candidate-context-audit.json`: descriptive candidate/context fit test.
- `reference/environmental-sensitivity-data-contract.md`: proposed staging contract.
- `releases/v0.2.0.md`: superseded draft; never tagged.
- `reference/data-sources.md`: public UBC, Vancouver, and Metro Vancouver sources, with
  coverage, licences, and traps.
- `reference/software-landscape.md`: comparable inventory, LiDAR, growth, and DSS systems;
  what we borrowed, what we refused to copy, and why.
- `reference/arbor-method-mining.md`: Arbor 1.1.5 source snapshot, clean-room policy,
  candidate matrix, attribution templates, and the first four implemented primitives.
- `adr/0001-seed-and-workflow.md`: use the UBC-FRESH seed.
- `adr/0002-standalone-core.md`: keep the core independent of other lab systems.
- `adr/0003-lidar-and-change-methods.md`: CHM detection and repeat-measures change.
- `adr/0004-scenario-model.md`: immutable dataset plus append-only scenario edits.
- `adr/0005-marginal-shade-and-evidence-tiers.md`: proposed decision to model marginal shade and label every output with an evidence tier.
- `adr/0006-clean-room-method-reuse.md`: reimplement copyleft methods and cite them; never copy copyleft code.
