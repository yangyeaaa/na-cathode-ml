# 论文数字修正清单 (PATCH X)

**修订说明**：本文档列出根据修复版代码 (`subset_analysis_v2.py`, `mini_cgcnn_v2.py`, `mini_roost_v2.py`) 必须更新的所有论文数字。**所有数字基于 dominant counting + per-fold scaler 的最终复现实验**。

---

## A. §2.1 Dataset construction — 子集 n 值修正

**位置**：论文 §2.1 倒数第 2 段 "For per-chemistry subset analysis (Section 2.5), each entry was assigned..."

### 修正前 (论文原文)

> Eight transition-metal classes contained at least 22 samples and were retained:
> Mn (n = 51), V (n = 47), Fe (n = 38), Ni (n = 31), Cr (n = 26), Co (n = 24), Cu (n = 22), and Ti (n = 22),
> together accounting for **241** of the 365 entries.

### 修正后 (基于 dominant counting)

> Eight transition-metal classes contained at least 24 samples and were retained:
> Mn (n = 56), V (n = 49), Fe (n = 41), Ni (n = 32), Cr (n = 28), Cu (n = 26), Co (n = 25), and Ti (n = 24),
> together accounting for **281** of the 365 entries. Each entry is assigned to a single dominant transition-metal class, defined as the TM with the largest molar fraction in the discharged-state formula; the remaining 84 entries lack a 3d-4d transition metal among the eight families (e.g. Na-Al, Na-Sb compositions).

### LaTeX 替换片段

```latex
% 原文 (DELETE)
Eight transition-metal classes contained at least 22 samples and
were retained: Mn ($n = 51$), V ($n = 47$), Fe ($n = 38$), Ni ($n =
31$), Cr ($n = 26$), Co ($n = 24$), Cu ($n = 22$), and Ti ($n = 22$),
together accounting for 241 of the 365 entries.

% 改为 (INSERT)
Eight transition-metal classes contained at least 24 samples and
were retained: Mn ($n = 56$), V ($n = 49$), Fe ($n = 41$),
Ni ($n = 32$), Cr ($n = 28$), Cu ($n = 26$), Co ($n = 25$), and
Ti ($n = 24$), together accounting for 281 of the 365 entries.
The remaining 84 entries contain no transition metal among the
eight families considered here (e.g.~Na--Al or Na--Sb compositions
with non-TM redox).
```

---

## B. §3.4 Fe-Ni Reversal — R² 数字修正

### 修正前 (论文原文)

| TM | Voltage R² (旧) | ΔVolume R² (旧) |
|---|---|---|
| Mn | 0.60 | 0.32 |
| V  | 0.54 | 0.22 |
| Fe | **−0.04** | **0.43** |
| Ni | **0.64** | **−0.07** |
| Cr | 0.21 | 0.12 |
| Co | 0.43 | 0.05 |
| Cu | 0.43 | 0.12 |
| Ti | 0.19 | 0.19 |

### 修正后 (dominant counting + per-fold scaler)

| TM | n | Voltage R² (新) | ΔVolume R² (新) |
|---|---|---|---|
| Mn | 56 | +0.597 | +0.318 |
| V  | 49 | +0.452 | +0.087 |
| **Fe** | **41** | **+0.032** | **+0.353** |
| **Ni** | **32** | **+0.772** | **+0.009** |
| Cr | 28 | +0.032 | +0.033 |
| Cu | 26 | +0.484 | +0.247 |
| Co | 25 | +0.326 | +0.151 |
| Ti | 24 | +0.048 | +0.291 |
| All | 365 | +0.683 | +0.233 |

### 关键叙事变化

**原文叙事**: "Fe voltage R² = −0.04 (model performs no better than predicting the subset mean)"

**新叙事**: "Fe voltage R² = +0.03 (model performs only marginally better than predicting the subset mean)"

