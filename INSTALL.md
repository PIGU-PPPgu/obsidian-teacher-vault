# 安装指南

## 前置要求

- [Obsidian](https://obsidian.md/) v1.0+（桌面版）
- Python 3.8+（可选，用于辅助脚本）
- Git（可选，用于克隆和更新）

## 安装方式

### 方式一：作为新 Vault 使用（推荐新手）

这是最简单的方式，直接把这个仓库当作你的 Obsidian Vault。

1. **下载仓库**

   ```bash
   git clone https://github.com/PIGU-PPPgu/obsidian-teacher-vault.git
   cd obsidian-teacher-vault
   ```

   或者直接下载 ZIP 文件并解压。

2. **用 Obsidian 打开**

   - 打开 Obsidian
   - 点击「打开仓库」（Open Vault）
   - 选择刚才下载的 `obsidian-teacher-vault` 文件夹
   - 点击「打开」

3. **安装社区插件**

   Obsidian 可能会提示"安全模式"，点击「信任仓库并启用插件」。

   然后手动安装以下插件：

   - 设置 → 第三方插件 → 关闭安全模式
   - 浏览 → 搜索并安装：
     - **Templater**（必需）
     - **Dataview**（必需）
     - Calendar（推荐）
     - Periodic Notes（推荐）

4. **配置 Templater**

   设置 → Templater：
   - Template folder location: `.obsidian/templates`
   - 勾选 "Trigger Templater on new file creation"

5. **启用 CSS 主题**

   设置 → 外观 → CSS 代码片段：
   - 找到 `teacher-custom`
   - 点击启用

6. **开始使用！**

   打开 `MOC/首页.md` 作为你的起始页面。

### 方式二：合并到现有 Vault

如果你已经有一个 Obsidian Vault，想把模板集成进去：

1. 下载本仓库
2. 复制模板文件：

   ```bash
   # 复制所有模板到你的 vault 的模板文件夹
   cp .obsidian/templates/tp-*.md /你的Vault路径/.obsidian/templates/
   ```

3. 复制 CSS 主题：

   ```bash
   mkdir -p /你的Vault路径/.obsidian/css/snippets/
   cp .obsidian/css/snippets/teacher-custom.css /你的Vault路径/.obsidian/css/snippets/
   ```

4. 复制目录结构（可选）：

   ```bash
   # 复制空文件夹结构
   cp -r 00-Daily 01-班级管理 02-教学 03-自媒体 04-项目 05-个人 06-知识库 07-会议记录 08-资源收藏 09-归档 10-模板 MOC /你的Vault路径/
   ```

5. 在 Obsidian 中启用 CSS 代码片段

### 方式三：只用模板

如果你只想用几个模板，不需要整个仓库：

1. 下载单个模板文件
2. 放到你的 Obsidian vault 的任意文件夹
3. 在 Templater 设置中指定模板文件夹路径

## 辅助脚本安装

```bash
# 安装依赖
pip install openpyxl

# 测试运行
python scripts/import_students.py --help
python scripts/grade_analyzer.py --help
python scripts/export_weekly.py --help
```

## 自定义

### 修改主题颜色

编辑 `.obsidian/css/snippets/teacher-custom.css`，修改顶部变量：

```css
:root {
    --teacher-bg: #fafafa;        /* 背景色 */
    --teacher-card: #ffffff;       /* 卡片色 */
    --teacher-accent: #4a90d9;     /* 强调色 */
    --teacher-text: #2c3e50;       /* 文字色 */
}
```

### 修改模板

所有模板文件名以 `tp-` 开头，直接编辑 `.obsidian/templates/` 下的对应文件即可。

### 添加新模板

1. 在 `.obsidian/templates/` 下创建新文件
2. 文件名以 `tp-` 开头
3. 包含 YAML frontmatter
4. 使用 Templater 语法

## 常见问题

### Q: Templater 语法不生效？

检查 Templater 设置中的 "Template folder location" 是否指向了 `.obsidian/templates`。

### Q: Dataview 查询显示错误？

确保 Dataview 插件已安装并启用，并且在设置中开启了 "Enable JavaScript Queries"。

### Q: CSS 主题不显示？

1. 确认 `teacher-custom.css` 在 `.obsidian/css/snippets/` 目录下
2. 在 Obsidian 设置 → 外观 → CSS 代码片段中启用它
3. 重启 Obsidian

### Q: 中文显示乱码？

确保所有 .md 文件使用 UTF-8 编码保存。Obsidian 默认使用 UTF-8，一般不会出现这个问题。

## 更新

```bash
cd obsidian-teacher-vault
git pull
```

> ⚠️ 注意：如果你修改了模板文件，`git pull` 可能会产生冲突。建议先备份你的修改，或者 fork 本仓库后在自己的 fork 上修改。
