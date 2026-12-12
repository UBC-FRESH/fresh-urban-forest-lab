# Species PoC data request

## Priority

1. Conifer/deciduous baseline refresh.
2. Selected genus: *Fraxinus*, *Acer*, *Prunus*, *Quercus*, *Thuja*, *Pseudotsuga*, *Alnus*.
3. Bigleaf maple (*Acer macrophyllum*) and red alder (*Alnus rubra*) as targeted species.

## Inventory labels

For each city, provide if available:

- stable tree ID; coordinates; city; inventory date;
- genus, species, common name;
- height, DBH, crown width and measured/imputed flags;
- public/private/land-context flag if already public;
- licence and attribution.

Do not send owner names, addresses, or private parcel-level records.

## Imagery and LiDAR

- orthophoto acquisition date, resolution, bands (RGB or 4-band/NIR), licence;
- LiDAR/CHM acquisition date, resolution, CRS, and point-cloud/CHM availability;
- any existing canopy/crown polygons and segmentation method.

## Candidate audit

- independent reviewer(s) for a stratified 500-candidate sample;
- 10% double-labelled and adjudicated;
- high-resolution imagery access and a defined sample frame;
- no training on the audit labels in the first model.

## Protected/ESA layer

Owned by Andrew. Required fields: layer name, authority, date, geometry, licence, and
whether it is a prohibition or a planning constraint. Keep separate from ownership.

## Decisions required before modelling

- final class hierarchy and priority taxa;
- city holdout(s) and data-sharing/licence terms;
- whether the target is inventory validation, candidate screening, or both;
- acceptance threshold for any UI promotion.
