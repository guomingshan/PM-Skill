---
name: system-knowledge-base-template
description: |
  系统平台知识库规范模板，用于创建符合规范的新知识库或改造现有知识库。

  触发场景：
  - 创建新系统知识库："帮我创建一个XX系统的知识库"
  - 规范现有知识库："把这个知识库改成规范格式"
---

# 系统平台知识库规范模板

## 何时触发此 Skill

**触发关键词：**
- "创建知识库"、"系统知识库"、"新建知识库"
- "规范知识库"、"改造知识库"、"整理知识库"

**目标用户：**
- 开发人员：查询技术架构、数据模型、功能实现
- 产品经理：查询需求背景、功能说明、业务流程
- 项目实施人员：查询配置说明、部署方案、用户手册

**典型使用场景：**
1. 用户要求创建新系统的知识库
2. 用户要求将现有知识库改造为规范格式

**核心特性：**
- 分层文档结构（需求层、功能层、技术层、附录层）
- 自动同步用户操作手册
- UI设计稿集成（.pen格式）
- 变更记录和升级日志
- 数据模型和权限体系

本模板定义了 Web 应用系统知识库的标准结构和文档规范，适用于开发人员、产品经理、项目实施人员。

## 知识库结构

```
system-knowledge-base/
├── SKILL.md                           # Skill 主文件（本文件）
│
├── scripts/                           # 自动化脚本
│   ├── sync-user-manual.py            # 同步用户操作手册
│   └── validate-kb.py                 # 验证知识库规范性
│
├── references/                        # 知识库核心文档
│   ├── README.md                      # 系统概述
│   ├── CHANGELOG.md                   # 升级日志
│   │
│   ├── requirements/                  # 【需求说明层】
│   │   ├── business-background.md     # 业务背景
│   │   ├── user-needs.md              # 用户需求
│   │   ├── use-cases.md               # 使用场景
│   │   └── business-constraints.md    # 业务约束
│   │
│   ├── functions/                     # 【功能说明层】
│   │   ├── function-overview.md       # 功能总览
│   │   ├── permission-system.md       # 权限体系
│   │   └── modules/                   # 功能模块
│   │       ├── frontend/              # 前台模块
│   │       ├── backend/               # 后台模块
│   │       └── shared/                # 共享逻辑
│   │
│   ├── technical/                     # 【技术文档层】
│   │   ├── architecture/              # 架构说明
│   │   │   ├── tech-architecture.md   # 技术架构
│   │   │   └── deployment.md          # 部署架构
│   │   └── data-models/               # 数据模型
│   │       ├── core-entities.md       # 核心实体
│   │       ├── data-dictionary.md     # 数据字典
│   │       └── er-diagrams.md         # ER图
│   │
│   └── appendix/                      # 【附录层】
│       ├── glossary.md                # 术语表
│       ├── faq.md                     # 常见问题
│       └── templates/                 # 文档模板
│           ├── requirement-template.md
│           └── function-template.md
│
├── assets/                            # 资源文件（不加载到上下文）
│   ├── ui-design/                     # UI设计稿
│   │   └── *.pen                      # Pencil设计稿文件
│   └── user-manual-templates/         # 用户手册模板
│       └── manual-template.md
│
└── user-manuals/                      # 用户操作手册
    ├── module1-guide.md               # 按模块组织的操作手册
    └── images/                        # 操作手册配图
```

## 文档分层说明

### 1. 需求说明层 (requirements/)

**目标受众**：产品经理、项目实施人员
**核心目的**：描述"为什么做"和"做什么"

#### 必须包含的文档：

**business-background.md** - 业务背景
- 行业背景和痛点分析
- 系统建设目标
- 预期价值和收益
- 项目范围和边界

**user-needs.md** - 用户需求
- 目标用户画像
- 核心需求列表
- 需求优先级（P0/P1/P2）
- 用户故事（User Story）

**use-cases.md** - 使用场景
- 典型业务场景
- 场景触发条件
- 场景流程描述
- 异常场景处理

**business-constraints.md** - 业务约束
- 业务规则约束
- 法规合规要求
- 时间和资源约束
- 技术限制

