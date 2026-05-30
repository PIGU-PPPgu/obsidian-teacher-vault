---
date: <% tp.date.now("YYYY-MM-DD") %>
tags:
  - 家校沟通
  - 台账
ai-scene: 26-parent-communication-ledger
---

## 📊 家校沟通台账

**统计月份**：<% tp.date.now("YYYY年MM月") %>
**记录人**：
**班级**：

---

### 📋 本月沟通汇总表

```dataview
TABLE dateformat(date, "yyyy-MM-dd") AS 日期,
      学生姓名 AS 学生,
      沟通方式 AS 方式,
      file.link AS 沟通记录
FROM ""
WHERE contains(tags, this.tags[0])
  AND date >= date(<% tp.date.now("YYYY-MM") %>-01)
  AND date <= date(<% tp.date.now("YYYY-MM") %>-31)
SORT date DESC
```

#### 手动记录

| 日期 | 学生姓名 | 沟通方式 | 事由 | 结果 |
| ---- | -------- | -------- | ---- | ---- |
|      |          |          |      |      |
|      |          |          |      |      |
|      |          |          |      |      |
|      |          |          |      |      |
|      |          |          |      |      |

---

### ⏳ 待跟进事项

| 学生姓名 | 待跟进内容 | 截止日期 | 状态     | 备注 |
| -------- | ---------- | -------- | -------- | ---- |
|          |            |          | 🟡 进行中 |      |
|          |            |          | 🔴 紧急   |      |
|          |            |          | 🟢 已完成 |      |

---

### 👥 重点学生通讯录

```dataview
TABLE 联系电话 AS 联系电话,
      家长姓名 AS 家长姓名,
      班级 AS 班级
FROM "10-学生管理/学生档案"
WHERE file.name = ""
```

#### 手动记录

| 学生姓名 | 家长姓名 | 联系电话 | 沟通频率 | 备注 |
| -------- | -------- | -------- | -------- | ---- |
|          |          |          | 每周     |      |
|          |          |          | 每两周   |      |
|          |          |          | 每月     |      |

---

### 📈 沟通统计分析

```dataview
TABLE length(rows) AS 沟通次数,
      length(filter(rows, (r) => contains(r.tags, "家长通知"))) AS 群通知次数,
      length(filter(rows, (r) => contains(r.tags, "一对一"))) AS 一对一次数,
      length(filter(rows, (r) => contains(r.tags, "家访"))) AS 家访次数
FROM ""
WHERE contains(tags, this.tags[0])
  AND date >= date(<% tp.date.now("YYYY-MM") %>-01)
  AND date <= date(<% tp.date.now("YYYY-MM") %>-31)
GROUP BY true
```

> [!summary] 月度总结
>
> **本月沟通总数**：
> **重点跟进学生**：
> **遗留问题**：
> **下月计划**：
