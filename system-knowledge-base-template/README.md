# 系统平台知识库规范模板

> 版本：1.0.0 | 创建日期：2025-02-28

## 📖 简介

这是一个**符合 skill 规范的系统知识库模板**，用于：

- ✅ 创建规范的新知识库
- ✅ 规范化现有知识库
- ✅ 作为 skill 供其他 agent 调用

**核心特性**：
- 📚 分层文档结构（需求层、功能层、技术层、附录层）
- 🔄 自动同步用户操作手册
- 🎨 UI设计稿集成（Pencil .pen格式）
- 📝 变更记录和升级日志
- 🔐 完整的数据模型和权限体系

**目标受众**：开发人员、产品经理、项目实施人员

---

## 🚀 快速开始

### 场景一：创建新知识库

1. **复制模板**
   ```bash
   cp -r system-knowledge-base-template/ my-system-kb/
   cd my-system-kb
   ```

2. **修改 SKILL.md**
   - 更新 `name` 为你的系统名称
   - 更新 `description` 描述系统特点

3. **填写核心文档**
   - [ ] [references/README.md](references/README.md) - 系统概述
   - [ ] [requirements/](references/requirements/) - 需求说明
   - [ ] [functions/](references/functions/) - 功能说明
   - [ ] [technical/](references/technical/) - 技术文档

4. **验证知识库**
   ```bash
   python scripts/validate-kb.py
   ```

---

### 场景二：规范化现有知识库

1. **运行验证脚本**
   ```bash
   python scripts/validate-kb.py --path /path/to/existing-kb
   ```

2. **根据报告补充文档**
   - 查看验证报告
   - 按优先级补充缺失文档

3. **调整文档结构**
   - 按照模板结构重组文档
   - 确保文档分层正确

---

## 📂 目录结构

```
system-knowledge-base-template/
├── SKILL.md                           # ✨ Skill 主文件
├── README.md                          # 📖 本文件
│
├── scripts/                           # 🔧 自动化脚本
│   ├── sync-user-manual.py            # 同步用户操作手册
│   └── validate-kb.py                 # 验证知识库规范性
│
├── references/                        # 📚 知识库核心文档
│   ├── README.md                      # 系统概述
│   ├── CHANGELOG.md                   # 升级日志
│   │
│   ├── requirements/                  # 【需求说明层】
│   │   ├── business-background.md     # 业务背景
│   │   ├── user-needs.md              # 用户需求
│   │   ├── use-cases.md               # 使用场景（待创建）
│   │   └── business-constraints.md    # 业务约束（待创建）
│   │
│   ├── functions/                     # 【功能说明层】
│   │   ├── function-overview.md       # 功能总览
│   │   ├── permission-system.md       # 权限体系
│   │   └── modules/                   # 功能模块（待创建）
│   │       ├── frontend/              # 前台模块
│   │       ├── backend/               # 后台模块
│   │       └── shared/                # 共享逻辑
│   │
│   ├── technical/                     # 【技术文档层】
│   │   ├── architecture/              # 架构说明（待创建）
│   │   │   ├── tech-architecture.md   # 技术架构
│   │   │   └── deployment.md          # 部署架构
│   │   └── data-models/               # 数据模型
│   │       ├── core-entities.md       # 核心实体
│   │       ├── data-dictionary.md     # 数据字典（待创建）
│   │       └── er-diagrams.md         # ER图（待创建）
│   │
│   └── appendix/                      # 【附录层】
│       ├── glossary.md                # 术语表
│       ├── faq.md                     # 常见问题（待创建）
│       └── templates/                 # 文档模板
│           ├── function-template.md   # 功能文档模板
│           └── requirement-template.md # 需求文档模板（待创建）
│
├── assets/                            # 📦 资源文件
│   ├── ui-design/                     # UI设计稿
│   │   └── README.md                  # 设计稿说明
│   └── user-manual-templates/         # 用户手册模板
│       └── manual-template.md         # 操作手册模板
│
└── user-manuals/                      # 📋 用户操作手册
    └── images/                        # 操作手册配图
```

---

## 📋 文档分层说明

### 1. 需求说明层 (requirements/)

**目标**：描述"为什么做"和"做什么"
**受众**：产品经理、项目实施人员

**必须包含**：
- ✅ 业务背景
- ✅ 用户需求
- ✅ 使用场景
- ✅ 业务约束

### 2. 功能说明层 (functions/)

**目标**：描述"怎么做"
**受众**：开发人员、产品经理、实施人员

**必须包含**：
- ✅ 功能总览
- ✅ 权限体系
- ✅ 功能模块详细说明

### 3. 技术文档层 (technical/)

**目标**：技术实现细节
**受众**：开发人员

