---
type: weekly-review
week: <% tp.date.now("GGGG-[W]WW") %>
start_date: <% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 1)) %>
end_date: <% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 7)) %>
tags:
  - 周复盘
  - weekly-review
---

# 📆 每周复盘 — <% tp.date.now("YYYY年第W周") %>

> **复盘周期**：<% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 1)) %> ~ <% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 7)) %>
> **复盘日期**：<% tp.date.now("YYYY-MM-DD HH:mm") %>

---

## 🎯 本周目标回顾

| # | 目标 | 状态 | 完成度 | 反思 |
|---|------|:----:|:------:|------|
| 1 |  | ⬜ | % |  |
| 2 |  | ⬜ | % |  |
| 3 |  | ⬜ | % |  |

**整体目标达成率：** ⬜ / 3

---

## 📊 本周数据概览

### 📝 笔记与产出

```dataview
TABLE WITHOUT ID
  file.link AS "笔记标题",
  dateformat(file.cday, "MM-dd HH:mm") AS "创建时间",
  length(file.outlinks) AS "关联数",
  file.tags AS "标签"
WHERE file.cday >= date(<% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 1)) %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 7)) %>)
  AND file.path != this.file.path
SORT file.cday DESC
```

### ✅ 任务完成统计

```dataview
TABLE WITHOUT ID
  length(filter(file.tasks, (t) => t.completed)) AS "已完成",
  length(filter(file.tasks, (t) => !t.completed)) AS "未完成",
  length(file.tasks) AS "总计",
  round(length(filter(file.tasks, (t) => t.completed)) / length(file.tasks) * 100, 1) + "%" AS "完成率"
WHERE file.cday >= date(<% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 1)) %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 7)) %>)
  AND length(file.tasks) > 0
```

### 📅 每日笔记一览

```dataview
LIST
WHERE contains(file.tags, "#daily")
  AND file.cday >= date(<% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 1)) %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 7)) %>)
SORT file.cday ASC
```

---

## 🏆 本周成就

### ✨ 最大收获
-

### 💡 最有价值的想法
-

### 🎓 学到的教训
-

---

## 📈 习惯追踪

| 习惯 | 周一 | 周二 | 周三 | 周四 | 周五 | 周六 | 周日 | 达成率 |
|------|:----:|:----:|:----:|:----:|:----:|:----:|:----:|:------:|
| 早起 | | | | | | | | /7 |
| 阅读 | | | | | | | | /7 |
| 运动 | | | | | | | | /7 |
| 冥想 | | | | | | | | /7 |
| 日记 | | | | | | | | /7 |

---

## 🔍 四象限分析

### 💪 做得好的（继续保持）
1. 
2. 
3. 

### 🔄 需要改进的（调整优化）
1. 
2. 
3. 

### 🚀 新的机会（尝试探索）
1. 
2. 

### 🛑 应该停止的（及时止损）
1. 
2. 

---

## 📚 本周阅读与学习

```dataview
TABLE WITHOUT ID
  file.link AS "学习笔记",
  choice(contains(file.tags, "#阅读"), "📖 阅读",
    choice(contains(file.tags, "#课程"), "📚 课程",
    choice(contains(file.tags, "#教程"), "💻 教程", "📝 其他"))) AS "类型",
  dateformat(file.cday, "MM-dd") AS "日期"
WHERE contains(file.tags, "#学习") OR contains(file.tags, "#阅读") OR contains(file.tags, "#课程")
  AND file.cday >= date(<% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 1)) %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 7)) %>)
SORT file.cday DESC
```

---

## 📝 关键笔记回顾

```dataview
LIST
WHERE file.mtime >= date(<% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 1)) %>)
  AND file.mtime <= date(<% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 7)) %>)
  AND file.path != this.file.path
  AND !contains(file.tags, "#daily")
SORT file.mtime DESC
LIMIT 15
```

---

## 📅 下周计划

### 🎯 下周核心目标（不超过 3 个）
1. [ ] 
2. [ ] 
3. [ ] 

### 📋 关键待办
- [ ] 
- [ ] 
- [ ] 

### 📌 重要日期提醒
- 

### 🔜 需要跟进的事项
```dataview
TASK
WHERE !completed
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD", 0, tp.date.now("YYYY-MM-DD", -moment().day() + 7)) %>)
  AND !contains(text, "#下周")
SORT file.cday ASC
LIMIT 10
```

---

## 🌟 本周金句

> 

---
*📅 复盘生成于：<% tp.date.now("YYYY-MM-DD HH:mm") %>*  
*🔄 下次复盘：第 <% tp.date.now("W", 0, tp.date.now("YYYY-MM-DD", 7)) %> 周*
