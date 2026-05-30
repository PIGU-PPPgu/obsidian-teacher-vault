#!/usr/bin/env python3
"""
export_weekly.py - 从 Obsidian 班级日志汇总生成周报

使用说明:
    本脚本扫描 Obsidian vault 中的班级日志文件，提取指定周次的内容，
    汇总每日待办完成情况，生成周报 Markdown 文件。

    班级日志预期格式（存放在 vault/01-班级管理/班级日志/ 目录下）:
        - 文件名: YYYY-MM-DD.md（如 2024-03-11.md）
        - 文件内容使用 Markdown 格式，可包含:
            - 日期 frontmatter
            - 待办事项 (- [ ] / - [x] 格式)
            - 自由文本记录

    周次计算说明:
        - 默认使用 ISO 周次（周一至周日）
        - 可通过 --week 参数指定具体周次（1-53）
        - 可通过 --start-date / --end-date 指定自定义日期范围
        - 可通过 --year 指定年份（默认当前年份）

依赖:
    - Python 3.8+（纯标准库，无需 openpyxl）

示例用法:
    # 本周周报
    python export_weekly.py --vault /path/to/vault

    # 指定第 10 周周报
    python export_weekly.py --vault /path/to/vault --week 10

    # 指定年份
    python export_weekly.py --vault /path/to/vault --week 10 --year 2024

    # 指定日期范围
    python export_weekly.py --vault /path/to/vault --start-date 2024-03-11 --end-date 2024-03-15

    # 干运行
    python export_weekly.py --vault /path/to/vault --week 10 --dry-run

    # 自定义日志目录
    python export_weekly.py --vault /path/to/vault --log-dir "02-教学记录/每日日志"
"""

import argparse
import os
import re
import sys
from datetime import date, datetime, timedelta

# 不需要 openpyxl，本脚本仅处理 Markdown 文件


# ──────────────────────────── 常量 ────────────────────────────

# 默认日志目录（相对于 vault 根目录）
DEFAULT_LOG_DIR = os.path.join("01-班级管理", "班级日志")

# 默认输出目录
DEFAULT_OUTPUT_DIR = os.path.join("01-班级管理", "周报")

# 日志文件名正则: YYYY-MM-DD.md
LOG_FILE_PATTERN = re.compile(r"^(\d{4}-\d{2}-\d{2})\.md$")

# 待办正则
TODO_DONE_PATTERN = re.compile(r"^- \[x\]\s*(.*)$", re.MULTILINE)
TODO_UNDONE_PATTERN = re.compile(r"^- \[ \]\s*(.*)$", re.MULTILINE)

# 一周的中文星期名
WEEKDAY_NAMES = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期天"]


# ──────────────────────────── 函数 ────────────────────────────


def build_arg_parser() -> argparse.ArgumentParser:
    """构建命令行参数解析器。"""
    parser = argparse.ArgumentParser(
        description="从 Obsidian 班级日志汇总生成周报",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--vault",
        required=True,
        help="Obsidian vault 的根目录路径",
    )
    parser.add_argument(
        "--week",
        type=int,
        default=None,
        help="周次（1-53），默认为当前周",
    )
    parser.add_argument(
        "--year",
        type=int,
        default=None,
        help="年份（默认当前年份）",
    )
    parser.add_argument(
        "--start-date",
        default=None,
        help="自定义开始日期（格式: YYYY-MM-DD）",
    )
    parser.add_argument(
        "--end-date",
        default=None,
        help="自定义结束日期（格式: YYYY-MM-DD）",
    )
    parser.add_argument(
        "--log-dir",
        default=None,
        help=f"日志子目录路径（相对于 vault，默认: {DEFAULT_LOG_DIR}）",
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        help=f"输出子目录路径（相对于 vault，默认: {DEFAULT_OUTPUT_DIR}）",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="干运行模式：只预览周报内容，不写入文件",
    )
    return parser


def iso_week_to_date_range(year: int, week: int) -> tuple[date, date]:
    """
    将 ISO 年份和周次转换为日期范围（周一至周日）。
    """
    # ISO 周的第一天是周一
    jan4 = date(year, 1, 4)
    start_of_week1 = jan4 - timedelta(days=jan4.isoweekday() - 1)
    week_start = start_of_week1 + timedelta(weeks=week - 1)
    week_end = week_start + timedelta(days=6)
    return week_start, week_end


def validate_date(date_str: str, label: str) -> date:
    """解析并验证日期字符串。"""
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError(f"{label}日期格式不正确，请使用 YYYY-MM-DD 格式: {date_str}")


