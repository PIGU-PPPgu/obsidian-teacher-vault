#!/usr/bin/env python3
"""
grade_analyzer.py - 从 Excel 成绩表自动生成成绩分析报告

使用说明:
    本脚本读取 Excel (.xlsx) 成绩数据文件，自动计算各项统计指标并生成
    Obsidian Markdown 格式的成绩分析报告。

    Excel 文件预期列名（第一行为表头）:
        - 学号 (必填)
        - 姓名 (必填)
        - 成绩 (必填，数值类型)

    如果需要进退步分析，可使用 --previous 参数提供上次成绩 Excel 文件，
    其格式与当前成绩文件相同（需包含 学号 和 成绩 列）。

依赖:
    - Python 3.8+（使用 statistics 标准库）
    - openpyxl  (pip install openpyxl)

示例用法:
    # 基本用法
    python grade_analyzer.py --vault /path/to/vault --source scores.xlsx --exam-name "期中考试"

    # 指定工作表
    python grade_analyzer.py --vault /path/to/vault --source scores.xlsx --exam-name "期中考试" --sheet "高一3班"

    # 带进退步分析
    python grade_analyzer.py --vault /path/to/vault --source scores.xlsx --exam-name "期末考试" --previous prev_scores.xlsx

    # 干运行
    python grade_analyzer.py --vault /path/to/vault --source scores.xlsx --exam-name "月考1" --dry-run
"""

import argparse
import math
import os
import statistics
import sys
from datetime import datetime

try:
    import openpyxl
except ImportError:
    print("错误: 需要安装 openpyxl 库。请运行: pip install openpyxl")
    sys.exit(1)


# ──────────────────────────── 常量 ────────────────────────────

REQUIRED_COLUMNS = ["学号", "姓名", "成绩"]

OUTPUT_SUBDIR = os.path.join("01-班级管理", "成绩分析")

# 分数段定义：(下限, 上限, 标签)
SCORE_SEGMENTS = [
    (0, 30, "0-30（不及格-低）"),
    (30, 60, "30-60（不及格）"),
    (60, 70, "60-70（及格）"),
    (70, 80, "70-80（中等）"),
    (80, 90, "80-90（良好）"),
    (90, 100, "90-100（优秀）"),
]

# 及格线
PASS_LINE = 60
# 优秀线
EXCELLENCE_LINE = 90


# ──────────────────────────── 数据类 ────────────────────────────


class StudentScore:
    """学生成绩记录。"""

    def __init__(self, student_id: str, name: str, score: float):
        self.student_id = student_id
        self.name = name
        self.score = score
        self.previous_score: float | None = None
        self.rank: int = 0
        self.previous_rank: int = 0


# ──────────────────────────── 函数 ────────────────────────────


def build_arg_parser() -> argparse.ArgumentParser:
    """构建命令行参数解析器。"""
    parser = argparse.ArgumentParser(
        description="从 Excel 成绩表自动生成成绩分析报告",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--vault",
        required=True,
        help="Obsidian vault 的根目录路径",
    )
    parser.add_argument(
        "--source",
        required=True,
        help="当前考试成绩 Excel (.xlsx) 文件路径",
    )
    parser.add_argument(
        "--exam-name",
        required=True,
        help="考试名称（如 '期中考试'、'月考1'），用于报告标题和文件名",
    )
    parser.add_argument(
        "--sheet",
        default=None,
        help="工作表名称（默认读取第一个工作表）",
    )
    parser.add_argument(
        "--previous",
        default=None,
        help="上次考试成绩 Excel 文件路径（用于进退步分析）",
    )
    parser.add_argument(
        "--previous-sheet",
        default=None,
        help="上次考试成绩工作表名称",
    )
    parser.add_argument(
        "--full-score",
        type=float,
        default=100.0,
        help="满分分数（默认: 100）",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="干运行模式：只预览分析结果，不写入文件",
    )
    return parser


def validate_path(path: str, label: str, expect_dir: bool = False) -> None:
    """验证路径是否存在。"""
    if expect_dir:
        if not os.path.isdir(path):
            raise FileNotFoundError(f"{label}不存在: {path}")
    else:
        if not os.path.isfile(path):
            raise FileNotFoundError(f"{label}不存在: {path}")
        if not path.lower().endswith(".xlsx"):
            raise ValueError(f"{label}不是 .xlsx 文件: {path}")


