#!/usr/bin/env python3
"""Supplementary Figure S4: observation volume, CostQ blind spots and urban morphology.

Uses the shared paths and style helpers (SR_EVIDENCE, SR_FIGURE_DATA, SR_FIGURE_OUT).
"""
from __future__ import annotations

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.transforms import ScaledTranslation
import numpy as np
import pandas as pd

import style as S

FLEET_SET = {"tdrive", "jinan", "dublin", "porto", "rio", "sf_cabspotting", "rome_taxi"}
SHORT_LBL = {
    "tdrive": "Beijing T-Drive",
    "geolife": "GeoLife",
    "jinan": "Jinan",
    "dublin": "Dublin",
    "porto": "Porto",
    "montreal": "Montréal",
    "barcelona": "Barcelona",
    "rio": "Rio",
    "stellenbosch": "Stellenbosch",
    "nyc_mat": "NYC (MAT)",
    "paris_mat": "Paris (MAT)",
    "sf_cabspotting": "San Francisco",
    "rome_taxi": "Rome",
    "brighton_shl": "Brighton",
}

TASK_LBL = {
    "jinan_monitoring": "Jinan (mon.)",
    "speed_jinan": "Jinan (speed)",
    "speed_tdrive": "Beijing T-Drive",
    "speed_montreal": "Montréal",
    "speed_stellenbosch": "Stellenbosch",
    "speed_rio": "Rio de Janeiro",
    "speed_sf_cabspotting": "San Francisco",
    "speed_rome_taxi": "Rome",
    "dublin_monitoring": "Dublin (mon.)",
    "monitoring_zurich": "Zurich (mon.)",
    "speed_barcelona": "Barcelona",
    "speed_brighton_shl": "Brighton (SHL)",
}


def panel_letter(ax, letter, dx_pt=-14, dy_pt=6):
    offset = ScaledTranslation(dx_pt / 72.0, dy_pt / 72.0, ax.figure.dpi_scale_trans)
    ax.text(
        0.0, 1.0, f"({letter})",
        transform=ax.transAxes + offset,
        ha="left", va="bottom",
        fontsize=10.0, fontweight="bold", color=S.INK,
    )


