# 📚 Obsidian Teacher Vault

> 中国教师的 Obsidian 模板库 — 拎包入住，专注教学

一套精心设计的 Obsidian 模板和工具集，专门为中国的班主任和学科教师打造。

不是泛化的"第二大脑"，而是围绕教师真实工作流：备课、班级管理、家校沟通、成绩分析、自媒体运营。

## ✨ 特性

- 🎯 **22 个专业模板** — 涵盖日常、班级管理、家校沟通、教学、自媒体、个人六大类
- 🔄 **Templater 自动化** — 日期自动填充、弹窗交互、批量生成
- 📊 **Dataview 智能查询** — 自动汇总成绩、出勤、沟通记录
- 🎨 **教师专用 CSS 主题** — 柔和配色、表格美化、打印优化
- 🐍 **Python 辅助脚本** — 从 Excel 批量导入学生、自动生成成绩分析报告
- 📱 **示例文档** — 每个模板都有填写好的示例供参考
- 🤖 **AI 增强场景** — 与 [class-teacher-skills](https://github.com/PIGU-PPPgu/class-teacher-skills) 打通

## 📦 快速开始

### 方式一：直接下载（推荐新手）

```bash
# 下载最新版本
git clone https://github.com/PIGU-PPPgu/obsidian-teacher-vault.git
# 或者下载 ZIP 解压
```

### 方式二：合并到现有 Vault

1. 下载本项目
2. 将 `.obsidian/templates/` 下的 `tp-*.md` 文件复制到你的 vault 的模板文件夹
3. 将 `.obsidian/css/snippets/teacher-custom.css` 复制到你的 vault 的 `.obsidian/css/snippets/`
4. 在 Obsidian 设置中启用该 CSS 代码片段

### 方式三：作为新 Vault 使用

1. `git clone` 到本地
2. 打开 Obsidian → 打开仓库 → 选择 `obsidian-teacher-vault` 文件夹
3. 安装推荐插件（见下方）

## 🔌 推荐插件

打开 Obsidian 后，安装以下社区插件以获得最佳体验：

| 插件 | 用途 | 必需 |
|------|------|:----:|
| [Templater](https://github.com/SilentVoid13/Templater) | 模板引擎，驱动所有模板 | ✅ |
| [Dataview](https://github.com/blacksmithgu/obsidian-dataview) | 数据查询，自动汇总 | ✅ |
| Calendar | 日历视图 | 推荐 |
| Periodic Notes | 周期性笔记（日/周/月） | 推荐 |
| Tag Wrangler | 标签管理 | 可选 |
| Checklist | 任务汇总 | 可选 |

### 插件配置

**Templater 设置：**
- Template folder location: `.obsidian/templates`
- Trigger Templater on new file creation: `开启`
- Templater 的日期格式: `YYYY-MM-DD`

**Dataview 设置：**
- Enable JavaScript Queries: `开启`
- Enable Inline Queries: `开启`

## 📂 目录结构

```
obsidian-teacher-vault/
├── .obsidian/
│   ├── css/snippets/teacher-custom.css  # 教师主题 CSS
│   └── templates/                       # 22 个模板文件
├── 00-Daily/                # 每日笔记
├── 01-班级管理/
│   ├── 学生档案/            # 每人一个 .md
│   ├── 家校沟通/
│   ├── 班务记录/
│   ├── 成绩分析/
│   └── 积分管理/
├── 02-教学/
│   ├── 教案/
│   ├── 课题研究/
│   ├── 听课记录/
│   ├── 比赛/
│   └── 评语/
├── 03-自媒体/
│   ├── 公众号/
│   ├── 小红书/
│   ├── 选题库/
│   └── 素材库/
├── 04-项目/
├── 05-个人/
├── 06-知识库/
├── 07-会议记录/
├── 08-资源收藏/
├── 09-归档/
├── 10-模板/                 # 可视化模板索引（可选）
├── MOC/                     # 导航页
├── scripts/                 # Python 辅助脚本
│   ├── import_students.py   # 从 Excel 批量生成学生档案
│   ├── grade_analyzer.py    # 自动生成成绩分析报告
│   └── export_weekly.py     # 导出周报
└── examples/                # 示例文档
```

## 📋 模板清单

### 📅 日常（3 个）

| 模板 | 文件 | 说明 |
|------|------|------|
| 每日笔记 | `tp-每日笔记.md` | 三件事聚焦、任务四象限、时段笔记、晚间复盘 |
| 每周复盘 | `tp-每周复盘.md` | 目标达成率、习惯追踪、四象限分析、下周计划 |
| 每月总结 | `tp-每月总结.md` | OKR 进度、数据仪表盘、十大成就、下月规划 |

### 🏫 班级管理（5 个）

| 模板 | 文件 | 说明 |
|------|------|------|
| 学生档案 | `tp-学生档案.md` | 基本信息、家庭、成绩、行为、沟通、成长轨迹 |
| 成绩分析报告 | `tp-成绩分析报告.md` | 考试概况、分数段、进退步、教学建议 |
| 座位编排方案 | `tp-座位编排方案.md` | 编排原则、座位图、分组、轮换记录 |
| 积分记录 | `tp-积分记录.md` | 积分规则、汇总表、加减分明细、排行榜 |
| 班级日志 | `tp-班级日志.md` | 出勤、纪律、卫生、作业、突发事件 |

### 👨‍👩‍👧 家校沟通（5 个）

| 模板 | 文件 | 说明 |
|------|------|------|
| 家长群通知 | `tp-家长群通知.md` | 弹窗选择类型（放假/活动/安全/缴费） |
| 一对一沟通 | `tp-一对一家长沟通.md` | 自动关联学生档案和成绩 |
| 家访记录 | `tp-家访记录.md` | 家庭情况、过程记录、后续计划 |
| 家长会策划 | `tp-家长会策划.md` | 议程、数据准备、发言提纲 |
| 沟通台账 | `tp-沟通台账.md` | Dataview 自动汇总本月沟通记录 |

### 📝 教学（3 个）

| 模板 | 文件 | 说明 |
|------|------|------|
| 教案 | `tp-教案.md` | 三维目标、教学过程、板书、反思 |
| 课题申报书 | `tp-课题申报书.md` | 完整的课题申报结构 |
| 班会策划 | `tp-班会策划.md` | 主题、目标、流程、互动环节 |

### 📱 自媒体（2 个）

| 模板 | 文件 | 说明 |
|------|------|------|
| 公众号文章 | `tp-公众号文章.md` | 定位、大纲、正文、标题备选、CTA |
| 小红书笔记 | `tp-小红书笔记.md` | emoji 标题、文案、标签、配图规划 |

### 📚 其他（4 个）

| 模板 | 文件 | 说明 |
|------|------|------|
| 活动方案 | `tp-活动方案.md` | 目的、流程、物资、安全预案、预算 |
| 会议记录 | `tp-会议记录.md` | 弹窗选择类型、议题、决议、待办 |
| 项目记录 | `tp-项目记录.md` | 目标、里程碑、技术笔记 |
| 读书笔记 | `tp-读书笔记.md` | 核心观点、摘录、思考、行动清单 |

## 🐍 脚本使用

### 批量导入学生

```bash
# 从 Excel 名单生成学生档案
python scripts/import_students.py --vault /path/to/vault --source 学生名单.xlsx

# 预览模式（不实际写入）
python scripts/import_students.py --vault /path/to/vault --source 名单.xlsx --dry-run
```

### 成绩分析

```bash
# 基本分析
python scripts/grade_analyzer.py --vault /path/to/vault --source 成绩.xlsx --exam-name "期中考试"

# 对比上次成绩
python scripts/grade_analyzer.py --vault /path/to/vault --source 成绩.xlsx --previous 上次成绩.xlsx --exam-name "期末考试"
```

### 导出周报

```bash
# 本周周报
python scripts/export_weekly.py --vault /path/to/vault

# 指定周次
python scripts/export_weekly.py --vault /path/to/vault --week 20
```

## 🤖 AI 增强场景

本模板库与 [class-teacher-skills](https://github.com/PIGU-PPPgu/class-teacher-skills) 深度打通。每个模板底部标注了对应的 AI 场景编号，使用 [Hermes Agent](https://github.com/NousResearch/hermes-agent) 加载 skill 后可以自动生成内容。

示例：
```
在学生档案模板中标注：
🤖 AI 场景：21-key-student-tracking, 29-key-student-observation-card
→ 用 Hermes 加载 class-assistant skill 后可直接生成学生观察卡
```

## 🎨 CSS 主题

内置 `teacher-custom.css` 提供：

- 🎯 柔和配色（浅灰背景、白卡片、蓝强调）
- 📊 表格美化（圆角、隔行变色、悬停高亮）
- 💊 标签药丸样式（按类型着色）
- ✅ 任务列表（勾选后变淡 + 删除线）
- 📢 Callout 样式（info/tip/warning/example）
- 🖨️ 打印优化（隐藏侧栏、调整字号）
- 🗺️ MOC 卡片样式

## 🤝 贡献

欢迎贡献！请参考以下方式：

1. **报告问题** — 提 Issue 描述你的需求或 bug
2. **提交模板** — Fork → 新建模板 → PR
3. **改进文档** — 修正错误、补充说明

### 模板规范

- 文件名以 `tp-` 开头
- 包含 YAML frontmatter（tags、date 等）
- 使用 Templater 语法实现自动化
- 底部标注 AI 增强场景（如有）
- 附带注释说明使用方法

## 📄 许可证

MIT License — 自由使用、修改、分发。

## 🔗 相关项目

- [class-teacher-skills](https://github.com/PIGU-PPPgu/class-teacher-skills) — 班主任 AI 技能仓库（43 个场景）
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — AI 助手框架

---

⭐ 如果这个项目对你有帮助，欢迎 Star！