def read_scores(source_path: str, sheet_name: str | None = None) -> list[StudentScore]:
    """
    从 Excel 文件读取成绩数据，返回学生成绩列表。
    """
    print(f"📖 正在读取成绩文件: {source_path}")
    wb = openpyxl.load_workbook(source_path, read_only=True, data_only=True)

    if sheet_name:
        if sheet_name not in wb.sheetnames:
            available = ", ".join(wb.sheetnames)
            raise ValueError(f"工作表 '{sheet_name}' 不存在。可用: {available}")
        ws = wb[sheet_name]
        print(f"   使用工作表: {sheet_name}")
    else:
        ws = wb.active
        print(f"   使用工作表: {ws.title}")

    # 解析表头
    header_row = next(ws.iter_rows(min_row=1, max_row=1, values_only=True))
    col_map: dict[str, int] = {}
    for idx, val in enumerate(header_row):
        if val is not None:
            col_map[str(val).strip()] = idx

    missing = [c for c in REQUIRED_COLUMNS if c not in col_map]
    if missing:
        raise ValueError(f"缺少必填列: {', '.join(missing)}")

    # 读取数据
    students: list[StudentScore] = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if all(cell is None for cell in row):
            continue

        sid = row[col_map["学号"]]
        name = row[col_map["姓名"]]
        score = row[col_map["成绩"]]

        if sid is None or name is None or score is None:
            continue

        try:
            score_val = float(score)
        except (ValueError, TypeError):
            print(f"   ⚠️  学生 {name} 的成绩 '{score}' 无法转换为数字，已跳过")
            continue

        # 基本校验
        if score_val < 0 or score_val > 150:
            print(f"   ⚠️  学生 {name} 的成绩 {score_val} 异常，已跳过")
            continue

        students.append(StudentScore(str(sid).strip(), str(name).strip(), score_val))

    wb.close()
    print(f"   共读取 {len(students)} 条成绩记录")
    return students


def load_previous_scores(
    previous_path: str,
    sheet_name: str | None,
    students: list[StudentScore],
) -> None:
    """
    加载上次成绩并匹配到当前学生列表。
    通过学号进行匹配。
    """
    print(f"📖 正在读取上次成绩文件: {previous_path}")
    prev_students = read_scores(previous_path, sheet_name)

    # 建立学号到成绩的映射
    prev_map: dict[str, StudentScore] = {s.student_id: s for s in prev_students}

    matched = 0
    for s in students:
        if s.student_id in prev_map:
            s.previous_score = prev_map[s.student_id].score
            matched += 1

    print(f"   成功匹配 {matched}/{len(students)} 名学生的历史成绩")


def compute_ranks(students: list[StudentScore]) -> None:
    """按成绩从高到低排名。"""
    sorted_students = sorted(students, key=lambda s: s.score, reverse=True)
    for rank, s in enumerate(sorted_students, start=1):
        s.rank = rank


def compute_previous_ranks(students: list[StudentScore]) -> None:
    """对有上次成绩的学生，计算上次排名。"""
    prev_students = [s for s in students if s.previous_score is not None]
    sorted_prev = sorted(prev_students, key=lambda s: s.previous_score, reverse=True)
    for rank, s in enumerate(sorted_prev, start=1):
        s.previous_rank = rank


def analyze(students: list[StudentScore], full_score: float) -> dict:
    """
    执行成绩分析，返回统计结果字典。
    """
    scores = [s.score for s in students]
    n = len(scores)
    if n == 0:
        raise ValueError("没有有效的成绩数据可供分析")

    print("📊 正在计算统计数据...")

    result: dict = {}
    result["total_students"] = n
    result["full_score"] = full_score

    # 基本统计
    result["mean"] = round(statistics.mean(scores), 2)
    result["median"] = round(statistics.median(scores), 2)
    result["max"] = max(scores)
    result["min"] = min(scores)
    result["stdev"] = round(statistics.stdev(scores), 2) if n >= 2 else 0.0

    # 及格率 & 优秀率
    pass_count = sum(1 for s in scores if s >= PASS_LINE)
    excellence_count = sum(1 for s in scores if s >= EXCELLENCE_LINE)
    result["pass_rate"] = round(pass_count / n * 100, 1)
    result["excellence_rate"] = round(excellence_count / n * 100, 1)
    result["pass_count"] = pass_count
    result["excellence_count"] = excellence_count

    # 分数段统计
    segments: list[dict] = []
    for low, high, label in SCORE_SEGMENTS:
        count = sum(1 for s in scores if low <= s < high)
        # 最高分包含等于的情况
        if high == 100:
            count = sum(1 for s in scores if low <= s <= high)
        pct = round(count / n * 100, 1)
        segments.append({"label": label, "count": count, "percentage": pct})
    result["segments"] = segments

    print(f"   平均分: {result['mean']}, 中位数: {result['median']}, 标准差: {result['stdev']}")
    print(f"   及格率: {result['pass_rate']}%, 优秀率: {result['excellence_rate']}%")

    return result


