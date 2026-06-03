"""
Fig5_v2_script.py
=================

修复版 Figure 5: 使用 dominant counting + per-fold scaler 的真实数据.

输出:
  fig5_v2_tm_subspace_reversal.pdf
  fig5_v2_tm_subspace_reversal.png
"""

import warnings
warnings.filterwarnings("ignore")

import json
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl


# ============================================================
# 固定项目路径
# ============================================================
PROJECT_ROOT = Path(r"E:\PyCharm\Py_Projects\na_paper_patch_x")
PATCH_DIR = PROJECT_ROOT / "paches"
OUTPUT_DIR = PROJECT_ROOT / "mp_baseline"

if not PROJECT_ROOT.exists():
    raise FileNotFoundError(f"PROJECT_ROOT does not exist: {PROJECT_ROOT}")

if not OUTPUT_DIR.exists():
    raise FileNotFoundError(f"mp_baseline folder not found: {OUTPUT_DIR}")

if str(PATCH_DIR) not in sys.path:
    sys.path.insert(0, str(PATCH_DIR))


# ============================================================
# 字体与配色
# ============================================================
mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 9,
    "axes.labelsize": 9,
    "axes.titlesize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "axes.linewidth": 0.8,
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "xtick.major.size": 3,
    "ytick.major.size": 3,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

COLOR_VOLTAGE = "#2C5282"
COLOR_DVOL = "#9B2C2C"
COLOR_FE = "#D85A30"
COLOR_NEUTRAL = "#9CA59C"
COLOR_GUIDE = "#5F5E5A"

TM_LIST = ["Mn", "V", "Fe", "Ni", "Cr", "Cu", "Co", "Ti"]


# ============================================================
# 加载数据
# ============================================================
def load_subset_data_v2():
    fp = OUTPUT_DIR / "subset_metrics_v2.json"

    if not fp.exists():
        raise FileNotFoundError(
            f"{fp} not found. Please run subset_analysis_v2.py first."
        )

    with open(fp, encoding="utf-8") as f:
        return json.load(f)


def extract(data):
    v_r2 = np.array([data[tm]["average_voltage"]["R2"] for tm in TM_LIST])
    d_r2 = np.array([data[tm]["max_delta_volume"]["R2"] for tm in TM_LIST])
    n_samples = np.array([
        data[tm]["average_voltage"]["n_samples"] for tm in TM_LIST
    ])
    return v_r2, d_r2, n_samples


