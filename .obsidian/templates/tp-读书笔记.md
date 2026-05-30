---
title: <% tp.system.prompt("请输入书名", "书名") %>
author: <% tp.system.prompt("请输入作者", "作者") %>
date: <% tp.date.now("YYYY-MM-DD") %>
rating:
tags:
  - 读书笔记
---

## 📖 书籍信息

| 项目       | 内容 |
| ---------- | ---- |
| **书名**   | <% tp.file.title %> |
| **作者**   |      |
| **出版社** |      |
| **ISBN**   |      |
| **阅读日期** | <% tp.date.now("YYYY-MM-DD") %> |
| **评分**   | ⭐⭐⭐⭐⭐ / 5 |

---

## 💡 核心观点

1. **观点一：**
   - 阐述：

2. **观点二：**
   - 阐述：

3. **观点三：**
   - 阐述：

4. **观点四：**
   - 阐述：

5. **观点五：**
   - 阐述：

---

## ✏️ 精彩摘录

> "摘录一"

> "摘录二"

> "摘录三"

---

## 🤔 个人思考

### 对我启发了什么？

-

### 如何应用到实际工作中？

-

### 与其他知识的关联？

-

---

## 📋 行动清单

- [ ] 行动一：
- [ ] 行动二：
- [ ] 行动三：

---

## 📣 推荐语

> 一句话推荐：

---

## 📊 我的读书笔记统计

```dataview
TABLE author AS "作者", date AS "阅读日期", rating AS "评分"
FROM #读书笔记
SORT date DESC
```

```dataview
LIST
FROM #读书笔记
WHERE contains(author, this.author)
SORT date DESC
```
