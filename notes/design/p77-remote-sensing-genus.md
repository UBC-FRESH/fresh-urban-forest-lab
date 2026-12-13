# P77 existing-data LiDAR/imagery genus benchmark

Parent issue: #344
Branch: `feature/p77-remote-sensing-genus`
Status: complete

## Goal

Test whether existing Vancouver/Surrey CHM and orthophoto features distinguish the selected
genera better than the P76 inventory-attribute baseline.

## Method

- Use existing processed public inventories as labels.
- Sample 250 records per genus per city.
- Extract 30 m CHM windows, resampled to a common 15×15 grid, with height, canopy-fraction,
  and inner/outer crown features.
- Extract 96×96 RGB orthophoto chips and simple spectral/texture features.
- Compare LiDAR-only, image-only, and fusion multinomial models with 500 m spatial blocks.
- Report validation/test metrics, per-class support, and city-transfer behavior where available.

## Boundaries

This is an inventory-label proof of concept, not candidate validation, species promotion, or
a field claim. It uses RGB imagery because 4-band/NIR availability is not yet confirmed.
