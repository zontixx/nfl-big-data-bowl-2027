from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "article/fast-stable-and-still-not-enough.md",
    "notebook/bdb2027-final.ipynb",
    "figures/fig1_cohort.png",
    "figures/fig2_trajectories.png",
    "figures/fig3_reliability.png",
    "figures/fig4_adjustment.png",
    "figures/fig5_outcome_stability.png",
    "figures/fig6_selection.png",
    "figures/fig7_playbook.png",
    "results/main_models.csv",
    "results/bootstrap_results.csv",
    "results/table1_reliability.csv",
    "results/split_half_reliability.csv",
    "results/season_stability.csv",
]

FORBIDDEN_PATTERNS = [
    "combine_tracking.csv",
    "game_tracking_*.csv",
    "player_play.csv",
    "analysis_frame.csv",
    "player_motion_features.csv",
    "*.parquet",
    "*.feather",
    "*.pkl",
    "*.pickle",
]


def main() -> int:
    errors = []
    warnings = []

    for relative_path in REQUIRED_FILES:
        path = ROOT / relative_path
        if not path.exists():
            errors.append(f"缺少必要文件：{relative_path}")
        elif path.stat().st_size == 0:
            errors.append(f"必要文件为空：{relative_path}")
        elif path.stat().st_size > 10 * 1024 * 1024:
            warnings.append(
                f"文件较大，GitHub 可能无法直接预览：{relative_path}"
            )

    for pattern in FORBIDDEN_PATTERNS:
        for path in ROOT.rglob(pattern):
            if ".git" not in path.parts:
                errors.append(
                    f"发现禁止提交的比赛数据文件："
                    f"{path.relative_to(ROOT)}"
                )

    if errors:
        print("仓库检查未通过：\n")
        for error in errors:
            print(f"- {error}")
        print("\n请补齐上面列出的文件。")
        return 1

    print("仓库检查通过。")

    for warning in warnings:
        print(f"警告：{warning}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