def compute_progress(students: list[StudentScore]) -> list[dict]:
    """
    计算进退步情况，返回按进步幅度排序的列表。
    """
    progress_list: list[dict] = []
    for s in students:
        if s.previous_score is not None:
            diff = round(s.score - s.previous_score, 2)
            rank_diff = s.previous_rank - s.rank  # 正值=进步，负值=退步
            progress_list.append({
                "学号": s.student_id,
                "姓名": s.name,
                "本次成绩": s.score,
                "上次成绩": s.previous_score,
                "分数变化": diff,
                "本次排名": s.rank,
                "上次排名": s.previous_rank,
                "排名变化": rank_diff,
            })

    # 按排名变化从大到小排序
    progress_list.sort(key=lambda x: x["排名变化"], reverse=True)
    return progress_list


def generate_report(
    stats: dict,
    students: list[StudentScore],
    exam_name: str,
    has_previous: bool,
    progress_list: list[dict] | None = None,
) -> str:
    """
    生成 Markdown 格式的成绩分析报告。
    """
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines: list[str] = []

    # ── frontmatter ──
    lines.append("---")
    lines.append("tags:")
    lines.append("  - 成绩分析")
    lines.append(f"考试名称: \"{exam_name}\"")
    lines.append(f"分析日期: {now}")
    lines.append(f"参考人数: {stats['total_students']}")
    lines.append("---")
    lines.append("")

    # ── 标题 ──
    lines.append(f"# {exam_name} 成绩分析报告")
    lines.append("")
    lines.append(f"> 📅 分析时间: {now} | 参考人数: {stats['total_students']} | 满分: {stats['full_score']}")
    lines.append("")

    # ── 总体统计 ──
    lines.append("## 📊 总体统计")
    lines.append("")
    lines.append("| 指标 | 数值 |")
    lines.append("| ---- | ---- |")
    lines.append(f"| 平均分 | {stats['mean']} |")
    lines.append(f"| 中位数 | {stats['median']} |")
    lines.append(f"| 最高分 | {stats['max']} |")
    lines.append(f"| 最低分 | {stats['min']} |")
    lines.append(f"| 标准差 | {stats['stdev']} |")
    lines.append(f"| 及格人数 | {stats['pass_count']} |")
    lines.append(f"| 及格率 | {stats['pass_rate']}% |")
    lines.append(f"| 优秀人数 | {stats['excellence_count']} |")
    lines.append(f"| 优秀率 | {stats['excellence_rate']}% |")
    lines.append("")

    # ── 分数段分布 ──
    lines.append("## 📈 分数段分布")
    lines.append("")
    lines.append("| 分数段 | 人数 | 占比 |")
    lines.append("| ------ | ---- | ---- |")
    for seg in stats["segments"]:
        bar = "█" * int(seg["percentage"] / 5)  # 简单文本柱状图
        lines.append(f"| {seg['label']} | {seg['count']} | {seg['percentage']}% {bar} |")
    lines.append("")

    # ── 成绩排名 ──
    lines.append("## 🏆 成绩排名（前 10 名）")
    lines.append("")
    sorted_students = sorted(students, key=lambda s: s.score, reverse=True)
    lines.append("| 排名 | 学号 | 姓名 | 成绩 |")
    lines.append("| ---- | ---- | ---- | ---- |")
    for s in sorted_students[:10]:
        lines.append(f"| {s.rank} | {s.student_id} | {s.name} | {s.score} |")
    lines.append("")

    # ── 后 5 名（关注名单）──
    lines.append("## ⚠️ 重点关注（后 5 名）")
    lines.append("")
    lines.append("| 排名 | 学号 | 姓名 | 成绩 |")
    lines.append("| ---- | ---- | ---- | ---- |")
    for s in sorted_students[-5:]:
        lines.append(f"| {s.rank} | {s.student_id} | {s.name} | {s.score} |")
    lines.append("")

    # ── 进退步分析 ──
    if has_previous and progress_list:
        lines.append("## 📉 进退步分析")
        lines.append("")

        # 进步最大
        progress_top = [p for p in progress_list if p["排名变化"] > 0][:5]
        if progress_top:
            lines.append("### 🚀 进步最大")
            lines.append("")
            lines.append("| 学号 | 姓名 | 本次成绩 | 上次成绩 | 分数变化 | 本次排名 | 上次排名 | 排名变化 |")
            lines.append("| ---- | ---- | -------- | -------- | -------- | -------- | -------- | -------- |")
            for p in progress_top:
                lines.append(
                    f"| {p['学号']} | {p['姓名']} | {p['本次成绩']} | "
                    f"{p['上次成绩']} | +{p['分数变化']} | {p['本次排名']} | "
                    f"{p['上次排名']} | +{p['排名变化']} |"
                )
            lines.append("")

        # 退步最大
        regress_top = [p for p in progress_list if p["排名变化"] < 0]
        regress_top_sorted = sorted(regress_top, key=lambda x: x["排名变化"])[:5]
        if regress_top_sorted:
            lines.append("### 📉 退步最大")
            lines.append("")
            lines.append("| 学号 | 姓名 | 本次成绩 | 上次成绩 | 分数变化 | 本次排名 | 上次排名 | 排名变化 |")
            lines.append("| ---- | ---- | -------- | -------- | -------- | -------- | -------- | -------- |")
            for p in regress_top_sorted:
                lines.append(
                    f"| {p['学号']} | {p['姓名']} | {p['本次成绩']} | "
                    f"{p['上次成绩']} | {p['分数变化']} | {p['本次排名']} | "
                    f"{p['上次排名']} | {p['排名变化']} |"
                )
            lines.append("")

    # ── 分析与建议 ──
    lines.append("## 💡 分析与建议")
    lines.append("")
    lines.append("> 请根据以上数据填写教学反思和改进措施。")
    lines.append("")
    lines.append("### 整体评价")
    lines.append("")
    lines.append("- ")
    lines.append("")
    lines.append("### 改进措施")
    lines.append("")
    lines.append("- ")
    lines.append("")

    return "\n".join(lines)


