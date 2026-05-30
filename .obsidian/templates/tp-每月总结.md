---
type: monthly-review
month: <% tp.date.now("YYYY-MM") %>
year: <% tp.date.now("YYYY") %>
tags:
  - 月总结
  - monthly-review
---

# 📊 每月总结 — <% tp.date.now("YYYY年MM月") %>

> **统计周期**：<% tp.date.now("YYYY-MM-01") %> ~ <% tp.date.now("YYYY-MM-DD") %>
> **总结日期**：<% tp.date.now("YYYY-MM-DD HH:mm") %>

---

## 🎯 月度目标回顾

### OKR 进度

| OKR | 关键结果 | 目标值 | 实际值 | 完成率 |
|-----|---------|:------:|:------:|:------:|
| **目标 1：** | KR1 | | | % |
|  | KR2 | | | % |
|  | KR3 | | | % |
| **目标 2：** | KR1 | | | % |
|  | KR2 | | | % |
| **目标 3：** | KR1 | | | % |

**综合完成率：** ⬜ %

---

## 📈 月度数据仪表盘

### 📝 知识产出统计

```dataview
TABLE WITHOUT ID
  length(rows) AS "笔记数",
  length(filter(rows, (r) => contains(r.file.tags, "#daily"))) AS "日记数",
  length(filter(rows, (r) => contains(r.file.tags, "#阅读"))) AS "阅读笔记",
  length(filter(rows, (r) => contains(r.file.tags, "#学习"))) AS "学习笔记"
WHERE file.cday >= date(<% tp.date.now("YYYY-MM-01") %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD") %>)
FLATTEN file AS f
GROUP BY true
```

### 📂 按类型分布

```dataview
TABLE WITHOUT ID
  type AS "笔记类型",
  length(rows) AS "数量",
  length(filter(rows.file.tasks, (t) => t.completed)) AS "已完成任务",
  length(rows.file.tasks) AS "总任务数"
WHERE file.cday >= date(<% tp.date.now("YYYY-MM-01") %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD") %>)
  AND type != null
GROUP BY type
SORT length(rows) DESC
```

### 🏷️ 热门标签

```dataview
TABLE WITHOUT ID
  tag AS "标签",
  length(rows) AS "使用次数"
FROM ""
FLATTEN file.tags AS tag
WHERE file.cday >= date(<% tp.date.now("YYYY-MM-01") %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD") %>)
GROUP BY tag
SORT length(rows) DESC
LIMIT 15
```

### 📅 月度日历热力图

```dataview
CALENDAR file.cday
WHERE file.cday >= date(<% tp.date.now("YYYY-MM-01") %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD") %>)
```

---

## 📊 每周趋势

```dataview
TABLE WITHOUT ID
  "第" + dateformat(file.cday, "w") + "周" AS "周次",
  length(rows) AS "笔记数",
  length(filter(rows.file.tasks, (t) => t.completed)) AS "完成任务",
  join(rows.file.link, ", ") AS "相关笔记"
WHERE file.cday >= date(<% tp.date.now("YYYY-MM-01") %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD") %>)
GROUP BY dateformat(file.cday, "yyyy-ww")
SORT dateformat(file.cday, "yyyy-ww") ASC
```

---

## ✅ 任务完成总览

### 本月任务完成情况

```dataview
TABLE WITHOUT ID
  file.link AS "来源笔记",
  length(filter(file.tasks, (t) => t.completed)) AS "✅ 已完成",
  length(filter(file.tasks, (t) => !t.completed)) AS "❌ 未完成",
  length(file.tasks) AS "总计",
  round(length(filter(file.tasks, (t) => t.completed)) / length(file.tasks) * 100) + "%" AS "完成率"
WHERE file.cday >= date(<% tp.date.now("YYYY-MM-01") %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD") %>)
  AND length(file.tasks) > 0
SORT length(filter(file.tasks, (t) => t.completed)) / length(file.tasks) DESC
```

### ⚠️ 未完成的遗留任务

```dataview
TASK
WHERE !completed
  AND file.cday >= date(<% tp.date.now("YYYY-MM-01") %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD") %>)
GROUP BY file.link
```

---

## 📖 阅读与学习回顾

### 📚 本月阅读清单

```dataview
TABLE WITHOUT ID
  file.link AS "书名/文章",
  choice(contains(file.tags, "#书籍"), "📖 书籍",
    choice(contains(file.tags, "#文章"), "📄 文章",
    choice(contains(file.tags, "#论文"), "📜 论文", "📝 其他"))) AS "类型",
  dateformat(file.cday, "MM-dd") AS "日期",
  file.tags AS "标签"
WHERE contains(file.tags, "#阅读")
  AND file.cday >= date(<% tp.date.now("YYYY-MM-01") %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD") %>)
SORT file.cday DESC
```

