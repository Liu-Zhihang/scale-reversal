import csv
import os
from pathlib import Path

import pytest


def _evidence_root() -> Path:
    root = Path(os.environ.get("SR_EVIDENCE") or (Path(__file__).resolve().parents[1] / "evidence"))
    if not (root / "cities_window_selection_20261204_v1").exists():
        pytest.skip("Derived evidence tables not available at SR_EVIDENCE")
    return root


def _read_csv(rel: str) -> list[dict]:
    with (_evidence_root() / rel).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_lodo_selection_counts():
    folds = _read_csv("cities_window_selection_20261204_v1/tables/folds.csv")
    assert len(folds) == 91
    pass_folds = [r for r in folds if r["status"] == "PASS"]
    assert len(pass_folds) == 77
    diff_rq = [r for r in pass_folds if r["ratio_scale"] != r["costq_scale"]]
    assert len(diff_rq) == 41


def test_kernel_and_microcell_jinan_flip():
    b02 = _read_csv("cities_kernel_estimators_20261204_v1/tables/b1_b02_contrasts.csv")
    sub = {
        r["estimator"]: float(r["delta_mae"])
        for r in b02
        if r["source_id"] == "jinan_monitoring" and r["fixed_extent"] == "2000" and r["small_extent"] == "3600"
    }
    assert round(sub["record_equal"], 3) == 0.713
    assert round(sub["cell_declustered_b0"], 3) == -0.174
    assert round(sub["kernel_lodo_hstar"], 3) == 0.008


def test_classical_scalar_contracts():
    c1 = _read_csv("cities_classical_scalar_20261204_v1/tables/c1_scalar_summary_by_source.csv")
    all_row = next(r for r in c1 if r["source_id"] == "ALL_13_SOURCES")
    assert int(float(all_row["supported_endpoints"])) == 12526
    assert round(float(all_row["median_C_direct_over_C_s1"]), 3) == 0.464
    assert round(float(all_row["median_C_agg_over_Q_s1"]), 4) == 0.0115
    assert int(float(all_row["c_agg_lt_q_s1_on_s1_wins"])) == 862


def test_urban_morphology_and_regime_scaling():
    corrs = _read_csv("cities_urban_morphology_20261208_v1/tables/regime_reversal_correlations.csv")
    daily_fwd = next(r for r in corrs if r["predictor"] == "log10_points_per_day" and r["outcome"] == "forward_pairs")
    assert round(float(daily_fwd["spearman_rho"]), 3) == 0.875
    grps = _read_csv("cities_urban_morphology_20261208_v1/tables/regime_group_comparison.csv")
    fwd_grp = next(r for r in grps if r["metric"] == "forward_pairs")
    assert int(float(fwd_grp["fleet_sum"])) == 972 and int(float(fwd_grp["nonfleet_sum"])) == 88

    anc = _read_csv("cities_urban_morphology_20261208_v1/tables/anchor_morphology_summary.csv")
    expected_metrics = {
        "road_km_km2_2000m",
        "arterial_km_km2_2000m",
        "arterial_share_2000m",
        "intersections_km2_2000m",
        "poi_km2_2000m",
        "transit_km2_2000m",
    }
    assert {r["morphology_metric"] for r in anc} == expected_metrics
    tr_row = next(r for r in anc if r["morphology_metric"] == "transit_km2_2000m")
    poi_row = next(r for r in anc if r["morphology_metric"] == "poi_km2_2000m")
    assert int(tr_row["nonempty_anchors_n"]) == 101
    assert float(tr_row["within_source_spearman_fav_share"]) == 0.4365
    assert float(poi_row["within_source_spearman_fav_share"]) == 0.3957

    blind = _read_csv("cities_urban_morphology_20261208_v1/tables/target_costq_osm_blindspots.csv")
    strat = next(r for r in blind if r["source_id"] == "STRATIFIED_ALL_ATTRITION_SOURCES")
    assert int(strat["retained_n"]) == 627 and int(strat["dropped_estimable_n"]) == 210
    assert float(strat["dist_arterial_m_mw_p"]) == 0.0004
    assert float(strat["poi_density_km2_1000m_mw_p"]) == 0.0001