def main() -> None:
    """主入口函数。"""
    parser = build_arg_parser()
    args = parser.parse_args()

    try:
        # 验证参数
        validate_path(args.vault, "Vault 目录", expect_dir=True)
        validate_path(args.source, "成绩文件")
        if args.previous:
            validate_path(args.previous, "上次成绩文件")

        # 读取成绩
        students = read_scores(args.source, args.sheet)
        if not students:
            print("❌ 错误: 成绩文件中没有有效数据", file=sys.stderr)
            sys.exit(1)

        # 排名
        compute_ranks(students)

        # 进退步分析
        has_previous = False
        progress_list: list[dict] | None = None
        if args.previous:
            load_previous_scores(args.previous, args.previous_sheet, students)
            has_previous = True
            compute_previous_ranks(students)
            progress_list = compute_progress(students)
            print(f"📊 进退步分析: 共 {len(progress_list)} 名学生可对比")

        # 统计分析
        stats = analyze(students, args.full_score)

        # 生成报告
        print("📝 正在生成分析报告...")
        report = generate_report(stats, students, args.exam_name, has_previous, progress_list)

        # 输出
        if args.dry_run:
            print("\n" + "=" * 60)
            print("☁️  [DRY-RUN] 报告预览:")
            print("=" * 60)
            print(report)
        else:
            output_dir = os.path.join(args.vault, OUTPUT_SUBDIR)
            os.makedirs(output_dir, exist_ok=True)
            # 文件名: 考试名称_日期.md
            date_str = datetime.now().strftime("%Y%m%d")
            safe_exam = args.exam_name.replace("/", "_").replace("\\", "_")
            filename = f"{safe_exam}_{date_str}.md"
            filepath = os.path.join(output_dir, filename)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(report)
            print(f"\n🎉 报告已生成: {filepath}")

    except (FileNotFoundError, ValueError) as e:
        print(f"\n❌ 错误: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ 未预期的错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
