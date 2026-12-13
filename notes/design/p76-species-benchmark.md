# P76 existing-data species foundation and genus benchmark

Parent issue: #342
Branch: `feature/p76-species-benchmark`
Status: complete

## Goal

Start the unblocked part of the species/genus implementation using only the existing
Vancouver and Surrey processed inventories.

## Scope

- Normalize selected genus labels.
- Establish class support by city and 500 m spatial block.
- Fit a transparent inventory-attribute multinomial baseline.
- Report spatial holdout and city-transfer metrics.
- Use the result to decide what additional LiDAR/imagery signal is actually needed.

This is an inventory-attribute separability benchmark. It is **not** an off-inventory
candidate model, species claim, or field validation.

## Method

- Inputs: `map_trees.json.gz` from Vancouver and Surrey.
- Target genera: Acer, Fraxinus, Prunus, Quercus, Thuja, Pseudotsuga, Alnus.
- Features: inventory height, log height, crown width, DBH, crown ratio.
- Split: 70/15/15 by 500 m spatial blocks.
- Model: standardized class-weighted multinomial logistic regression with L2.
- Metrics: accuracy, balanced accuracy, macro-F1, per-class precision/recall/F1, support,
  confusion matrix.
- City transfer: train Surrey, test Vancouver.

## Result

Negative for inventory attributes alone:

- 149,658 complete records; 1,279 blocks.
- Test accuracy **22.6%**, balanced accuracy **32.8%**, macro-F1 **0.19**.
- Only Acer/Punus/Fraxinus/Thuja/Alnus got nonzero predictions; Quercus and Pseudotsuga
  collapsed to zero.
- Surrey -> Vancouver transfer accuracy **2.7%**.

Conclusion: height/crown/DBH inventory attributes alone do not separate these genera. The
genus PoC needs image/LiDAR-derived features and independent validation; label records alone
are not a model.

## Limits

- Inventory attributes are not independent of species labels.
- No LiDAR or orthophoto features in this benchmark.
- City transfer is a stress test, not a production claim.
- No canonical/demo/tag/release change.
