#!/usr/bin/env python3
"""
import_students.py - 从 Excel 名单批量生成 Obsidian 学生档案笔记

使用说明:
    本脚本读取 Excel (.xlsx) 学生名单文件，为每行数据生成一个符合 Obsidian
    "tp-学生档案" 模板格式的 Markdown 笔记文件。

    Excel 文件预期列名（第一行为表头）:
        - 学号 (必填)
        - 姓名 (必填)
        - 性别 (可选)
        - 出生日期 (可选，格式 YYYY-MM-DD)
        - 联系电话 (可选)
        - 家长姓名 (可选)
        - 家长电话 (可选)
        - 备注 (可选)

    缺少的可选列将使用默认值 "未填写"。

依赖:
    - Python 3.8+
    - openpyxl  (pip install openpyxl)

示例用法:
    # 基本用法
    python import_students.py --vault /path/to/vault --source students.xlsx

    # 指定工作表
    python import_students.py --vault /path/to/vault --source students.xlsx --sheet "高一3班"

    # 干运行（只预览，不写文件）
    python import_students.py --vault /path/to/vault --source students.xlsx --dry-run

    # 指定模板名称（默认 tp-学生档案）
    python import_students.py --vault /path/to/vault --source students.xlsx --template "tp-自定义模板"
"""

import argparse
import os
import sys
from datetime import datetime

try:
    import openpyxl
except ImportError:
    print("错误: 需要安装 openpyxl 库。请运行: pip install openpyxl")
    sys.exit(1)


# ──────────────────────────── 常量 ────────────────────────────

# 必填列
REQUIRED_COLUMNS = ["学号", "姓名"]

# 可选列及其默认值
OPTIONAL_COLUMNS = {
    "性别": "未填写",
    "出生日期": "未填写",
    "联系电话": "未填写",
    "家长姓名": "未填写",
    "家长电话": "未填写",
    "备注": "",
}

# 所有列（按顺序）
ALL_COLUMNS = REQUIRED_COLUMNS + list(OPTIONAL_COLUMNS.keys())

# 输出子目录（相对于 vault 根目录）
OUTPUT_SUBDIR = os.path.join("01-班级管理", "学生档案")

# 默认模板名
DEFAULT_TEMPLATE = "tp-学生档案"


# ──────────────────────────── 函数 ────────────────────────────


def build_arg_parser() -> argparse.ArgumentParser:
    """构建命令行参数解析器。"""
    parser = argparse.ArgumentParser(
        description="从 Excel 名单批量生成 Obsidian 学生档案笔记",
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
        help="Excel (.xlsx) 学生名单文件路径",
    )
    parser.add_argument(
        "--sheet",
        default=None,
        help="要读取的工作表名称（默认读取第一个工作表）",
    )
    parser.add_argument(
        "--template",
        default=DEFAULT_TEMPLATE,
        help=f"Obsidian 模板名称（默认: {DEFAULT_TEMPLATE}）",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="干运行模式：只预览将生成的文件，不实际写入",
    )
    return parser


def validate_vault(vault_path: str) -> None:
    """验证 vault 路径是否有效。"""
    if not os.path.isdir(vault_path):
        raise FileNotFoundError(f"Vault 目录不存在: {vault_path}")


def validate_source(source_path: str) -> None:
    """验证 Excel 源文件是否有效。"""
    if not os.path.isfile(source_path):
        raise FileNotFoundError(f"Excel 文件不存在: {source_path}")
    if not source_path.lower().endswith(".xlsx"):
        raise ValueError(f"文件格式不正确，期望 .xlsx 文件: {source_path}")


def read_workbook(source_path: str, sheet_name: str | None) -> openpyxl.Workbook:
    """读取 Excel 工作簿并返回指定工作表。"""
    print(f"📖 正在读取 Excel 文件: {source_path}")
    try:
        wb = openpyxl.load_workbook(source_path, read_only=True, data_only=True)
    except Exception as e:
        raise ValueError(f"无法读取 Excel 文件: {e}")

    if sheet_name:
        if sheet_name not in wb.sheetnames:
            available = ", ".join(wb.sheetnames)
            raise ValueError(
                f"工作表 '{sheet_name}' 不存在。可用工作表: {available}"
            )
        ws = wb[sheet_name]
        print(f"   使用工作表: {sheet_name}")
    else:
        ws = wb.active
        print(f"   使用默认工作表: {ws.title}")

    return ws


def parse_headers(ws) -> dict[str, int]:
    """
    解析表头行，返回 {列名: 列索引} 的映射。
    第一行为表头。
    """
    header_row = next(ws.iter_rows(min_row=1, max_row=1, values_only=True))
    col_map: dict[str, int] = {}
    for idx, val in enumerate(header_row):
        if val is not None:
            col = str(val).strip()
            col_map[col] = idx

    # 检查必填列
    missing = [c for c in REQUIRED_COLUMNS if c not in col_map]
    if missing:
        raise ValueError(f"Excel 文件缺少必填列: {', '.join(missing)}")

    return col_map