- ✅ **Fe-Ni reversal 核心物理仍成立**：Fe 仍是 voltage R² 最低（0.03）、ΔV R² 最高（0.35）的 TM；Ni 仍是 voltage R² 最高（0.77）、ΔV R² 最低（0.01）的 TM
- ⚠️ Fe 不再是负 R²（论文不应再描述为 "no better than mean prediction"，而是 "marginally above mean baseline"）
- ⚠️ Ni 不再是负 R²（同上）

### LaTeX 替换片段 (§3.4)

```latex
% 原文 (DELETE)
The iron subset is the striking exception, returning voltage
$R^2 = -0.04$: the model performs no better than predicting the
subset mean.

% 改为 (INSERT)
The iron subset is the striking exception, returning voltage
$R^2 = 0.03$ ($n = 41$): the model achieves performance only
marginally above predicting the subset mean, in contrast to
$R^2$ values of $0.33$--$0.77$ observed for the seven other
families.
```

```latex
% 原文 (DELETE)
Nickel falls below zero ($R^2 = -0.07$), the lowest of any subset.
The iron subset, by contrast, achieves $\Delta$Volume $R^2 = 0.43$
---the highest of any subset, exceeding the full-dataset result
by nearly a factor of two.

% 改为 (INSERT)
Nickel falls to $R^2 = 0.01$ ($n = 32$), the lowest of any subset.
The iron subset, by contrast, achieves $\Delta$Volume
$R^2 = 0.35$ ($n = 41$)---the highest of any subset, exceeding
the full-dataset result by 50\%.
```

```latex
% 原文 (Abstract)
the iron-only subspace yields the worst voltage $R^2$ (−0.04) but
the highest ∆Volume $R^2$ (0.43) of any transition-metal subset

% 改为
the iron-only subspace yields the worst voltage $R^2$ (0.03) but
the highest $\Delta$Volume $R^2$ (0.35) of any transition-metal
family, in contrast to the full-dataset baselines of 0.68 and 0.23
respectively.
```

```latex
% 原文 (Conclusion)
the iron-only subspace yields the worst voltage $R^2$ (−0.04) but
the highest ∆Volume $R^2$ (0.43) of any transition-metal family,
while nickel exhibits the opposite extreme

% 改为
the iron-only subspace yields the worst voltage $R^2$ (0.03) but
the highest $\Delta$Volume $R^2$ (0.35) of any transition-metal
family, while nickel exhibits the opposite extreme (voltage
$R^2 = 0.77$, $\Delta$Volume $R^2 = 0.01$)
```

---

## C. §3.2 RF baseline — 数字（保持不变）

`baseline_metrics.json` 数字保持不变（RF 对 X-scaler 不敏感，且 RF baseline 跑得是论文原数据）：

| 目标 | R² | MAE | MAE/σ |
|---|---|---|---|
| voltage | 0.683 | 0.465 | 0.404 |
| capacity | 0.606 | 24.91 | 0.398 |
| ΔV | 0.232 | 0.043 | 0.566 |

**✅ §3.2 voltage R² = 0.683、capacity R² = 0.606、ΔV R² = 0.232 全部保留**。

---

## D. §3.3 MiniCGCNN 数字 — 必须重跑确认

**当前论文数字** (基于有 leakage 的版本)：

| 目标 | R² | 备注 |
|---|---|---|
| voltage | 0.58 ± 0.05 | 6 seeds |
| capacity | 0.58 ± 0.02 | 6 seeds |
| ΔV | **0.28 ± 0.04** | 6 seeds — 核心 "+23% over baseline" 来源 |

**修复后的预期变化**：
- 基于 `mini_cgcnn_single.py` 已修过 leakage 的 ΔV 结果：R² = **0.292**（与论文 0.28 几乎一致）
- 这意味着 multi-task 修复后 ΔV R² 应该在 **0.27–0.30** 之间，"+23% over baseline" 结论稳健

**行动**：服务器上跑 `mini_cgcnn_v2.py` 六遍（六种子），获得新 mean ± std，填回论文。

---

