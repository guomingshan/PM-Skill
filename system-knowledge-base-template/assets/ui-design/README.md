# UI设计稿

本目录存储系统的 UI 设计稿，使用 **Pencil (.pen)** 格式。

---

## 设计稿列表

### 1. system-design.pen

**包含内容**：
- 登录页面
- 首页
- [其他页面]

**最后更新**：YYYY-MM-DD

---

## 如何查看设计稿

### 使用 Pencil MCP 工具

```python
# 1. 打开设计稿
mcp__pencil__open_document("assets/ui-design/system-design.pen")

# 2. 获取编辑器状态
mcp__pencil__get_editor_state()

# 3. 批量获取节点
mcp__pencil__batch_get(patterns=["登录", "首页"])

# 4. 获取截图
mcp__pencil__get_screenshot(nodeId="page_login")
```

---

## 设计规范

### 颜色规范

| 颜色名称 | 色值 | 用途 |
|---------|------|------|
| 主色 | #1890FF | 主要按钮、链接 |
| 辅助色 | #52C41A | 成功状态 |
| 警告色 | #FAAD14 | 警告提示 |
| 错误色 | #F5222D | 错误提示 |

### 字体规范

- **主字体**：-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto
- **字号**：
  - 标题：18px
  - 正文：14px
  - 辅助文字：12px

### 间距规范

- 基础间距：8px
- 常用间距：8px, 16px, 24px, 32px

---

## 命名规范

### 页面命名

格式：`page_[模块]_[功能]`

示例：
- `page_login` - 登录页
- `page_booking_list` - 预约列表页
- `page_booking_detail` - 预约详情页

### 组件命名

格式：`comp_[类型]_[名称]`

示例：
- `comp_button_primary` - 主要按钮
- `comp_input_text` - 文本输入框
- `comp_card_resource` - 资源卡片

---

## 设计稿更新记录

| 日期 | 更新内容 | 更新人 |
|------|----------|--------|
| YYYY-MM-DD | 初始设计稿 | [姓名] |

---

## 相关文档

- [功能说明](../../references/functions/modules/) - 功能模块文档
- [用户操作手册](../../user-manuals/) - 操作手册配图来源

---

**维护者**：[维护者姓名]
**最后更新**：YYYY-MM-DD
