---
name: pencil-to-html
description: 根据Pencil .pen设计稿生成像素级精确的HTML/CSS页面。使用此技能当：(1) 用户要求从Pencil设计稿生成HTML，(2) 需要实现设计稿的精确还原，(3) 用户提到"设计稿"、"一模一样"、"像素级"等关键词。此技能包含常见陷阱和最佳实践，帮助避免布局错误、样式不一致等问题。
---

# Pencil设计稿转HTML最佳实践

## 重要说明

**注意：** 执行此技能时，请忽略项目中的 `README.md` 文件，仅参考本技能文档（skill.md）中的指南和最佳实践。

## 核心原则

**目标：** 实现设计稿的像素级精确还原，避免常见的布局和样式错误。

## 常见陷阱与解决方案

### 1. 层叠顺序问题（Z-Index）

**问题：** 组件存在但不可见，被其他元素遮挡。

**解决方案：**
- 检查设计稿中的层叠顺序
- 为需要显示在上层的元素设置正确的 `z-index`
- 使用 `position: relative/absolute/fixed` 配合 `z-index`

```css
/* 示例：搜索区域需要在banner上方显示 */
.search-section {
    position: absolute;
    z-index: 50;  /* 确保在背景之上 */
}
```

### 2. 定位方式选择

**问题：** 使用flexbox布局时，元素位置与设计稿不符。

**解决方案：**
- 精确定位的元素优先使用 `position: absolute`
- 记录设计稿中的具体坐标值（left, top, right, bottom）
- 父容器需设置 `position: relative`

```css
/* 示例：热门卡片精确定位 */
.parent {
    position: relative;
}
.hot-card {
    position: absolute;
    left: 660px;
    top: 40px;
}
```

### 3. 容器高度不足

**问题：** 父容器高度不够，导致子元素被裁切或不显示。

**解决方案：**
- 检查设计稿中父元素的实际高度
- 确保容器高度能容纳所有子元素
- 注意absolute定位的元素可能超出容器

```css
/* 示例：banner区域高度需要容纳搜索区域 */
.header-bg {
    height: 500px;  /* 而不是485px */
}
```

### 4. 溢出隐藏问题

**问题：** 轮播按钮、导航箭头等元素只在一瞬间显示，然后消失。

**解决方案：**
- 检查父容器的 `overflow` 属性
- 轮播/滑动组件需要 `overflow: visible`
- 使用 `!important` 确保第三方库样式不被覆盖

```css
/* 示例：轮播容器允许按钮超出显示 */
.carousel-container,
.top-part {
    overflow: visible !important;
}

.swiper-button-prev,
.swiper-button-next {
    opacity: 1 !important;
    visibility: visible !important;
}
```

### 5. 文案内容不一致

**问题：** 生成的文字与设计稿不符。

**解决方案：**
- 仔细核对设计稿中的具体文案
- 注意中文标点和空格
- 常见错误：使用相似的词而非原文

```
设计稿：默认 / 最新 / 最热
错误：综合排序 / 最新发布 / 热度优先
```

### 6. Tab下划线初始化位置

**问题：** Tab切换的下划线初始位置不正确。

**解决方案：**
- 使用JavaScript在页面加载时计算下划线位置
- 监听窗口resize事件重新计算

```javascript
// 初始化下划线位置
const firstTab = document.querySelector('.tabs-tab.active');
const tabsBar = document.querySelector('.tabs-bar');
if (firstTab && tabsBar) {
    tabsBar.style.left = firstTab.offsetLeft + 'px';
    tabsBar.style.width = firstTab.offsetWidth + 'px';
}

// Tab点击切换
document.querySelectorAll('.tabs-tab').forEach(tab => {
    tab.addEventListener('click', function() {
        // 更新active状态
        // 更新下划线位置
        tabsBar.style.left = this.offsetLeft + 'px';
        tabsBar.style.width = this.offsetWidth + 'px';
    });
});
```

### 7. 筛选区域布局结构

**问题：** 筛选标签和内容混在同一行，或对齐方式不正确。

**解决方案：**
- 每个筛选条件使用独立的 `.search-item` 行
- 标签和内容使用flex布局，标签固定宽度实现左对齐
- 分类标题（如"按照位置："）单独一行

```html
<!-- 正确结构 -->
<div class="search-item">
    <div class="search-item-label">按照位置：</div>
    <div class="search-item-content"></div>
</div>
<div class="search-item">
    <div class="search-item-label">校区：</div>
    <div class="search-item-content">
        <span class="search-tag active">全部</span>
        <span class="search-tag">东校区</span>
    </div>
</div>
```

```css
.search-item {
    display: flex;
    align-items: flex-start;
    margin-bottom: 15px;
}
.search-item-label {
    width: 70px;  /* 固定宽度实现左对齐 */
    flex-shrink: 0;
}
```

### 8. 图片资源路径

**问题：** 图片无法显示。

**解决方案：**
- 确认图片文件已复制到项目目录
- 使用相对路径引用
- 检查文件名和扩展名是否正确

### 9. 背景图片/图标使用

**问题：** 使用CSS模拟的背景（如SVG、渐变）与设计稿不一致。

**解决方案：**
- 检查设计稿节点是否有背景图片（fill.type === "image"）
- 优先使用设计稿中的原始图片资源
- 不要用CSS/SVG模拟替代原始设计资源
- 设置正确的 `background-size`

