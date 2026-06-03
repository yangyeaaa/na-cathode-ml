"""
Fig4_v3_script.py
=================

修复版 Figure 4: 三模型对比 + Δvolume parity 详图.

vs Fig4 script v2.py 的改动:
  1. 所有 metrics 数字改为 v2 (per-fold scaler + 6-seed)
  2. parity npz 文件路径切换到 *_v2.npz
  3. +21% 改为 +19% (基于实测)
  4. CGCNN voltage std 大幅缩小 (0.05 → 0.005), 改为 ±0.00 显示

最新 v2 数字 (来源:
    mp_baseline/baseline_metrics.json
    mp_baseline/roost_metrics_v2.json
    mp_baseline/cgcnn_multi_seed_summary.json
):
  RF:    V=0.683, C=0.606, ΔV=0.232
  Roost: V=0.627, C=0.482, ΔV=0.213
  CGCNN: V=0.564±0.005, C=0.574±0.021, ΔV=0.277±0.044

输出:
  fig4_v3_three_model_comparison.pdf
  fig4_v3_three_model_comparison.png
"""

import warnings
warnings.filterwarnings("ignore")

import json
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl


# ============================================================
# RSC 期刊配色 + 字体设置 (保持与 v2 一致)
# ============================================================
mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans", "Liberation Sans"],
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

COLOR_RF    = "#3B6D11"
COLOR_ROOST = "#534AB7"
COLOR_CGCNN = "#D85A30"
COLOR_GUIDE = "#5F5E5A"

MODELS = ["RF + Magpie", "MiniRoost", "MiniCGCNN"]
MODEL_COLORS = [COLOR_RF, COLOR_ROOST, COLOR_CGCNN]

TARGETS = ["Voltage", "Capacity", "ΔVolume"]


# ============================================================
# 数据 (v2 最终数字, 来自实测 json)
# ============================================================
# RF + Magpie: deterministic, 单次结果
rf_metrics = {
    "voltage":      {"R2": 0.683, "MAE_over_std": 0.404},
    "capacity":     {"R2": 0.606, "MAE_over_std": 0.398},
    "delta_volume": {"R2": 0.232, "MAE_over_std": 0.566},
}

# MiniRoost v2: per-fold scaler, 单次结果
roost_metrics = {
    "voltage":      {"R2": 0.627, "MAE_over_std": 0.434},
    "capacity":     {"R2": 0.482, "MAE_over_std": 0.451},
    "delta_volume": {"R2": 0.213, "MAE_over_std": 0.561},
}

# MiniCGCNN v2: 6-seed mean ± std (来自 cgcnn_multi_seed_summary.json)
cgcnn_metrics = {
    "voltage":      {"R2_mean": 0.5646, "R2_std": 0.0048,
                     "MAEsigma_mean": 0.4492, "MAEsigma_std": 0.0068},
    "capacity":     {"R2_mean": 0.5737, "R2_std": 0.0213,
                     "MAEsigma_mean": 0.4031, "MAEsigma_std": 0.0135},
    "delta_volume": {"R2_mean": 0.2768, "R2_std": 0.0435,
                     "MAEsigma_mean": 0.5185, "MAEsigma_std": 0.0131},
}


# ============================================================
# 加载真实 parity 数据 (v2)
# ============================================================
def load_parity_data():
    """加载 Δvolume 真实预测 (v2 数据)."""
    parity_dir = Path("./mp_baseline")
    files = {
        # RF: 原 baseline_na.py 输出, 名字不变
        "RF + Magpie": parity_dir / "rf_parity_delta_volume.npz",
        # Roost v2: 你刚跑的
        "MiniRoost":   parity_dir / "roost_parity_delta_volume_v2.npz",
        # CGCNN v2: 你刚跑的 (注意: 这是 multi-task seed=42 单次)
        "MiniCGCNN":   parity_dir / "cgcnn_parity_delta_volume_v2.npz",
    }
    data = {}
    for name, fp in files.items():
        if fp.exists():
            arr = np.load(fp)
            data[name] = (arr["y_true"], arr["y_pred"])
            print(f"  [真实数据] {name}: n={len(arr['y_true'])}")
        else:
            print(f"  [警告] 文件不存在: {fp.name}, 使用占位数据")
            data[name] = synthesize_placeholder(name)
    return data


def synthesize_placeholder(name):
    rng = np.random.RandomState(hash(name) % 1000)
    y_true = rng.uniform(0, 0.5, 356)
    y_pred = y_true + rng.normal(0, 0.06, 356)
    y_pred = np.clip(y_pred, 0, None)
    return y_true, y_pred