# ============================================================
# 主绘图
# ============================================================
def make_figure():
    data = load_subset_data_v2()
    v_r2, d_r2, n_samples = extract(data)

    full_v = data["All"]["average_voltage"]["R2"]
    full_d = data["All"]["max_delta_volume"]["R2"]
    n_all = data["All"]["average_voltage"]["n_samples"]

    order = np.argsort(-v_r2)
    tm_sorted = [TM_LIST[i] for i in order]
    v_sorted = v_r2[order]
    d_sorted = d_r2[order]

    colors_v = [COLOR_FE if t == "Fe" else COLOR_NEUTRAL for t in tm_sorted]
    colors_d = [COLOR_FE if t == "Fe" else COLOR_NEUTRAL for t in tm_sorted]

    fig = plt.figure(figsize=(7.2, 5.6))
    gs = fig.add_gridspec(
        2, 3,
        height_ratios=[1.0, 1.0],
        width_ratios=[1.0, 1.0, 1.1],
        hspace=0.55,
        wspace=0.55,
        left=0.10,
        right=0.96,
        top=0.95,
        bottom=0.10,
    )

    # ============================================================
    # Panel a
    # ============================================================
    ax_a = fig.add_subplot(gs[0, 0])
    x = np.arange(len(tm_sorted))

    ax_a.bar(
        x,
        v_sorted,
        color=colors_v,
        edgecolor="white",
        linewidth=0.5,
        width=0.72,
    )

    ax_a.axhline(0, color=COLOR_GUIDE, linewidth=0.7, zorder=0)
    ax_a.axhline(
        full_v,
        ls="--",
        color=COLOR_VOLTAGE,
        linewidth=0.8,
        zorder=0,
        alpha=0.7,
    )

    ax_a.text(
        0.45,
        full_v + 0.02,
        f"all data ({full_v:.2f})",
        transform=ax_a.get_yaxis_transform(),
        ha="center",
        va="bottom",
        fontsize=7,
        color=COLOR_VOLTAGE,
        style="italic",
    )

    for i, v in enumerate(v_sorted):
        if v >= 0:
            ax_a.text(i, v + 0.02, f"{v:.2f}",
                      ha="center", va="bottom", fontsize=7, color="#333")
        else:
            ax_a.text(i, v - 0.04, f"{v:.2f}",
                      ha="center", va="top", fontsize=7, color="#333")

    ax_a.set_xticks(x)
    ax_a.set_xticklabels(tm_sorted, fontsize=8)
    ax_a.set_ylabel(r"Voltage $R^2$")

    y_min = min(0, v_sorted.min() - 0.05)
    y_max = max(v_sorted.max(), full_v) + 0.12
    ax_a.set_ylim(y_min, y_max)

    ax_a.grid(axis="y", alpha=0.25, linewidth=0.5)
    ax_a.set_axisbelow(True)
    ax_a.text(
        -0.18,
        1.05,
        "a",
        transform=ax_a.transAxes,
        fontsize=11,
        fontweight="bold",
        va="bottom",
    )

    # ============================================================
    # Panel b
    # ============================================================
    ax_b = fig.add_subplot(gs[1, 0])

    ax_b.bar(
        x,
        d_sorted,
        color=colors_d,
        edgecolor="white",
        linewidth=0.5,
        width=0.72,
    )

    ax_b.axhline(0, color=COLOR_GUIDE, linewidth=0.7, zorder=0)
    ax_b.axhline(
        full_d,
        ls="--",
        color=COLOR_DVOL,
        linewidth=0.8,
        zorder=0,
        alpha=0.7,
    )

    ax_b.text(
        0.60,
        full_d + 0.02,
        f"all data ({full_d:.2f})",
        transform=ax_b.get_yaxis_transform(),
        ha="center",
        va="bottom",
        fontsize=7,
        color=COLOR_DVOL,
        style="italic",
    )

    for i, v in enumerate(d_sorted):
        if v >= 0:
            ax_b.text(i, v + 0.015, f"{v:.2f}",
                      ha="center", va="bottom", fontsize=7, color="#333")
        else:
            ax_b.text(i, v - 0.025, f"{v:.2f}",
                      ha="center", va="top", fontsize=7, color="#333")

    ax_b.set_xticks(x)
    ax_b.set_xticklabels(tm_sorted, fontsize=8)
    ax_b.set_ylabel(r"$\Delta$Volume $R^2$")

    y_min = min(0, d_sorted.min() - 0.05)
    y_max = max(d_sorted.max(), full_d) + 0.10
    ax_b.set_ylim(y_min, y_max)

    ax_b.grid(axis="y", alpha=0.25, linewidth=0.5)
    ax_b.set_axisbelow(True)
    ax_b.text(
        -0.18,
        1.05,
        "b",
        transform=ax_b.transAxes,
        fontsize=11,
        fontweight="bold",
        va="bottom",
    )

    # ============================================================
    # Panel c
    # ============================================================
    ax_c = fig.add_subplot(gs[:, 1:])

    ax_c.scatter(
        full_v,
        full_d,
        s=160,
        marker="*",
        color=COLOR_VOLTAGE,
        edgecolor="white",
        linewidth=1.5,
        zorder=5,
        label=f"All data (n={n_all})",
    )

    for tm in TM_LIST:
        v = data[tm]["average_voltage"]["R2"]
        d = data[tm]["max_delta_volume"]["R2"]
        n = data[tm]["average_voltage"]["n_samples"]

        if tm == "Fe":
            ax_c.scatter(
                v,
                d,
                s=180,
                color=COLOR_FE,
                edgecolor="#3A1A0A",
                linewidth=1.2,
                zorder=6,
                label=f"Fe (n={n})",
            )

            ax_c.annotate(
                "Fe-subset\nreversal",
                xy=(v, d),
                xytext=(v + 0.18, d - 0.04),
                fontsize=9,
                fontweight="bold",
                color=COLOR_FE,
                ha="left",
                va="top",
                arrowprops=dict(
                    arrowstyle="->",
                    color=COLOR_FE,
                    lw=1.0,
                    connectionstyle="arc3,rad=0.2",
                ),
            )
        else:
            ax_c.scatter(
                v,
                d,
                s=80,
                color=COLOR_NEUTRAL,
                edgecolor="white",
                linewidth=0.8,
                zorder=4,
            )

            if tm == "V":
                offset = (-3, -12)
                ha = "right"
            else:
                offset = (5, 5)
                ha = "left"

            ax_c.annotate(
                tm,
                xy=(v, d),
                xytext=offset,
                textcoords="offset points",
                fontsize=7.5,
                color="#444",
                ha=ha,
            )

    ax_c.axhline(0, color=COLOR_GUIDE, linewidth=0.6, zorder=0, alpha=0.5)
    ax_c.axvline(0, color=COLOR_GUIDE, linewidth=0.6, zorder=0, alpha=0.5)

    lim_v_lo = -0.10
    lim_v_hi = max(v_r2.max(), full_v) + 0.12
    lim_d_lo = -0.10
    lim_d_hi = max(d_r2.max(), full_d) + 0.10

    diag_lo = max(lim_v_lo, lim_d_lo)
    diag_hi = min(lim_v_hi, lim_d_hi)

    ax_c.plot(
        [diag_lo, diag_hi],
        [diag_lo, diag_hi],
        ls=":",
        color=COLOR_GUIDE,
        linewidth=0.7,
        alpha=0.6,
        zorder=0,
    )

    ax_c.text(
        diag_hi * 0.7,
        diag_hi * 0.75,
        "$R^2_{V} = R^2_{\\Delta V}$",
        fontsize=7.5,
        color=COLOR_GUIDE,
        style="italic",
        ha="left",
        va="bottom",
        rotation=33,
    )

    ax_c.set_xlim(lim_v_lo, lim_v_hi)
    ax_c.set_ylim(lim_d_lo, lim_d_hi)

    ax_c.set_xlabel(r"Voltage $R^2$ (per-TM subset)")
    ax_c.set_ylabel(r"$\Delta$Volume $R^2$ (per-TM subset)")

    ax_c.grid(alpha=0.25, linewidth=0.5)
    ax_c.set_axisbelow(True)

    ax_c.legend(
        loc="upper left",
        frameon=False,
        fontsize=7.5,
        handletextpad=0.4,
        borderpad=0.3,
    )

    ax_c.text(
        -0.13,
        1.025,
        "c",
        transform=ax_c.transAxes,
        fontsize=11,
        fontweight="bold",
        va="bottom",
    )

    return fig


def main():
    print("=" * 60)
    print("Figure 5 v2: dominant counting + per-fold scaler")
    print("=" * 60)

    fig = make_figure()

    out_dir = PATCH_DIR
    out_pdf = out_dir / "fig5_v2_tm_subspace_reversal.pdf"
    out_png = out_dir / "fig5_v2_tm_subspace_reversal.png"

    fig.savefig(out_pdf, bbox_inches="tight", dpi=300)
    fig.savefig(out_png, bbox_inches="tight", dpi=300)
    plt.close(fig)

    print("\n已保存:")
    print(f"  {out_pdf}")
    print(f"  {out_png}")


if __name__ == "__main__":
    main()