def scan_log_files(log_dir: str) -> dict[str, str]:
    """
    扫描日志目录，返回 {日期字符串: 文件完整路径} 的映射。
    """
    log_map: dict[str, str] = {}

    if not os.path.isdir(log_dir):
        print(f"   ⚠️  日志目录不存在: {log_dir}")
        return log_map

    for filename in os.listdir(log_dir):
        match = LOG_FILE_PATTERN.match(filename)
        if match:
            date_str = match.group(1)
            log_map[date_str] = os.path.join(log_dir, filename)

    return log_map


def extract_log_content(filepath: str) -> dict:
    """
    读取单个日志文件，提取结构化内容。
    返回:
        {
            "raw": 原始内容,
            "done_todos": [已完成的待办],
            "undone_todos": [未完成的待办],
            "body": 去掉 frontmatter 后的正文,
        }
    """
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            raw = f.read()
    except Exception as e:
        print(f"   ⚠️  无法读取文件 {filepath}: {e}")
        return {"raw": "", "done_todos": [], "undone_todos": [], "body": ""}

    # 去掉 frontmatter
    body = raw
    if raw.startswith("---"):
        end = raw.find("---", 3)
        if end != -1:
            body = raw[end + 3:].strip()

    # 提取待办
    done_todos = TODO_DONE_PATTERN.findall(raw)
    undone_todos = TODO_UNDONE_PATTERN.findall(raw)

    return {
        "raw": raw,
        "done_todos": done_todos,
        "undone_todos": undone_todos,
        "body": body,
    }


def collect_week_logs(
    log_map: dict[str, str],
    start_date: date,
    end_date: date,
) -> list[tuple[date, str, dict]]:
    """
    收集指定日期范围内的日志内容。
    返回 [(日期, 文件路径, 提取内容), ...]
    """
    logs: list[tuple[date, str, dict]] = []
    current = start_date

    while current <= end_date:
        date_str = current.strftime("%Y-%m-%d")
        if date_str in log_map:
            filepath = log_map[date_str]
            content = extract_log_content(filepath)
            logs.append((current, filepath, content))
        else:
            # 记录缺失的日志（工作日才警告）
            if current.weekday() < 5:  # 周一至周五
                print(f"   ⚠️  缺少日志: {date_str} ({WEEKDAY_NAMES[current.weekday()]})")
            logs.append((current, "", {"raw": "", "done_todos": [], "undone_todos": [], "body": ""}))

        current += timedelta(days=1)

    return logs


def generate_weekly_report(
    start_date: date,
    end_date: date,
    week_num: int,
    year: int,
    logs: list[tuple[date, str, dict]],
) -> str:
    """
    生成 Markdown 格式的周报。
    """
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines: list[str] = []

    # 统计
    total_done = 0
    total_undone = 0
    total_logs = sum(1 for d, _, c in logs if c["raw"])

    for _, _, content in logs:
        total_done += len(content["done_todos"])
        total_undone += len(content["undone_todos"])

    total_todos = total_done + total_undone
    completion_rate = round(total_done / total_todos * 100, 1) if total_todos > 0 else 0

    # ── frontmatter ──
    lines.append("---")
    lines.append("tags:")
    lines.append("  - 周报")
    lines.append(f"周次: {week_num}")
    lines.append(f"年份: {year}")
    lines.append(f"起始日期: {start_date}")
    lines.append(f"结束日期: {end_date}")
    lines.append(f"生成日期: {now}")
    lines.append("---")
    lines.append("")

    # ── 标题 ──
    lines.append(f"# 第 {week_num} 周班级周报")
    lines.append("")
    lines.append(
        f"> 📅 {start_date} ~ {end_date} | "
        f"日志数: {total_logs}/7 | "
        f"待办完成: {total_done}/{total_todos} ({completion_rate}%)"
    )
    lines.append("")

    # ── 本周概览 ──
    lines.append("## 📋 本周概览")
    lines.append("")
    lines.append("| 指标 | 数值 |")
    lines.append("| ---- | ---- |")
    lines.append(f"| 日志记录天数 | {total_logs} |")
    lines.append(f"| 待办总数 | {total_todos} |")
    lines.append(f"| 已完成 | {total_done} |")
    lines.append(f"| 未完成 | {total_undone} |")
    lines.append(f"| 完成率 | {completion_rate}% |")
    lines.append("")

    # ── 每日详情 ──
    lines.append("## 📝 每日详情")
    lines.append("")

    for log_date, filepath, content in logs:
        day_name = WEEKDAY_NAMES[log_date.weekday()]
        date_str = log_date.strftime("%Y-%m-%d")
        has_content = bool(content["raw"])

        if has_content:
            lines.append(f"### {date_str} {day_name}")
            lines.append("")

            # 待办完成情况
            done = content["done_todos"]
            undone = content["undone_todos"]
            if done or undone:
                lines.append(f"**待办完成: {len(done)}/{len(done) + len(undone)}**")
                lines.append("")
                for t in done:
                    lines.append(f"- [x] {t}")
                for t in undone:
                    lines.append(f"- [ ] {t}")
                lines.append("")

            # 正文摘要（截取前 300 字符）
            body_text = content["body"].strip()
            if body_text:
                # 去掉待办行
                body_lines = []
                for line in body_text.split("\n"):
                    if not re.match(r"^- \[[ x]\]", line):
                        body_lines.append(line)
                clean_body = "\n".join(body_lines).strip()
                if clean_body:
                    # 截取前 5 行非空行
                    preview_lines = [l for l in clean_body.split("\n") if l.strip()][:8]
                    for l in preview_lines:
                        lines.append(l)
                    lines.append("")
        else:
            lines.append(f"### {date_str} {day_name}")
            lines.append("")
            lines.append("*（无日志记录）*")
            lines.append("")

    # ── 未完成事项汇总 ──
    all_undone: list[tuple[str, str]] = []  # (日期, 待办)
    for log_date, _, content in logs:
        for t in content["undone_todos"]:
            all_undone.append((log_date.strftime("%m-%d"), t))

    if all_undone:
        lines.append("## ⚠️ 未完成事项汇总")
        lines.append("")
        lines.append("| 日期 | 待办事项 |")
        lines.append("| ---- | -------- |")
        for d, t in all_undone:
            lines.append(f"| {d} | {t} |")
        lines.append("")

    # ── 本周反思 ──
    lines.append("## 💭 本周反思与总结")
    lines.append("")
    lines.append("### 本周亮点")
    lines.append("")
    lines.append("- ")
    lines.append("")
    lines.append("### 需要改进")
    lines.append("")
    lines.append("- ")
    lines.append("")
    lines.append("### 下周计划")
    lines.append("")
    lines.append("- ")
    lines.append("")

    return "\n".join(lines)