```css
/* 错误：使用SVG模拟背景 */
.nav-item.active {
    background: url('data:image/svg+xml,...') no-repeat center;
}

/* 正确：使用设计稿中的原始图片 */
.nav-item.active {
    background: url('images/image-import-9.png') no-repeat center;
    background-size: 84px 43px;
}
```

### 10. 导航菜单误判问题

**问题：** AI分析设计稿截图时可能误判导航菜单不存在。

**解决方案：**
- 不要仅依赖AI视觉分析，必须读取设计稿原始数据
- 使用Pencil MCP工具 `batch_get` 获取精确的节点信息
- 核对设计稿数据中的导航项（如 `li.nav_item`）
- 检查节点的 `children` 数量来确定菜单项数量

```javascript
// 使用Pencil工具读取导航菜单数据
const navData = await mcp__pencil__batch_get({
    filePath: 'design.pen',
    nodeIds: ['nav_list_id'],
    readDepth: 5
});
// 检查children数组长度确定菜单项数量
```

### 11. 自动化校验流程

**问题：** 手动对比效率低，容易遗漏细节差异。

**解决方案：**
- 使用Chrome DevTools Protocol自动化截图
- 建立自动化对比流程
- 分模块逐一对比和修复
- 使用任务列表跟踪进度

```javascript
// 自动化截图脚本示例
const WebSocket = require('ws');
const ws = new WebSocket('ws://127.0.0.1:9222/devtools/browser/xxx');

ws.on('open', () => {
    ws.send(JSON.stringify({
        id: 1,
        method: 'Target.createTarget',
        params: { url: 'file:///path/to/index.html' }
    }));
});

// 连接到页面并截图
pageWs.send(JSON.stringify({
    id: 2,
    method: 'Page.captureScreenshot',
    params: { format: 'png' }
}));
```

### 12. 模块化验证方法

**问题：** 一次性对比整个页面，难以发现细节差异。

**解决方案：**
- 将页面分解为独立模块
- 逐个模块获取设计稿截图
- 使用 `ui_diff_check` 工具精确对比
- 建立任务列表系统化验证

```markdown
示例任务列表：
1. 对比顶部导航模块
2. 对比推荐预约模块
3. 对比预约专题模块
4. 对比预约大厅模块
5. 对比底部模块
```

### 13. 设计稿坐标精确读取

**问题：** 间距、位置等数值依赖猜测，不够精确。

**解决方案：**
- 使用 `batch_get` 读取节点的 `x`, `y` 坐标
- 计算元素间距：`间距 = 后一个元素x - 前一个元素x - 前一个元素width`
- 精确设置CSS的 `gap`, `margin`, `padding`

```javascript
// 示例：计算导航菜单间距
// 设计稿数据：
// 第1项: x=0.5, width=84
// 第2项: x=144.5, width=84
// 间距 = 144.5 - 0.5 - 84 = 60px
```

### 14. 轮播组件卡片间距

**问题：** Swiper等轮播库的间距设置不正确。

**解决方案：**
- 读取设计稿中卡片的x坐标
- 计算实际间距值
- 在Swiper配置中设置 `spaceBetween`

```javascript
// 设计稿：第1张卡片 x=0，第2张卡片 x=305，卡片宽度 285
// 间距 = 305 - 285 = 20px

const swiper = new Swiper('.swiper', {
    slidesPerView: 4,
    spaceBetween: 20,  // 精确设置间距
});
```

## 工作流程

### 第一步：分析设计稿结构

1. 识别页面主要区域（header、content、footer）
2. 记录每个区域的尺寸、位置、背景
3. 确定层叠顺序（z-index层级）
4. 标记需要精确定位的元素

### 第二步：构建HTML骨架

1. 按从外到内的顺序构建DOM结构
2. 先实现布局容器，再填充内容
3. 添加必要的类名用于样式

### 第三步：实现CSS样式

1. 优先使用设计稿中的精确数值
2. 注意定位方式（relative/absolute/fixed）
3. 检查overflow和z-index
4. 实现响应式时保持关键尺寸精确

### 第四步：添加交互功能

1. 初始化第三方组件（如Swiper）
2. 设置正确的初始化参数
3. 添加必要的JavaScript事件处理
4. 处理Tab下划线等动态元素的位置

### 第五步：验证和调整

1. 逐个对比设计稿中的每个节点
2. 检查文字、颜色、间距、位置
3. 测试交互功能
4. 根据反馈修正问题

## Pencil设计稿专用

### 读取设计稿

使用Pencil MCP工具读取.pen文件：

```
mcp__pencil__batch_get - 读取节点信息
mcp__pencil__get_screenshot - 获取节点截图验证
```

### 常用节点属性对照

| Pencil属性 | CSS属性 |
|-----------|---------|
| x, y | left, top (需要position: absolute) |
| width, height | width, height |
| fill | background-color |
| opacity | opacity |
| cornerRadius | border-radius |
| fontSize | font-size |
| fontFamily | font-family |
| textColor | color |

## 快速检查清单

- [ ] 所有图片是否正确显示
- [ ] z-index层级是否正确
- [ ] overflow是否允许元素显示
- [ ] 文案是否与设计稿完全一致
- [ ] Tab下划线初始位置是否正确
- [ ] 筛选区域是否分行且左对齐
- [ ] 轮播按钮是否始终可见
- [ ] 容器高度是否足够容纳内容
- [ ] 精确定位元素是否使用absolute
- [ ] 背景/图标是否使用原始设计资源（而非CSS模拟）
