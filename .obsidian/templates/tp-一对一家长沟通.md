---
date: <% tp.date.now("YYYY-MM-DD") %>
学生姓名: "<% await tp.system.prompt('请输入学生姓名') %>"
沟通方式:
tags:
  - 家校沟通
  - 一对一
ai-scene:
  - 02-parent-1on1-message
  - 26-parent-communication-ledger
---

## 🤝 一对一家长沟通记录

**学生姓名**：<% tp.frontmatter.student姓名 %>
**沟通日期**：<% tp.date.now("YYYY-MM-DD") %>
**沟通方式**：

---

### 沟通原因

<% tp.file.cursor(1) %>

---

### 📊 学生近期表现

> [!info] 学生档案信息（自动查询）

```dataview
TABLE 学号, 性别, 班级, 联系电话
FROM "10-学生管理/学生档案"
WHERE contains(姓名, this.学生姓名)
```

> [!info] 近期成绩（自动查询）

```dataview
TABLE 科目, 成绩, 考试名称, dateformat(日期, "yyyy-MM-dd") AS 日期
FROM "20-教学管理/成绩记录"
WHERE contains(学生姓名, this.学生姓名)
SORT 日期 DESC
LIMIT 10
```

---

### 📝 沟通内容记录

**主要交流内容：**

1.
2.
3.

---

### 👨‍👩‍👧 家长反馈

**家长意见与建议：**

-

**家长诉求：**

-

---

### 📌 后续跟进计划

- [ ] 跟进事项一：
- [ ] 跟进事项二：
- [ ] 计划下次沟通日期：

> [!warning] 待办提醒
> - 跟进截止日期：**YYYY-MM-DD**
> - 责任人：
