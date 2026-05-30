---
date: <% tp.date.now("YYYY-MM-DD") %>
通知类型: "<% await tp.system.suggester(item => item, ['放假', '开学', '活动', '缴费', '安全', '其他'], true, '请选择通知类型') %>"
tags:
  - 家校沟通
  - 家长通知
ai-scene: 01-parent-daily-notice
---

## 📢 家长群通知

### 标题

<% tp.file.cursor(1) %>

---

### 正文内容

**各位家长：**

您好！

（在此处填写通知正文内容）

此致

**<% tp.file.cursor(2) %>老师**
<% tp.date.now("YYYY年MM月DD日") %>

---

### 📋 需要家长配合的事项

- [ ] 事项一：
- [ ] 事项二：
- [ ] 事项三：
- [ ] 请于 **YYYY-MM-DD** 前完成反馈

---

### 📎 附件说明

| 附件名称 | 说明 |
| -------- | ---- |
|          |      |

> [!tip] 温馨提示
> 如有疑问请随时联系老师，收到通知请回复"收到"。
