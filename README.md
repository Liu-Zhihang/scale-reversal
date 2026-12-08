# scale-reversal

Computations for the manuscript *Rethinking uncertain geographic context and
scale in urban trajectory data through hybrid quantum range queries*. This
package does not reimplement the query engine. Window evaluation, access-route
accounting, pricing and repricing all call
[`qrq`](https://pypi.org/project/qrange/) (distributed on PyPI as `qrange==0.2.0`),
a general library for quantum range queries over spatiotemporal records. `qrq`
contains no study-specific code; everything particular to this study lives here.

## What is here

* The registered window grid: six widths, four durations, nine anchors and
  three time centres, and the adjacent-scale pairs built from it.
* Readers for the sealed evidence archive and checks that reproduce the
  published counts: 13,370 nonempty windows, 742 with `Q < C`, 17,592
  adjacent pairs, 1,060 forward and 11 reverse reversals.
* The 45-point price sweep and its reporting points.
* The amplitude-amplification sensitivity.
* The reconstruction-task comparison, its date-block bootstrap, out-of-sample
  leave-one-day-out (`Task`, `Ratio`, `CostQ`) window selection, declustered
  and Gaussian kernel estimators, and classical scalar baselines.
* Socio-technical observation-regime scaling and projected OpenStreetMap
  urban-morphology / `CostQ` spatial blind-spot coupling across 15 cities,
  126 spatial anchors and 1,902 task targets, alongside the spatial
  homogenisation control.
* Figure scripts that redraw the manuscript figures from the source tables
  (`figures/README.md`).

## Install

```bash
pip install qrange==0.2.0
pip install ".[test]"
```

Figure rendering needs the extra `figures` dependencies (`pip install ".[figures]"`).

## Reproduce the published numbers

Derived tables, per-tree cost ledgers and figure source tables are in
`evidence/`. Raw trajectory and monitoring records are not included.
With the archive root in `SR_EVIDENCE`:

```bash
SR_EVIDENCE=evidence python -m scale_reversal all --check
```

Exit status 0 means the cohort, the price sweep, the
amplitude-amplification sensitivity and the task comparison all match the
published numbers. `pytest` without `SR_EVIDENCE` runs the synthetic tests
and skips the sealed ones, whereas `pytest tests/test_urban_morphology_and_tasks.py`
verifies the extended selection, estimator, scalar-baseline and urban-morphology
tables. Details, artefact overrides and numerical notes are in
`docs/reproduction.md`; the public sources are listed in `docs/data_access.md`.

## Figures

The landing page keeps the four figures that carry the argument. Each one is
followed by what it shows. Geography, the price sweep, the resource boundary
and the supplementary checks (including Supplementary Figure S4 on observation
regimes, `CostQ` spatial blind spots and urban morphology) are explained in
[docs/figures.md](docs/figures.md), with the same previews. The scripts in
`figures/` redraw Figures 1–6 and Supplementary Figures S1–S4 from the source
and derived tables. Figure 7 is the evaluation checklist; its preview is the
black-and-white flowchart used in the manuscript.

### Figure 1. One space-time window, two decisions

The same window is both a priced query and the background of a held-out urban
estimate. Classical-led preparation resolves the matching records and then
prepares the output, at cost C. Quantum filtering, the hybrid quantum
algorithm evaluated here, prepares a frontier of M candidates and repeats
prepare-and-test about M/K times, at cost Q. Enlarging the window can reverse
which route is cheaper. The dashed arrow marks the risk of choosing a
background because it lowers access cost. The index, circuit and cost curves
are schematic. The Rome taxi layer is not redistributed with this repository.

![One space-time window, two decisions](docs/figures/figure1_framework.png)

### Figure 3. Enlarging the window can make quantum filtering the cheaper route

Under the main prices, enlarging one step turned quantum filtering from the
costlier route into the cheaper one in 1,060 of 17,592 adjacent-scale pairs,
across 11 of 13 cities. Warm bins in panel (b) are those forward reversals;
the dark points are the 11 crossings in the opposite direction. Paris and
Barcelona, the open circles in panel (d), have none. Overlapping windows are
not independent replications, and a lower quantum cost is not yet a claim
about the urban reading.

![Enlarging the window can make quantum filtering the cheaper route](docs/figures/figure3_reversal.png)

### Figure 4. Cheaper windows do not reconstruct urban readings better

Crossing into lower quantum cost did not improve held-out urban estimates.
Panels (a)–(b) show worsening shares and differences under 95% equal-source
date-block intervals; panels (c)–(d) compare out-of-sample leave-one-day-out
(`Task`, `Ratio`, `CostQ`) window selection against record-equal, micro-cell
declustered and Gaussian kernel estimators across all 13 task sources.

![Cheaper windows do not reconstruct urban readings better](docs/figures/figure4_tasks.png)

### Figure 7. Checklist for a quantum urban data-access claim

Nine questions run in four steps: fix the background by the task before any
cost is seen, compare routes that return the same output, test a grid of
prices and how often the query must be prepared again, and report every width,
duration and negative result. The checklist guides reporting. It is not a
procurement score and does not say that a service is ready.

![Checklist for a quantum urban data-access claim](docs/figures/figure7_checklist.png)

```bash
SR_FIGURE_DATA=evidence/figure_source SR_EVIDENCE=evidence python figures/make_all.py
```

See `figures/README.md` and [docs/figures.md](docs/figures.md). The Rome
trajectory layer of Figure 1 needs the taxi records from their provider and
is not redistributed.

## License

MIT, see `LICENSE`. Citation metadata is in `CITATION.cff`.

## Extended empirical evidence (`evidence/`)

In addition to the core cohort ledgers, sweep, AA and task comparison archives,
`evidence/` includes derived tables and verification receipts for:

* `cities_window_selection_20261204_v1`: Leave-one-day-out (`Task`, `Ratio`, `CostQ`) window-selection comparisons across all 91 registered task source-days (77 all-scale common-support folds, 81 pairwise-intersection folds, and true LODO reselection bounds).
* `cities_weighted_estimators_20261204_v1` & `cities_kernel_estimators_20261204_v1`: $250\text{ m}\times 250\text{ m}\times 900\text{ s}$ micro-cell declustering and nine-combination LODO Gaussian spatiotemporal kernel ($h^*$) evaluations across all 13 task sources (14,814 endpoints), including effective support $n_{\text{eff}}$ and added-record weight shares.
* `cities_classical_scalar_20261204_v1`: Classical scalar arithmetic-mean baselines (`C_SCALAR_DIRECT` and node-preaggregated `C_SCALAR_AGG`) across all three static trees and 14,814 task endpoints.
* `cities_statistical_sensitivity_20261204_v1` & `cities_urban_regimes_20261205_v1`: Equal-source bootstrap definitions, LODO/LOSO jackknifing, disjoint-endpoint subsets, 16-source observation-regime metadata, and intra-urban spatial-coverage attrition / core-vs.-sparse splits.
* `cities_urban_morphology_20261208_v1`: Cross-source socio-technical regime scaling correlations and 15-city projected OpenStreetMap street-network, intersection and functional-POI coupling across all 126 spatial anchors and all 1,902 task targets.
* `cities_spatial_homogenisation_20260915_v1`: Separate one-day-per-source spatial-homogenisation ($A\to B$) summary tables.
