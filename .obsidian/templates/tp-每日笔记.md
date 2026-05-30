---
type: daily-note
date: <% tp.date.now("YYYY-MM-DD") %>
weekday: <% tp.date.now("dddd", 0, tp.date.now("YYYY-MM-DD"), "Asia/Shanghai") %>
tags:
  - 日记
  - daily
---

# 📅 每日笔记 — <% tp.date.now("YYYY年MM月DD日") %>

## 🌅 今日三件事

> [!tip] 聚焦最重要的三件事，避免精力分散

1. ⬜ 
2. ⬜ 
3. ⬜ 

---

## 📋 任务清单

### 🔴 紧急且重要
- [ ] 

### 🟡 重要不紧急
- [ ] 

### 🟢 日常事务
- [ ] 

---

## 📝 今日笔记

### 上午
-

### 下午
-

### 晚间
-

---

## 📖 阅读与学习

**今日阅读/学习内容：**
-

**关键收获：**
-

---

## 💡 灵感与想法

-

---

## 📊 今日数据回顾

```dataview
TABLE WITHOUT ID
  file.link AS "笔记",
  dateformat(file.cday, "HH:mm") AS "创建时间",
  file.tags AS "标签"
WHERE file.cday = date(<% tp.date.now("YYYY-MM-DD") %>)
SORT file.cday ASC
```

---

## 📅 日历视图

```dataview
CALENDAR file.cday
WHERE file.cday >= date(<% tp.date.now("YYYY-MM-DD") %>) - dur(30 days)
```

---

## 🔗 今日关联笔记

```dataview
LIST
WHERE contains(file.outlinks, [[<% tp.date.now("YYYY-MM-DD") %>]])
OR contains(file.inlinks, [[<% tp.date.now("YYYY-MM-DD") %>]])
SORT file.mtime DESC
LIMIT 10
```

---

## 🌙 晚间复盘

### ✅ 完成事项
```dataview
TASK
WHERE !completed AND file.cday = date(<% tp.date.now("YYYY-MM-DD") %>)
```

### ❌ 未完成事项
```dataview
TASK
WHERE !completed AND file.cday = date(<% tp.date.now("YYYY-MM-DD") %>)
```

### 📈 评分

| 维度 | 评分 (1-5) | 备注 |
|------|:----------:|------|
| 生产力 | ⭐ |  |
| 学习成长 | ⭐ |  |
| 身心健康 | ⭐ |  |
| 人际关系 | ⭐ |  |

### 🌟 今日感恩三件事
1. 
2. 
3. 

### 💭 明日预览
- [ ] 
- [ ] 

---
*⏰ 创建时间：<% tp.date.now("YYYY-MM-DD HH:mm") %>*