---

### 2. 功能说明层 (functions/)

**目标受众**：开发人员、产品经理、项目实施人员
**核心目的**：描述"怎么做"

#### 核心文档：

**function-overview.md** - 功能总览
- 功能模块树状结构
- 模块优先级和依赖关系
- 功能索引和快速导航

**permission-system.md** - 权限体系
- 角色定义
- 权限矩阵
- 数据权限说明
- 审批权限说明

**modules/** - 功能模块详细说明

每个模块文档必须包含：
```markdown
# 模块名称

> **用户角色**：学生、教师 | **优先级**：P0

## 功能定位
（一句话描述模块的核心价值）

## 核心功能
- 功能点1
- 功能点2

## 业务流程
（流程图或步骤描述）

## 业务规则
- 规则1
- 规则2

## 数据模型
（关联的核心数据表）

## 相关文档
- 相关需求：[需求文档链接]
- 相关流程：[流程文档链接]
```

---

### 3. 技术文档层 (technical/)

**目标受众**：开发人员

#### architecture/ - 架构说明

**tech-architecture.md**
- 技术栈选型
- 系统架构图
- 模块划分和职责
- 技术难点和解决方案

**deployment.md**
- 部署架构
- 环境配置
- 依赖服务
- 扩展方案

#### data-models/ - 数据模型

**core-entities.md**
- 核心实体关系图
- 实体详细定义（字段、类型、约束）
- 索引设计

**data-dictionary.md**
- 码表定义
- 枚举值说明
- 字段命名规范

**er-diagrams.md**
- ER图（使用Mermaid或图片）
- 实体关系说明

---

### 4. 附录层 (appendix/)

**glossary.md** - 术语表
- 业务术语
- 技术术语
- 缩写说明

**faq.md** - 常见问题
- 业务问题
- 技术问题
- 使用问题

**templates/** - 文档模板
- 提供标准模板供复用

---

## 用户操作手册 (user-manuals/)

### 定位
面向**最终用户**的简易操作指南，用词简单精准，适合小白用户阅读。

### 组织方式
- 按功能模块组织
- 每个模块一个文档
- 配图说明操作步骤

### 自动同步机制

**强制要求：修改或添加功能文档时，必须同步创建或修改对应的用户操作手册。**

#### 操作步骤：

1. **修改 `references/functions/modules/` 下的功能文档后**
2. **必须调用以下任一方式生成操作手册：**

   **方式一：调用 user-manual-generator skill（推荐）**
   ```
   使用 user-manual-generator skill 为 [模块名] 生成操作手册
   ```

   **方式二：运行同步脚本**
   ```bash
   python scripts/sync-user-manual.py --module [模块名]
   ```

3. **验证操作手册**
   - 检查操作手册是否生成在 `user-manuals/` 目录
   - 确认操作步骤的准确性
   - 添加必要的配图

**这是强制要求，不可跳过。**

---

## UI设计稿 (assets/ui-design/)

### 存储格式
使用 **Pencil (.pen)** 格式存储UI设计稿。

### 使用方式

#### 查看设计稿
使用 Pencil MCP 工具读取设计稿：

```python
# 打开设计稿
mcp__pencil__open_document("assets/ui-design/system-design.pen")

# 获取编辑器状态
mcp__pencil__get_editor_state()

# 批量获取节点
mcp__pencil__batch_get(patterns=["登录页面", "首页"])

# 获取截图
mcp__pencil__get_screenshot(nodeId="page_login")
```

#### 修改设计稿
使用 Pencil MCP 工具的 `batch_design` 操作：

```python
# 批量设计操作
mcp__pencil__batch_design("""
login_page = I("root", {"type": "page", "name": "登录页面"})
U(login_page, {"background": "#FFFFFF"})
""")
```

### 设计规范
参考 `assets/ui-design/README.md` 了解设计规范和命名约定。

---

## 升级日志 (CHANGELOG.md)

### 位置
`references/CHANGELOG.md`

### 格式
遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 规范：

```markdown
# 变更日志

所有对本系统的重要更改都将记录在此文件中。

## [Unreleased]

## [1.2.0] - 2025-02-28

### 新增
- 新增批量预约功能
- 新增信用评价体系

### 变更
- 优化预约审批流程

### 修复
- 修复签到时间计算错误

### 移除
- 移除旧的消息推送接口

## [1.1.0] - 2025-01-15
...
```

### 更新时机
- 新增功能模块
- 修改核心业务逻辑
- 修复重大bug
- 调整数据模型
- 更新权限体系

---

## 使用指南

### 场景一：创建新知识库

1. **复制模板结构**
   ```bash
   cp -r system-knowledge-base-template/ my-system-kb/
   ```

2. **修改 SKILL.md frontmatter**
   - 更新 `name` 为你的系统名称
   - 更新 `description` 描述系统特点

3. **填写核心文档**
   - README.md：系统概述
   - requirements/：需求说明
   - functions/：功能说明
   - technical/：技术文档

4. **添加 UI 设计稿**
   - 将 .pen 文件放入 assets/ui-design/

5. **生成用户操作手册**
   - 调用 user-manual-generator skill

---

### 场景二：规范现有知识库

1. **运行验证脚本**
   ```bash
   python scripts/validate-kb.py --path /path/to/existing-kb
   ```

2. **根据报告补充缺失文档**
   - 查看验证报告
   - 按优先级补充文档

3. **调整文档结构**
   - 按照模板结构重组文档
   - 确保文档分层正确

---

## 自动化工具

### 1. 同步用户操作手册 (scripts/sync-user-manual.py)

**功能：**
- 自动从功能文档生成用户操作手册
- 检测功能文档变更
- 增量更新操作手册

**使用：**
```bash
# 同步所有模块
python scripts/sync-user-manual.py --all

# 同步指定模块
python scripts/sync-user-manual.py --module booking

# 检查需要同步的模块
python scripts/sync-user-manual.py --check
```

### 2. 验证知识库规范性 (scripts/validate-kb.py)

**功能：**
- 检查必需文档是否存在
- 验证文档格式是否规范
- 检查文档链接是否有效
- 生成验证报告

**使用：**
```bash
# 验证当前知识库
python scripts/validate-kb.py

# 验证指定知识库
python scripts/validate-kb.py --path /path/to/kb

# 详细输出
python scripts/validate-kb.py --verbose
```

---

## 文档编写规范

### Markdown 规范
- 使用标准 Markdown 格式
- 标题层级不超过 4 级
- 使用代码块标记代码
- 表格必须有表头

### 命名规范
- 文件名：小写字母 + 连字符（kebab-case）
- 目录名：小写字母 + 连字符
- 中文文档使用中文文件名

### 链接规范
- 使用相对路径
- 链接必须可访问
- 定期检查链接有效性

---

## 最佳实践

### 1. 文档分层原则
- **需求层**：描述业务和用户
- **功能层**：描述系统功能
- **技术层**：描述技术实现
- 不要混淆层次

### 2. 文档粒度控制
- 单个文档不超过 500 行
- 超过时考虑拆分子文档
- 使用引用避免重复

### 3. 版本控制
- 重要变更必须更新 CHANGELOG.md
- 标注变更类型（新增/变更/修复/移除）
- 注明变更日期和版本号

### 4. 用户手册同步
- 功能变更后立即同步操作手册
- 使用自动化工具提高效率
- 定期审查操作手册准确性

---

## 相关 Skill

- **user-manual-generator**：根据功能文档生成用户操作手册
- **pencil-design-modifier**：修改 Pencil .pen 设计稿
- **pencil-to-html**：将 Pencil 设计稿转为 HTML

---

## 参考资源

- [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) - 变更日志规范
- [Markdown Guide](https://www.markdownguide.org/) - Markdown 编写指南
- [Pencil Project](https://pencil.evolus.vn/) - Pencil 设计工具官网

---

## 注意事项

### 自动化脚本
本模板引用的自动化脚本（`scripts/sync-user-manual.py` 和 `scripts/validate-kb.py`）需要单独创建。
在脚本创建之前，可以使用 `user-manual-generator` skill 来生成用户操作手册。