**必须包含**：
- ✅ 技术架构
- ✅ 部署架构
- ✅ 数据模型

### 4. 附录层 (appendix/)

**目标**：参考信息
**受众**：所有人员

**必须包含**：
- ✅ 术语表
- ✅ FAQ
- ✅ 文档模板

---

## 🔄 自动同步用户操作手册

### 强制要求

**修改或添加功能文档时，必须同步创建或修改对应的用户操作手册。**

### 操作步骤

1. **修改功能文档**
   编辑 `references/functions/modules/` 下的文档

2. **检查需要同步的模块**
   ```bash
   python scripts/sync-user-manual.py --check
   ```

3. **生成操作手册**
   ```
   使用 user-manual-generator skill 为 [模块名] 生成操作手册
   ```

4. **验证操作手册**
   - 检查 `user-manuals/` 目录
   - 确认操作步骤准确性
   - 添加必要配图

---

## 🎨 UI设计稿管理

### 存储格式

使用 **Pencil (.pen)** 格式存储UI设计稿。

### 使用方式

```python
# 打开设计稿
mcp__pencil__open_document("assets/ui-design/system-design.pen")

# 获取节点
mcp__pencil__batch_get(patterns=["登录页面"])

# 获取截图
mcp__pencil__get_screenshot(nodeId="page_login")
```

详见 [assets/ui-design/README.md](assets/ui-design/README.md)

---

## 📝 升级日志管理

### 位置

[references/CHANGELOG.md](references/CHANGELOG.md)

### 更新时机

- ✅ 新增功能模块
- ✅ 修改核心业务逻辑
- ✅ 修复重大bug
- ✅ 调整数据模型
- ✅ 更新权限体系

### 格式规范

遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)

---

## ✅ 验证清单

创建或修改知识库后，使用此清单验证：

### 基础结构
- [ ] SKILL.md 存在且格式正确
- [ ] README.md 系统概述完整
- [ ] CHANGELOG.md 升级日志存在
- [ ] 目录结构符合规范

### 需求层
- [ ] business-background.md 业务背景完整
- [ ] user-needs.md 用户需求清晰
- [ ] use-cases.md 使用场景明确
- [ ] business-constraints.md 业务约束清楚

### 功能层
- [ ] function-overview.md 功能总览完整
- [ ] permission-system.md 权限体系详细
- [ ] 所有功能模块都有对应文档
- [ ] 所有功能文档都遵循模板

### 技术层
- [ ] tech-architecture.md 技术架构清晰
- [ ] deployment.md 部署方案明确
- [ ] core-entities.md 数据模型完整

### 附录层
- [ ] glossary.md 术语表完整
- [ ] faq.md FAQ实用
- [ ] templates/ 模板齐全

### 资源文件
- [ ] UI设计稿（.pen）存在
- [ ] 用户操作手册完整
- [ ] 操作手册配图充足

### 同步检查
- [ ] 所有功能模块都有对应操作手册
- [ ] 操作手册与功能文档保持同步
- [ ] 变更日志已更新

---

## 🔧 工具使用

### 验证知识库

```bash
# 验证当前知识库
python scripts/validate-kb.py

# 验证指定知识库
python scripts/validate-kb.py --path /path/to/kb

# 详细输出
python scripts/validate-kb.py --verbose
```

### 同步操作手册

```bash
# 检查需要同步的模块
python scripts/sync-user-manual.py --check

# 同步指定模块
python scripts/sync-user-manual.py --module booking

# 同步所有模块
python scripts/sync-user-manual.py --all
```

---

## 📚 相关 Skill

- **user-manual-generator**：根据功能文档生成用户操作手册
- **pencil-design-modifier**：修改 Pencil .pen 设计稿
- **pencil-to-html**：将 Pencil 设计稿转为 HTML

---

## 🤝 贡献指南

### 文档编写规范

1. **使用模板**：使用 `appendix/templates/` 下的模板
2. **保持分层**：不要混淆需求层、功能层、技术层
3. **文档粒度**：单个文档不超过 500 行
4. **及时同步**：修改功能文档后立即同步操作手册
5. **更新日志**：重要变更必须更新 CHANGELOG.md

### 命名规范

- 文件名：小写字母 + 连字符（kebab-case）
- 目录名：小写字母 + 连字符
- 中文文档使用中文文件名

---

## 📞 联系方式

- **模板维护者**：Claude
- **问题反馈**：GitHub Issues
- **使用咨询**：查看 [SKILL.md](SKILL.md)

---

## 📄 许可证

本模板采用 MIT 许可证。

---

**模板版本**：1.0.0
**最后更新**：2025-02-28
**维护者**：Claude