def generate_note_content(
    student: dict[str, str],
    template_name: str,
) -> str:
    """
    根据学生数据生成 Obsidian 笔记内容（Markdown）。
    使用 tp-学生档案 的 frontmatter 格式。
    """
    now = datetime.now().strftime("%Y-%m-%d")
    lines: list[str] = []

    # ── frontmatter ──
    lines.append("---")
    lines.append(f"template: {template_name}")
    lines.append(f"创建日期: {now}")
    lines.append(f"学号: \"{student['学号']}\"")
    lines.append(f"姓名: \"{student['姓名']}\"")
    lines.append(f"性别: \"{student['性别']}\"")
    lines.append(f"出生日期: \"{student['出生日期']}\"")
    lines.append(f"联系电话: \"{student['联系电话']}\"")
    lines.append(f"家长姓名: \"{student['家长姓名']}\"")
    lines.append(f"家长电话: \"{student['家长电话']}\"")
    lines.append("tags:")
    lines.append("  - 学生档案")
    lines.append("---")
    lines.append("")

    # ── 正文 ──
    lines.append(f"# {student['姓名']}")
    lines.append("")
    lines.append("## 基本信息")
    lines.append("")
    lines.append(f"| 项目 | 内容 |")
    lines.append(f"| ---- | ---- |")
    lines.append(f"| 学号 | {student['学号']} |")
    lines.append(f"| 姓名 | {student['姓名']} |")
    lines.append(f"| 性别 | {student['性别']} |")
    lines.append(f"| 出生日期 | {student['出生日期']} |")
    lines.append(f"| 联系电话 | {student['联系电话']} |")
    lines.append(f"| 家长姓名 | {student['家长姓名']} |")
    lines.append(f"| 家长电话 | {student['家长电话']} |")
    lines.append("")

    # 备注（仅非空时显示）
    remark = student.get("备注", "")
    if remark.strip():
        lines.append("## 备注")
        lines.append("")
        lines.append(remark.strip())
        lines.append("")

    # 预留章节
    lines.append("## 成绩记录")
    lines.append("")
    lines.append("> 此处由成绩分析脚本自动填充或手动记录。")
    lines.append("")
    lines.append("## 日常表现")
    lines.append("")
    lines.append("> 记录学生日常课堂表现、作业完成情况等。")
    lines.append("")

    return "\n".join(lines)


def process_students(
    ws,
    col_map: dict[str, int],
    vault_path: str,
    template_name: str,
    dry_run: bool,
) -> int:
    """
    遍历工作表数据行，为每个学生生成笔记。
    返回成功生成的数量。
    """
    output_dir = os.path.join(vault_path, OUTPUT_SUBDIR)

    if not dry_run:
        os.makedirs(output_dir, exist_ok=True)
        print(f"📁 输出目录: {output_dir}")
    else:
        print(f"☁️  [DRY-RUN] 输出目录: {output_dir}")

    count = 0
    row_num = 0
    for row in ws.iter_rows(min_row=2, values_only=True):  # 跳过表头
        row_num += 1

        # 跳过完全空行
        if all(cell is None for cell in row):
            continue

        # 提取学生数据
        student: dict[str, str] = {}
        for col_name in ALL_COLUMNS:
            if col_name in col_map:
                val = row[col_map[col_name]]
                student[col_name] = str(val).strip() if val is not None else ""
            else:
                student[col_name] = OPTIONAL_COLUMNS.get(col_name, "")

        # 必填字段检查
        if not student["学号"] or not student["姓名"]:
            print(f"   ⚠️  第 {row_num + 1} 行缺少学号或姓名，已跳过")
            continue

        # 生成文件名（学号_姓名.md）
        safe_name = student["姓名"].replace("/", "_").replace("\\", "_")
        safe_id = student["学号"].replace("/", "_").replace("\\", "_")
        filename = f"{safe_id}_{safe_name}.md"
        filepath = os.path.join(output_dir, filename)

        # 生成内容
        content = generate_note_content(student, template_name)

        if dry_run:
            print(f"   [DRY-RUN] 将生成: {filename}")
            print(f"             学号={student['学号']}, 姓名={student['姓名']}, 性别={student['性别']}")
        else:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"   ✅ 已生成: {filename}")

        count += 1

    return count


def main() -> None:
    """主入口函数。"""
    parser = build_arg_parser()
    args = parser.parse_args()

    try:
        # 验证参数
        validate_vault(args.vault)
        validate_source(args.source)

        # 读取 Excel
        ws = read_workbook(args.source, args.sheet)

        # 解析表头
        print("📋 正在解析表头...")
        col_map = parse_headers(ws)
        found_cols = ", ".join(col_map.keys())
        print(f"   找到列: {found_cols}")

        # 处理学生数据
        print("📝 正在生成学生档案...")
        count = process_students(
            ws, col_map, args.vault, args.template, args.dry_run
        )

        # 结果汇总
        if args.dry_run:
            print(f"\n☁️  [DRY-RUN] 共预览 {count} 个学生档案（未实际写入文件）")
        else:
            print(f"\n🎉 完成！共生成 {count} 个学生档案笔记")

    except (FileNotFoundError, ValueError) as e:
        print(f"\n❌ 错误: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ 未预期的错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