### 🎓 学习项目进展

```dataview
TABLE WITHOUT ID
  file.link AS "学习内容",
  status AS "状态",
  progress AS "进度",
  dateformat(file.cday, "MM-dd") AS "开始日期"
WHERE contains(file.tags, "#学习") OR contains(file.tags, "#课程")
  AND file.cday >= date(<% tp.date.now("YYYY-MM-01") %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD") %>)
SORT file.mtime DESC
```

---

## 🌟 月度亮点

### 🏆 本月十大成就
1. 🥇 
2. 🥈 
3. 🥉 
4. 
5. 
6. 
7. 
8. 
9. 
10. 

### 💡 最有价值的洞察
-

### 🔥 最大突破
-

### ⚡ 意外发现
-

---

## 🔄 月度四象限复盘

### ✅ 做得好的（双倍投入）
1. 
2. 
3. 

### 🔧 要改进的（优化方法）
1. 
2. 
3. 

### 🌱 新的开始（下月启动）
1. 
2. 

### ✂️ 该结束的（果断放弃）
1. 
2. 

---

## 🏃 习惯与生活追踪

| 习惯/指标 | 目标 | 实际 | 达成率 | 趋势 |
|----------|:----:|:----:|:------:|:----:|
| 阅读 (本/篇) | | | % | 📈📈📉 |
| 运动 (次) | | | % | |
| 冥想 (天) | | | % | |
| 早起 (天) | | | % | |
| 写作 (篇) | | | % | |
| 学习 (小时) | | | % | |

### 💰 财务概况

| 类别 | 预算 | 实际 | 差额 |
|------|:----:|:----:|:----:|
| 总支出 | ¥ | ¥ | ¥ |
| 学习投资 | ¥ | ¥ | ¥ |
| 生活必需 | ¥ | ¥ | ¥ |
| 娱乐休闲 | ¥ | ¥ | ¥ |

---

## 🔗 本月重要笔记索引

```dataview
LIST
WHERE (contains(file.tags, "#重要") 
    OR contains(file.tags, "#项目") 
    OR contains(file.tags, "#里程碑"))
  AND file.cday >= date(<% tp.date.now("YYYY-MM-01") %>)
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD") %>)
SORT file.mtime DESC
```

---

## 🚀 下月规划

### 🎯 下月核心目标（OKR）

**目标 1：**
- [ ] KR1: 
- [ ] KR2: 
- [ ] KR3: 

**目标 2：**
- [ ] KR1: 
- [ ] KR2: 

**目标 3：**
- [ ] KR1: 

### 📅 重要日期 & 里程碑
| 日期 | 事项 | 备注 |
|------|------|------|
|  |  |  |
|  |  |  |
|  |  |  |

### 🔜 延续项目清单
```dataview
TABLE WITHOUT ID
  file.link AS "项目",
  status AS "当前状态",
  dateformat(file.mtime, "MM-dd") AS "最后更新"
WHERE contains(file.tags, "#项目") 
  AND status != "已完成"
  AND file.cday <= date(<% tp.date.now("YYYY-MM-DD") %>)
SORT file.mtime DESC
```

### 🧹 需要清理的笔记
```dataview
LIST
WHERE file.mtime <= date(<% tp.date.now("YYYY-MM-DD") %>) - dur(30 days)
  AND file.size <= 100
  AND !contains(file.path, "模板")
  AND !contains(file.path, "template")
SORT file.mtime ASC
LIMIT 20
```

---

## 📊 个人成长评分

| 维度 | 上月 | 本月 | 变化 | 备注 |
|------|:----:|:----:|:----:|------|
| 🧠 知识储备 | ⭐ | ⭐ | | |
| 💼 职业发展 | ⭐ | ⭐ | | |
| 💪 身体健康 | ⭐ | ⭐ | | |
| 🧘 心理状态 | ⭐ | ⭐ | | |
| 👥 社交关系 | ⭐ | ⭐ | | |
| 💰 财务管理 | ⭐ | ⭐ | | |
| 🎯 目标达成 | ⭐ | ⭐ | | |

---

## 📝 自由书写

### 本月感悟
>

### 给下月自己的一句话
>

---
*📊 月度总结自动生成于：<% tp.date.now("YYYY-MM-DD HH:mm") %>*  
*🔗 关联：[[<% tp.date.now("YYYY") %>-年度总结]] | [[<% tp.date.now("YYYY-MM") %>]]*
