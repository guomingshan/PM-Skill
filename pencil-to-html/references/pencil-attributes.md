# Pencil设计稿节点属性映射参考

## 布局属性映射

### 位置和尺寸

| Pencil属性 | CSS属性 | 说明 |
|-----------|---------|------|
| x | left | 需配合 position: absolute |
| y | top | 需配合 position: absolute |
| width | width | 直接使用像素值 |
| height | height | 直接使用像素值 |
| rotation | transform: rotate() | 角度值 |

### 边框和圆角

| Pencil属性 | CSS属性 | 示例 |
|-----------|---------|------|
| cornerRadius | border-radius | [8,8,8,8] → 8px |
| strokeColor | border-color | #333333 |
| strokeWidth | border-width | 1px |
| strokeAlign | border-style | solid |

### 背景和填充

| Pencil属性 | CSS属性 | 说明 |
|-----------|---------|------|
| fill | background-color | 纯色背景 |
| fill (gradient) | background | 渐变背景 |
| opacity | opacity | 0-1范围 |
| backgroundImage | background-image | url() |

### 文本属性

| Pencil属性 | CSS属性 | 说明 |
|-----------|---------|------|
| content | text-content | 元素文本内容 |
| fontSize | font-size | 像素值 |
| fontFamily | font-family | 字体名称 |
| fontWeight | font-weight | normal/bold/数字 |
| textColor | color | 文字颜色 |
| textAlign | text-align | left/center/right |
| lineHeight | line-height | 行高 |
| letterSpacing | letter-spacing | 字间距 |

### 阴影

| Pencil属性 | CSS属性 | 说明 |
|-----------|---------|------|
| shadow | box-shadow | 组合阴影属性 |
| shadowColor | box-shadow color | 阴影颜色 |
| shadowBlur | box-shadow blur | 模糊半径 |
| shadowOffsetX | box-shadow x | 水平偏移 |
| shadowOffsetY | box-shadow y | 垂直偏移 |

## 布局类型判断

### Frame（框架）
- 通常对应 `<div>` 容器
- 检查layout属性确定flex方向
- layout: "vertical" → flex-direction: column
- layout: "horizontal" → flex-direction: row

### Text（文本）
- 对应 `<span>` 或 `<p>` 或 `<div>`
- 根据内容长度和样式决定

### Rectangle/Rectangle（矩形）
- 对应 `<div>` 装饰元素
- 或作为背景层

### Image（图片）
- 对应 `<img>` 或背景图片

### Group（组）
- 对应包装 `<div>`
- 子元素相对定位

## 常见组件类型

### 轮播组件 (Swiper)
- 识别多个相似结构的slide
- 注意导航按钮位置
- 检查分页器样式

### Tab切换
- tabs-nav 容器
- tabs-tab 可点击项
- tabs-bar 下划线动画

### 筛选区域
- search-item 行容器
- search-item-label 标签
- search-item-content 内容
- search-tag 可选标签

### 卡片列表
- 固定宽度卡片
- 网格或flex布局
- 间距一致

## 颜色值处理

### 纯色
```
#4867b2 → background-color: #4867b2;
```

### 带透明度
```
rgba格式或#RRGGBBAA
rgba(255, 255, 255, 0.8) → background: rgba(255, 255, 255, 0.8);
```

### 渐变
```
linear-gradient(to top, rgba(14,14,14,1), rgba(31,26,23,1))
```

## 间距处理

### padding
- 检查内容与边框的距离
- 注意方向顺序 [top, right, bottom, left]

### gap
- flex子元素间距
- 对应 gap 属性

### margin
- 元素外部间距
- 注意margin合并问题