# ============================================================
# 绘图主函数
# ============================================================
def make_figure():
    fig = plt.figure(figsize=(7.0, 4.8))

    gs = fig.add_gridspec(
        2, 3,
        height_ratios=[1.0, 1.1],
        hspace=0.50, wspace=0.40,
        left=0.08, right=0.98, top=0.94, bottom=0.10,
    )

    x = np.arange(3)
    width = 0.27

    # ============================================================
    # Panel (a): 三模型 R² (含 CGCNN error bars)
    # ============================================================
    ax_a = fig.add_subplot(gs[0, 0])
    r2_rf = [rf_metrics[t]["R2"] for t in ["voltage", "capacity", "delta_volume"]]
    r2_roost = [roost_metrics[t]["R2"] for t in ["voltage", "capacity", "delta_volume"]]
    r2_cgcnn = [cgcnn_metrics[t]["R2_mean"] for t in ["voltage", "capacity", "delta_volume"]]
    r2_cgcnn_err = [cgcnn_metrics[t]["R2_std"] for t in ["voltage", "capacity", "delta_volume"]]

    ax_a.bar(x - width, r2_rf, width, color=COLOR_RF,
             edgecolor="white", linewidth=0.5, label="RF + Magpie")
    ax_a.bar(x, r2_roost, width, color=COLOR_ROOST,
             edgecolor="white", linewidth=0.5, label="MiniRoost")
    ax_a.bar(x + width, r2_cgcnn, width, color=COLOR_CGCNN,
             edgecolor="white", linewidth=0.5, label="MiniCGCNN")
    ax_a.errorbar(x + width, r2_cgcnn, yerr=r2_cgcnn_err,
                  fmt="none", ecolor="#3A1A0A", elinewidth=0.8,
                  capsize=2, capthick=0.8)

    ax_a.set_xticks(x)
    ax_a.set_xticklabels(TARGETS)
    ax_a.set_ylabel(r"$R^2$ (higher is better)")
    ax_a.set_ylim(0, 0.78)
    ax_a.grid(axis="y", alpha=0.3, linewidth=0.5)
    ax_a.set_axisbelow(True)
    ax_a.legend(
        loc="upper right",
        bbox_to_anchor=(1.005, 1.02),
        frameon=False, ncol=1, fontsize=7,
        handlelength=1.0, handletextpad=0.4,
        borderpad=0.1, labelspacing=0.25,
    )
    ax_a.text(-0.20, 1.05, "a", transform=ax_a.transAxes,
              fontsize=11, fontweight="bold", va="bottom")

    # ============================================================
    # Panel (b): MAE/σ_y (含 CGCNN error bars, 阈值线)
    # ============================================================
    ax_b = fig.add_subplot(gs[0, 1])
    rel_rf = [rf_metrics[t]["MAE_over_std"] for t in ["voltage", "capacity", "delta_volume"]]
    rel_roost = [roost_metrics[t]["MAE_over_std"] for t in ["voltage", "capacity", "delta_volume"]]
    rel_cgcnn = [cgcnn_metrics[t]["MAEsigma_mean"] for t in ["voltage", "capacity", "delta_volume"]]
    rel_cgcnn_err = [cgcnn_metrics[t]["MAEsigma_std"] for t in ["voltage", "capacity", "delta_volume"]]

    ax_b.bar(x - width, rel_rf, width, color=COLOR_RF,
             edgecolor="white", linewidth=0.5)
    ax_b.bar(x, rel_roost, width, color=COLOR_ROOST,
             edgecolor="white", linewidth=0.5)
    ax_b.bar(x + width, rel_cgcnn, width, color=COLOR_CGCNN,
             edgecolor="white", linewidth=0.5)
    ax_b.errorbar(x + width, rel_cgcnn, yerr=rel_cgcnn_err,
                  fmt="none", ecolor="#3A1A0A", elinewidth=0.8,
                  capsize=2, capthick=0.8)

    ax_b.axhline(0.5, ls="--", color=COLOR_GUIDE, linewidth=0.8, zorder=0)
    ax_b.text(2.45, 0.62, r"informativeness threshold",
              ha="right", va="bottom", fontsize=7.5, color=COLOR_GUIDE)

    ax_b.set_xticks(x)
    ax_b.set_xticklabels(TARGETS)
    ax_b.set_ylabel(r"MAE / $\sigma_y$ (lower is better)")
    ax_b.set_ylim(0, 0.70)
    ax_b.grid(axis="y", alpha=0.3, linewidth=0.5)
    ax_b.set_axisbelow(True)
    ax_b.text(-0.20, 1.05, "b", transform=ax_b.transAxes,
              fontsize=11, fontweight="bold", va="bottom")

    # ============================================================
    # Panel (c): Δvolume R² zoom-in (含 CGCNN error bar)
    # ============================================================
    ax_c = fig.add_subplot(gs[0, 2])
    dv_r2_means = [rf_metrics["delta_volume"]["R2"],
                   roost_metrics["delta_volume"]["R2"],
                   cgcnn_metrics["delta_volume"]["R2_mean"]]
    dv_r2_errs = [0, 0, cgcnn_metrics["delta_volume"]["R2_std"]]

    bars = ax_c.bar(np.arange(3), dv_r2_means,
                    color=MODEL_COLORS, edgecolor="white", linewidth=0.5,
                    width=0.6, yerr=dv_r2_errs, ecolor="#3A1A0A",
                    capsize=3, error_kw=dict(elinewidth=0.8, capthick=0.8))

    # 计算 ΔV improvement 标注
    rf_v = dv_r2_means[0]
    cgcnn_v = dv_r2_means[2]
    rel_gain = (cgcnn_v - rf_v) / rf_v * 100
    ax_c.annotate(
        f"+{rel_gain:.0f}%",
        xy=(2, cgcnn_v + dv_r2_errs[2]),
        xytext=(2, cgcnn_v + 0.10),
        ha="center", fontsize=9, fontweight="bold", color=COLOR_CGCNN,
        arrowprops=dict(arrowstyle="-", lw=0.6, color=COLOR_CGCNN),
    )

    # bar 上/旁的数值
    for i, (b, v) in enumerate(zip(bars, dv_r2_means)):
        if i == 2:
            ax_c.text(b.get_x() + b.get_width()/2, v / 2,
                      f"0.28\n±0.04", ha="center", va="center",
                      fontsize=7, color="white", fontweight="bold",
                      linespacing=1.0)
        else:
            ax_c.text(b.get_x() + b.get_width()/2, v - 0.022,
                      f"{v:.3f}", ha="center", va="top", fontsize=7.5,
                      color="white", fontweight="bold")

    ax_c.set_xticks(np.arange(3))
    ax_c.set_xticklabels(["RF +\nMagpie", "MiniRoost", "MiniCGCNN"],
                         fontsize=7.5)
    ax_c.set_ylabel(r"$R^2$ on $\Delta$Volume")
    ax_c.set_ylim(0, 0.45)
    ax_c.grid(axis="y", alpha=0.3, linewidth=0.5)
    ax_c.set_axisbelow(True)
    ax_c.text(-0.20, 1.05, "c", transform=ax_c.transAxes,
              fontsize=11, fontweight="bold", va="bottom")

    # ============================================================
    # Panel (d, e, f): Δvolume parity 三联图 (v2 真实预测)
    # ============================================================
    parity_data = load_parity_data()
    panel_letters = ["d", "e", "f"]
    lim_lo, lim_hi = -0.02, 0.55

    parity_r2_labels = {
        "RF + Magpie": rf_metrics["delta_volume"]["R2"],
        "MiniRoost":   roost_metrics["delta_volume"]["R2"],
        "MiniCGCNN":   None,
    }

    for col, model in enumerate(MODELS):
        ax = fig.add_subplot(gs[1, col])
        y_true, y_pred = parity_data[model]

        ax.scatter(y_true, y_pred,
                   s=10, alpha=0.45,
                   color=MODEL_COLORS[col],
                   edgecolor="none",
                   rasterized=True)

        ax.plot([lim_lo, lim_hi], [lim_lo, lim_hi],
                ls="--", color=COLOR_GUIDE, linewidth=0.8, zorder=0)

        if model == "MiniCGCNN":
            mean_r2 = cgcnn_metrics["delta_volume"]["R2_mean"]
            std_r2 = cgcnn_metrics["delta_volume"]["R2_std"]
            label = f"$R^2$ = {mean_r2:.2f} ± {std_r2:.2f}\n(mean ± std, n=6)"
        else:
            r2 = parity_r2_labels[model]
            label = f"$R^2$ = {r2:.3f}"
        ax.text(0.97, 0.05, label,
                transform=ax.transAxes,
                ha="right", va="bottom",
                fontsize=8.0,
                color=MODEL_COLORS[col],
                fontweight="bold")

        ax.text(0.04, 0.95, model,
                transform=ax.transAxes,
                ha="left", va="top",
                fontsize=9, fontweight="bold")

        ax.set_xlim(lim_lo, lim_hi)
        ax.set_ylim(lim_lo, lim_hi)
        ax.set_xticks([0, 0.1, 0.2, 0.3, 0.4, 0.5])
        ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4, 0.5])
        ax.set_xlabel(r"True $\Delta$Volume")
        if col == 0:
            ax.set_ylabel(r"Predicted $\Delta$Volume")
        else:
            ax.set_yticklabels([])
        ax.set_aspect("equal", adjustable="box")
        ax.grid(alpha=0.25, linewidth=0.5)
        ax.set_axisbelow(True)
        ax.text(-0.18 if col == 0 else -0.05, 1.05, panel_letters[col],
                transform=ax.transAxes,
                fontsize=11, fontweight="bold", va="bottom")

    return fig


def main():
    print("=" * 60)
    print("Figure 4 v3: per-fold scaler + 6-seed multi-seed results")
    print("=" * 60)
    fig = make_figure()
    out_dir = Path(".")
    fig.savefig(out_dir / "fig4_v3_three_model_comparison.pdf",
                bbox_inches="tight", dpi=300)
    fig.savefig(out_dir / "fig4_v3_three_model_comparison.png",
                bbox_inches="tight", dpi=300)
    plt.close(fig)
    print("\n已保存:")
    print("  fig4_v3_three_model_comparison.pdf (投稿用矢量稿)")
    print("  fig4_v3_three_model_comparison.png (预览/PPT 用)")


if __name__ == "__main__":
    main()
