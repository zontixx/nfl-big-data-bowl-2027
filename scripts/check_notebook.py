from pathlib import Path
import ast
import json
import sys


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_PATH = ROOT / "notebook" / "bdb2027-final.ipynb"

REQUIRED_SYMBOLS = [
    "players",
    "combine_results",
    "games",
    "player_tracking",
    "pass_rush_tracking",
    "motion_event_features",
    "player_motion_features",
    "first_season_outcomes",
    "analysis_frame",
    "main_result",
    "forty_result",
    "slower_result",
    "bootstrap_results",
    "split_half_results",
    "season_stability",
]


def main() -> int:
    notebook = json.loads(
        NOTEBOOK_PATH.read_text(encoding="utf-8")
    )

    errors = []
    code_text = []

    for index, cell in enumerate(notebook["cells"]):
        if cell.get("cell_type") != "code":
            continue

        source = "".join(cell.get("source", []))
        code_text.append(source)

        try:
            ast.parse(source)
        except SyntaxError as exc:
            errors.append(
                f"第 {index} 个单元格存在语法错误：{exc}"
            )

        for output in cell.get("outputs", []):
            if output.get("output_type") == "error":
                errors.append(
                    f"第 {index} 个单元格仍包含错误输出："
                    f"{output.get('ename')}: {output.get('evalue')}"
                )

    joined_source = "\n\n".join(code_text)

    for symbol in REQUIRED_SYMBOLS:
        if symbol not in joined_source:
            errors.append(f"Notebook 缺少必要变量或步骤：{symbol}")

    if "side_speed =" not in joined_source:
        errors.append("Notebook 缺少 side_speed 构造代码")

    if "main_result = fit_incremental_model" not in joined_source:
        errors.append("Notebook 缺少主模型拟合代码")

    if "forty_result = fit_incremental_model" not in joined_source:
        errors.append("Notebook 缺少 40 码子样本模型代码")

    if errors:
        print("Notebook 检查未通过：\n")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Notebook 静态检查通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