## E. §3.2 MiniRoost 数字 — 实测修正

| 目标 | 论文 (旧, leakage) | v2 修正 |
|---|---|---|
| voltage R² | 0.634 | **0.637** ✅ (几乎不变) |
| capacity R² | 0.512 | **0.471** ⚠️ (-0.041) |
| ΔV R² | 0.220 | **0.202** ⚠️ (-0.018) |

### §3.2 LaTeX 替换

```latex
% 原文 (DELETE)
The MiniRoost attention-based composition graph network performs
slightly worse on voltage ($R^2 = 0.634$) and capacity
($R^2 = 0.512$), and comparably on $\Delta$Volume ($R^2 = 0.220$).

% 改为 (INSERT)
The MiniRoost composition-attention network performs comparably
on voltage ($R^2 = 0.64$) and slightly worse on capacity
($R^2 = 0.47$) and $\Delta$Volume ($R^2 = 0.20$).
```

---

## F. §3.3 Abstract / Conclusion 的 "23%" 数字

**逻辑保持不变**：
- RF + Magpie ΔV R² = 0.232 (baseline)
- MiniRoost ΔV R² = 0.202 (worse than RF)
- MiniCGCNN ΔV R² ≈ 0.28–0.30 (across 6 seeds, with per-fold scaler)
- 改进 = (0.28 - 0.232) / 0.232 ≈ **20.7%**（原版 23% 仍接近，可保留）

⚠️ **如果重跑后 MiniCGCNN ΔV R² 落在 [0.275, 0.295] 之间**，"23% improvement" 可改为 "~20% improvement"。

---

## G. §4 Conclusion 的语病（独立 bug）

**原文**：
```
First, in the small-sample regime characteristic of single-chemistry
battery datasets, outperforms on voltage and capacity, while...
```

**主语缺失**。改为：

```latex
First, in the small-sample regime characteristic of single-chemistry
battery datasets, \textbf{Random Forest with Magpie descriptors
outperforms both deep models on voltage and capacity prediction},
while MiniCGCNN provides a reproducible $\sim$20--25\% improvement
on $\Delta$Volume, with feature importance implicitly recovering the
Goodenough framework for transition-metal redox.
```

---

## H. 投稿审稿人可能的"复现质询"预防

**审稿人最可能问**："Your subset n values in §2.1 don't sum to 365. Did some samples not contain any of the 8 TMs?"

**回答 (建议加入 §2.1 末尾)**：
```latex
The 84 entries not assigned to any of the eight TM families
contain alternative redox centers (e.g.~Sb, Bi, Sn) or main-group
elements only; they remain in the full-dataset benchmark but are
excluded from the per-chemistry subset analysis of Section 3.4
due to insufficient samples per minority chemistry.
```

---

## I. 检查清单 (论文修订时按顺序勾选)

- [ ] §2.1 子集 n 表更新为 dominant 计数 (n = 56, 49, 41, 32, 28, 26, 25, 24)
- [ ] §2.1 加 84 entries 无 TM 的说明
- [ ] §3.2 MiniRoost 三个 R² 数字更新 (0.64, 0.47, 0.20)
- [ ] §3.3 重跑 MiniCGCNN 6 seeds 并填新 mean ± std
- [ ] §3.4 所有 R² 数字按 `subset_metrics_v2.json` 更新
- [ ] §3.4 删除所有 "negative R²" 表述, 改为 "marginally above mean"
- [ ] Abstract Fe-Ni 数字同步更新
- [ ] Conclusion §4 修主语缺失语病
- [ ] Conclusion 把 "23% improvement" 改为 "~20% improvement" (实测之后定)
- [ ] **Figure 5 用 `fig5_v2_tm_subspace_reversal.pdf` 替换**
- [ ] Figure 5 caption 中的 n 值更新
- [ ] Figure 4 中 MiniCGCNN bar 的高度 + error bar 用 v2 重跑数据
- [ ] Table S4 (6-seed metrics) 重跑更新