def main():
    S.apply()
    morph_dir = S.EVIDENCE / "cities_urban_morphology_20261208_v1" / "tables"
    stats_dir = S.EVIDENCE / "cities_statistical_sensitivity_20261204_v1" / "tables"

    meta = pd.read_csv(stats_dir / "observation_regimes_metadata.csv")
    meta = meta[meta["cohort_membership"] == "access_and_task"].set_index("source_id")
    f2 = pd.read_csv(S.SOURCE / "figure2_sources.csv").set_index("source_id")
    corrs = pd.read_csv(morph_dir / "regime_reversal_correlations.csv")
    blind = pd.read_csv(morph_dir / "target_costq_osm_blindspots.csv")
    coup = pd.read_csv(morph_dir / "target_ratio_morphology_coupling.csv").set_index("source_id")

    fig = plt.figure(figsize=(S.FULL_WIDTH_MM * S.MM, 80.0 * S.MM))
    gs = fig.add_gridspec(1, 3, left=0.065, right=0.985, top=0.835, bottom=0.145, wspace=0.33,
                          width_ratios=[1.05, 1.0, 1.0])
    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])
    ax_c = fig.add_subplot(gs[0, 2])

    # ---- Panel (a): Observation volume vs forward-reversal share (%) ----
    xs_f, ys_f, xs_n, ys_n = [], [], [], []
    pts_all = []
    for sid, row in meta.iterrows():
        pts = float(row["registered_points_m1"])
        lx = np.log10(pts)
        sh = 100.0 * float(f2.loc[sid, "forward"]) / float(f2.loc[sid, "n"])
        pts_all.append((sid, lx, sh))
        if sid in FLEET_SET:
            xs_f.append(lx)
            ys_f.append(sh)
        else:
            xs_n.append(lx)
            ys_n.append(sh)

    ax_a.scatter(xs_f, ys_f, s=22, marker="o", color=S.QUANTUM, edgecolors="white", linewidths=0.4, zorder=3)
    ax_a.scatter(xs_n, ys_n, s=20, marker="s", color=S.CLASSICAL_MID, edgecolors="white", linewidths=0.4, zorder=3)

    label_offsets = {
        "jinan": (-0.10, 0.55, "right"),
        "tdrive": (-0.11, -0.70, "right"),
        "dublin": (0.10, 0.25, "left"),
        "nyc_mat": (0.10, -0.20, "left"),
        "sf_cabspotting": (-0.11, 0.45, "right"),
        "rome_taxi": (0.10, -0.65, "left"),
        "rio": (-0.10, -0.80, "right"),
        "stellenbosch": (0.11, 0.10, "left"),
        "barcelona": (-0.02, 0.85, "left"),
        "paris_mat": (0.11, -0.40, "left"),
    }
    for sid, lx, sh in pts_all:
        if sid in label_offsets:
            dx, dy, ha = label_offsets[sid]
            ax_a.text(lx + dx, sh + dy, SHORT_LBL[sid], fontsize=5.7, color=S.INK, ha=ha, va="center")

    sub_cnt = corrs[(corrs["predictor"] == "log10_points") & (corrs["outcome"] == "forward_pairs")].iloc[0]
    sub_shr = corrs[(corrs["predictor"] == "log10_points") & (corrs["outcome"] == "forward_pair_share")].iloc[0]
    rho_cnt = float(sub_cnt["spearman_rho"])
    rho_shr = float(sub_shr["spearman_rho"])
    p_shr = float(sub_shr["p_value_two_sided"])
    ax_a.text(
        0.04, 0.96,
        f"Count: ρ = {rho_cnt:.2f} (p < 0.001)\nShare: ρ = {rho_shr:.2f} (p = {p_shr:.2f})",
        transform=ax_a.transAxes, fontsize=5.7, color=S.GREY, va="top", ha="left", linespacing=1.25,
    )

    ax_a.set_xlim(4.1, 8.1)
    ax_a.set_ylim(-1.3, 17.2)
    ax_a.set_xticks([4.5, 5.5, 6.5, 7.5], ["$10^{4.5}$", "$10^{5.5}$", "$10^{6.5}$", "$10^{7.5}$"])
    ax_a.set_xlabel("Registered trajectory records")
    ax_a.set_ylabel("Forward reversals (% of pairs)")
    ax_a.legend(
        handles=[
            Line2D([], [], marker="o", ms=3.7, ls="none", color=S.QUANTUM, label="Vehicle fleet"),
            Line2D([], [], marker="s", ms=3.5, ls="none", color=S.CLASSICAL_MID, label="App / personal"),
        ],
        loc="lower right", bbox_to_anchor=(1.0, 1.02), ncol=2, fontsize=5.8, columnspacing=0.7, handletextpad=0.25,
    )

    # ---- Panel (b): Built-environment blind spots under CostQ ----
    b_sub = blind[blind["source_id"] != "STRATIFIED_ALL_ATTRITION_SOURCES"].copy()
    b_sub = b_sub.sort_values("dropped_estimable_n", ascending=False)
    yb = np.arange(len(b_sub))
    ax_b.axvline(1.0, color=S.MID_GREY, lw=0.6, ls="--", zorder=1)
    cap_x = 3.15

    for yi, (_, r) in zip(yb, b_sub.iterrows()):
        r_int = r.get("intersection_density_km2_1000m_dropped_to_retained_ratio")
        r_poi = r.get("poi_density_km2_1000m_dropped_to_retained_ratio")
        r_art = r.get("dist_arterial_m_dropped_to_retained_ratio")
        c_int = min(float(r_int), cap_x) if pd.notna(r_int) else None
        c_poi = min(float(r_poi), cap_x) if pd.notna(r_poi) else None
        c_art = min(float(r_art), cap_x) if pd.notna(r_art) else None
        vals = [v for v in (c_int, c_poi, c_art) if v is not None]
        if vals:
            ax_b.plot([min(vals + [1.0]), max(vals + [1.0])], [yi, yi], color=S.LIGHT_GREY, lw=1.0, zorder=1)
        if c_int is not None:
            ax_b.plot(c_int, yi - 0.16, marker="o", ms=3.4, color=S.CLASSICAL_MID, ls="none", zorder=3)
        if c_poi is not None:
            ax_b.plot(c_poi, yi, marker="s", ms=3.2, color=S.INK, ls="none", zorder=3)
        if c_art is not None:
            ax_b.plot(c_art, yi + 0.16, marker="^", ms=3.5, color=S.QUANTUM, ls="none", zorder=3)

    ax_b.set_yticks(yb, [TASK_LBL.get(s, s) for s in b_sub["source_id"]])
    ax_b.set_ylim(len(b_sub) - 0.4, -0.6)
    ax_b.tick_params(axis="y", length=0)
    ax_b.spines["left"].set_visible(False)
    ax_b.set_xlim(0.0, 3.35)
    ax_b.set_xticks([0.0, 1.0, 2.0, cap_x], ["0×", "1×", "2×", "≥3×"])
    ax_b.set_xlabel("Dropped / retained target median")
    ax_b.legend(
        handles=[
            Line2D([], [], marker="o", ms=3.3, ls="none", color=S.CLASSICAL_MID, label="Intersections"),
            Line2D([], [], marker="s", ms=3.1, ls="none", color=S.INK, label="POIs"),
            Line2D([], [], marker="^", ms=3.4, ls="none", color=S.QUANTUM, label="Arterial dist."),
        ],
        loc="lower right", bbox_to_anchor=(1.02, 1.02), ncol=3, fontsize=5.6, columnspacing=0.5, handletextpad=0.2,
    )

    # ---- Panel (c): High vs low OSM urban centrality -> Ratio - Task MAE shift ----
    c_order = [
        "jinan_monitoring",
        "speed_jinan",
        "speed_rio",
        "speed_sf_cabspotting",
        "speed_montreal",
        "speed_rome_taxi",
        "speed_tdrive",
        "speed_stellenbosch",
    ]
    c_order = [s for s in c_order if s in coup.index]
    yc = np.arange(len(c_order))
    ax_c.axvline(0.0, color=S.MID_GREY, lw=0.6, ls="--", zorder=1)
    for yi, sid in zip(yc, c_order):
        r = coup.loc[sid]
        vh = float(r["high_urban_intensity_dmae_record"])
        vl = float(r["low_urban_intensity_dmae_record"])
        ax_c.plot([min(0.0, vh, vl), max(0.0, vh, vl)], [yi, yi], color=S.LIGHT_GREY, lw=1.0, zorder=1)
        ax_c.plot(vh, yi - 0.13, marker="o", ms=3.4, color=S.QUANTUM, ls="none", zorder=3)
        ax_c.plot(
            vl, yi + 0.13, marker="o", ms=3.4, markerfacecolor="white",
            markeredgecolor=S.CLASSICAL_DEEP, markeredgewidth=0.85, ls="none", zorder=4,
        )

    ax_c.set_yticks(yc, [TASK_LBL.get(s, s) for s in c_order])
    ax_c.set_ylim(len(c_order) - 0.4, -0.6)
    ax_c.tick_params(axis="y", length=0)
    ax_c.spines["left"].set_visible(False)
    ax_c.set_xlabel("Ratio − Task MAE (native units)")
    ax_c.legend(
        handles=[
            Line2D([], [], marker="o", ms=3.3, ls="none", color=S.QUANTUM, label="Dense core"),
            Line2D([], [], marker="o", ms=3.3, ls="none", markerfacecolor="white",
                   markeredgecolor=S.CLASSICAL_DEEP, markeredgewidth=0.85, label="Sparser streets"),
        ],
        loc="lower right", bbox_to_anchor=(1.01, 1.02), ncol=2, fontsize=5.7, columnspacing=0.6, handletextpad=0.22,
    )

    panel_letter(ax_a, "a", dx_pt=-18, dy_pt=11)
    panel_letter(ax_b, "b", dx_pt=-22, dy_pt=11)
    panel_letter(ax_c, "c", dx_pt=-22, dy_pt=11)

    return S.save(fig, "figureS4_urban_morphology", exclude_axes=())


if __name__ == "__main__":
    main()
