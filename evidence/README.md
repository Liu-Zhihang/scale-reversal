# Derived evidence

This directory holds the derived tables, per-tree cost ledgers and figure
source tables for the manuscript. Raw trajectory and monitoring records are
not included. The Rome taxi traces used for one layer of Figure 1 are not
included either.

Set `SR_EVIDENCE` to this directory and `SR_FIGURE_DATA` to
`figure_source`. See `docs/reproduction.md`.

Machine logs and run-launch records were left out because they name local
paths. Ledger lines contain window identifiers, sizes and costs, not record
coordinates. Registered window bounds in `inputs/queries` are in a projected
metre CRS.

Extended tables covering leave-one-day-out window selection
(`cities_window_selection_20261204_v1`), declustered and kernel estimators
(`cities_weighted_estimators_20261204_v1`,
`cities_kernel_estimators_20261204_v1`), classical scalar baselines
(`cities_classical_scalar_20261204_v1`), statistical sensitivity and regime
metadata (`cities_statistical_sensitivity_20261204_v1`,
`cities_urban_regimes_20261205_v1`), 15-city OpenStreetMap urban-morphology
coupling (`cities_urban_morphology_20261208_v1`) and spatial homogenisation
(`cities_spatial_homogenisation_20260915_v1`) are documented in the top-level
`README.md`.
