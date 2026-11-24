# 跑得快，稳定，但仍然不够

## 10 Hz 冲传追踪数据能比 NFL 联合试训多告诉我们什么？

这是我对 **2027 NFL Big Data Bowl** 的一次完整分析。项目检验一个很实际的问题：防守锋线的联合试训追踪数据，能否在体重、NGS 运动评分、边路或内侧角色以及选秀年份之外，进一步解释新秀首个 NFL 赛季的施压表现。

[Kaggle 比赛](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027) · [公开 Notebook](https://www.kaggle.com/code/zhangxxu/bdb2027-final) · [中文项目总结](article/中文项目总结.md) · [Kaggle 英文投稿存档](article/fast-stable-and-still-not-enough.md)

## 主要结论

联合试训冲传动作确实包含稳定、可重复的信息。

- 到达 2 码和 5 码所用时间、前 1 秒位移、1 秒速度和最大速度具有较好的重测信度。
- 峰值加速度、路径效率和急转弯后的二次加速不稳定，不适合被当成球员的固定特质。
- 最大速度与首赛季施压率存在原始正相关，Spearman 相关系数为 `0.38`。
- 但控制体重、NGS 运动评分、角色和选秀年份后，这种关系消失。

| 模型 | 样本量 | 每增加 1 个标准差的 OR | 95% CI | p 值 |
|---|---:|---:|---:|---:|
| 最大速度 + 体型 + NGS | 61 | 0.99 | 0.88–1.11 | 0.85 |
| 最大速度 + 40 码子样本 | 45 | 0.95 | 0.83–1.08 | 0.28 |
| 较弱一侧最大速度 + 体型 + NGS | 56 | 0.94 | 0.85–1.04 | 0.25 |

球员级 bootstrap 得到的主模型 OR 为 `0.99`，95% 区间为 `0.89–1.27`。因此，这组数据没有证明最大速度能稳定提高对 NFL 施压表现的解释力，但也没有把中等效应完全排除。

## 项目解决的问题

追踪系统很容易用“记录了多少信息”来证明价值。球队真正关心的是另一个问题：在已有体测数据和球探评分之外，新指标是否还能改善人员决策？

这个项目把两件事分开：

1. **测量质量**：同一名球员两次动作是否能得到相近结果。
2. **增量价值**：稳定指标是否能在已有信息之外解释 NFL 表现。

最大速度通过了第一项检验，却没有通过第二项。这正是项目最有价值的部分：稳定不等于有用，细节更多也不等于预测更准。

## 数据与方法

- `118` 名防守锋线球员
- `225` 次 `PASS_RUSH_DRILL` 联合试训动作
- `106` 名球员有两次镜像动作，用于重测信度分析
- 首个 NFL 赛季至少 `50` 次冲传，最终纳入 `61` 人
- 更广泛的合格样本包含 `23,929` 次冲传和 `2,436` 次施压事件
- 使用含过度离散校正的二项 GLM
- 控制体重、NGS 运动评分、边路/内侧角色和选秀年份
- 进行 `1,000` 次球员级 bootstrap

施压定义为传球防守回合中存在 `time_to_pressure`。同赛季内，施压率的随机分半信度中位数约为 `0.72`；跨赛季相关约为 `0.45–0.57`，说明结果是可测量的，但同时受球队角色和比赛环境影响。

## 核心图表

### 联合试训动作具有稳定的运动结构

![冲传动作轨迹与速度曲线](figures/fig2_trajectories.png)

### 并非每个追踪指标都能代表稳定能力

![动作指标重测信度](figures/fig3_reliability.png)

### 原始速度优势在控制变量后消失

![原始关联与调整后模型](figures/fig4_adjustment.png)

完整分析、七张图和局限说明见：[中文项目总结](article/中文项目总结.md)。

## 仓库结构

```text
.
├── README.md
├── article/
│   ├── 中文项目总结.md
│   └── fast-stable-and-still-not-enough.md
├── notebook/
│   └── bdb2027-final.ipynb
├── figures/
│   ├── fig1_cohort.png
│   ├── fig2_trajectories.png
│   ├── fig3_reliability.png
│   ├── fig4_adjustment.png
│   ├── fig5_outcome_stability.png
│   ├── fig6_selection.png
│   └── fig7_playbook.png
├── results/
│   ├── main_models.csv
│   ├── bootstrap_results.csv
│   ├── table1_reliability.csv
│   ├── split_half_reliability.csv
│   └── season_stability.csv
├── scripts/
│   └── check_repository.py
├── requirements.txt
├── CITATION.cff
└── LICENSE
```

## 如何复现

推荐直接在 [Kaggle Notebook](https://www.kaggle.com/code/zhangxxu/bdb2027-final) 中运行，比赛数据已经与 Notebook 关联。

本地运行步骤：

1. 在 Kaggle 接受比赛规则并下载数据。
2. 安装 `requirements.txt` 中的依赖。
3. 将 CSV 文件放入本地 `data/` 目录。
4. 设置环境变量 `BDB_DATA_DIR` 指向数据目录。
5. 设置环境变量 `BDB_OUTPUT_DIR` 指向图片与表格输出目录。
6. 从第一个代码单元开始依次运行。

示例：

```powershell
$env:BDB_DATA_DIR = "C:\path\to\nfl-big-data-bowl-2027"
$env:BDB_OUTPUT_DIR = "C:\path\to\output"
jupyter nbconvert --to notebook --execute notebook/bdb2027-final.ipynb
```

## 数据声明

本项目**不重新分发比赛数据**。

仓库不包含原始 CSV、球员级特征表、逐回合结果或任何可重建原始记录的数据文件。比赛数据受 2027 NFL Big Data Bowl 规则和 CC BY-NC 4.0 许可约束，使用者应先在 Kaggle 接受规则后自行下载。

## 引用

如果引用本项目，请同时引用原始比赛数据：

> Lopez, Michael; Blake, Ally; Bliss, Tom; Howard, Addison; and Mooney, Paul. *NFL Big Data Bowl 2027*. Kaggle, 2026. https://www.kaggle.com/competitions/nfl-big-data-bowl-2027

## 许可证

原创代码使用 MIT License；原创文章和图表使用 CC BY-NC 4.0，并继续受比赛数据条款约束。详见 [THIRD_PARTY.md](THIRD_PARTY.md)。