def main() -> None:
    """主入口函数。"""
    parser = build_arg_parser()
    args = parser.parse_args()

    try:
        # ── 验证 vault ──
        if not os.path.isdir(args.vault):
            raise FileNotFoundError(f"Vault 目录不存在: {args.vault}")

        # ── 确定日期范围 ──
        today = date.today()
        year = args.year or today.year

        if args.start_date and args.end_date:
            start_date = validate_date(args.start_date, "开始")
            end_date = validate_date(args.end_date, "结束")
            # 计算周次
            week_num = start_date.isocalendar()[1]
        elif args.week:
            week_num = args.week
            if week_num < 1 or week_num > 53:
                raise ValueError(f"周次必须在 1-53 之间: {week_num}")
            start_date, end_date = iso_week_to_date_range(year, week_num)
        else:
            # 默认当前周
            iso_data = today.isocalendar()
            week_num = iso_data[1]
            year = iso_data[0]
            start_date, end_date = iso_week_to_date_range(year, week_num)

        print(f"📅 周报范围: 第 {week_num} 周 ({start_date} ~ {end_date})")

        # ── 确定日志目录 ──
        log_dir = args.log_dir if args.log_dir else DEFAULT_LOG_DIR
        if not os.path.isabs(log_dir):
            log_dir = os.path.join(args.vault, log_dir)

        print(f"📂 日志目录: {log_dir}")

        # ── 扫描日志文件 ──
        print("🔍 正在扫描日志文件...")
        log_map = scan_log_files(log_dir)
        print(f"   找到 {len(log_map)} 个日志文件")

        if not log_map:
            print("   ⚠️  未找到任何日志文件")

        # ── 收集本周日志 ──
        print("📋 正在收集本周日志...")
        logs = collect_week_logs(log_map, start_date, end_date)

        found_count = sum(1 for _, fp, _ in logs if fp)
        print(f"   找到 {found_count} 天的日志记录")

        # ── 生成周报 ──
        print("📝 正在生成周报...")
        report = generate_weekly_report(start_date, end_date, week_num, year, logs)

        # ── 输出 ──
        if args.dry_run:
            print("\n" + "=" * 60)
            print("☁️  [DRY-RUN] 周报预览:")
            print("=" * 60)
            print(report)
        else:
            output_dir = args.output_dir if args.output_dir else DEFAULT_OUTPUT_DIR
            if not os.path.isabs(output_dir):
                output_dir = os.path.join(args.vault, output_dir)
            os.makedirs(output_dir, exist_ok=True)

            filename = f"周报_W{week_num:02d}_{start_date.strftime('%Y%m%d')}.md"
            filepath = os.path.join(output_dir, filename)

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(report)
            print(f"\n🎉 周报已生成: {filepath}")

    except (FileNotFoundError, ValueError) as e:
        print(f"\n❌ 错误: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ 未预期的错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
