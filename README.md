# Na Cathode ML — Path X Patches

钠离子电池正极性质预测的机器学习代码与复现实验产物。本仓库包含修复版建模脚本、基线对比、子集分析以及论文配图脚本。

## 目录结构

```
.
├── paches/                # 脚本与补丁（详细说明见 paches/README.md）
│   ├── utils.py                   统一工具模块
│   ├── subset_analysis_v2.py      修复版子集分析
│   ├── mini_cgcnn_v2.py           修复版 CGCNN
│   ├── mini_roost_v2.py           修复版 Roost
│   ├── baseline_na_v2.py          经典基线
│   ├── run_cgcnn_multi_seed.py    多种子批量运行
│   ├── rbf_gamma_check.py         RBF γ 合理性验证
│   ├── Fig4_v3_script.py          Figure 4 绘图
│   ├── Fig5_v2_script.py          Figure 5 绘图
│   ├── PAPER_NUMBER_UPDATES.md     论文必改数字清单
│   └── METHODS_CLARIFICATIONS.tex  Methods 章节 LaTeX 片段
└── mp_baseline/           # 数据、指标与图（na_electrodes.csv、na_structures.pkl、各模型 metrics/parity）
```

完整的修复内容、文件清单与运行方式见 [`paches/README.md`](paches/README.md)。

## 环境

Python 3.9。建议在虚拟环境中安装依赖（numpy、pandas、scikit-learn、matplotlib、pytorch 等）。

## 引用

如果本仓库对你的研究有帮助，请引用对应论文（见下方 BibTeX，发表后补全）。

```bibtex
@article{yang_na_cathode,
  title  = {Beyond composition for lattice response: a target-aware benchmark},
  author = {Yang and others},
  year   = {2026}
}
```

## 许可

本仓库以 MIT 许可发布，见 [`LICENSE`](LICENSE)。
