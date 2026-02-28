# PM-Skill

产品经理技能工具集 - Claude Code 专用技能库

## 项目简介

PM-Skill 是一套专为产品经理工作流程设计的 Claude Code 技能集合，涵盖设计稿转换、设计文件修改、用户手册生成和知识库管理等核心场景，帮助产品经理提升工作效率。

## 包含技能

### 🎨 pencil-to-html

将 Pencil .pen 设计稿转换为像素级精确的 HTML/CSS 页面。

**适用场景：**
- 需要将 Pencil 设计稿快速转换为可用的 HTML 原型
- 实现设计稿的高保真还原
- 生成符合设计规范的前端代码

**核心能力：**
- 精确还原设计稿布局和样式
- 自动处理 Tailwind CSS 类名
- 响应式设计支持
- 避免常见布局错误

### ✏️ pencil-design-modifier

Pencil .pen 设计文件修改的最佳实践指南。

**适用场景：**
- 批量修改设计稿颜色或属性
- 添加设计变量或组件
- 解决设计稿修改后内容不显示的问题

**核心能力：**
- 颜色批量替换
- 属性批量修改
- 设计变量管理
- 常见问题排查

### 📚 user-manual-generator

根据系统知识库自动生成面向用户的操作手册。

**适用场景：**
- 为系统生成用户操作手册
- 按角色生成不同版本的操作指南
- 创建通俗易懂的使用说明

**核心能力：**
- 自动提取知识库内容
- 按角色生成定制化手册
- 简洁精准的用词
- 适合小白用户阅读

### 📋 system-knowledge-base-template

系统平台知识库规范模板，用于创建或改造知识库。

**适用场景：**
- 创建新系统知识库
- 规范现有知识库格式
- 建立统一的知识管理体系

**核心能力：**
- 标准化的知识库结构
- 规范的文档格式
- 易于维护和扩展

## 目录结构

```
PM-Skill/
├── pencil-to-html/              # Pencil 设计稿转 HTML
│   ├── skill.md                 # 技能定义和使用指南
│   ├── references/              # 参考文档
│   └── README.md
├── pencil-design-modifier/      # Pencil 设计文件修改
│   ├── SKILL.md                 # 技能定义和最佳实践
│   └── README.md
├── user-manual-generator/       # 用户手册生成器
│   ├── SKILL.md                 # 技能定义
│   ├── references/              # 参考文档
│   ├── scripts/                 # 脚本工具
│   ├── user-manuals/            # 生成的手册示例
│   └── README.md
├── system-knowledge-base-template/  # 知识库模板
│   ├── SKILL.md                 # 技能定义
│   ├── references/              # 参考文档
│   └── README.md
└── README.md                    # 本文件
```

## 安装方法

### 前置要求

- Claude Code CLI 已安装
- Git 已安装

### 安装步骤

1. **克隆仓库**

```bash
git clone <your-repository-url>
cd PM-Skill
```

2. **创建符号链接到 Claude 技能目录**

**Windows (以管理员身份运行):**

```bash
# 创建符号链接
mklink /D C:\Users\<YourUsername>\.claude\skills\pencil-to-html D:\Ai\PM-Skill\pencil-to-html
mklink /D C:\Users\<YourUsername>\.claude\skills\pencil-design-modifier D:\Ai\PM-Skill\pencil-design-modifier
mklink /D C:\Users\<YourUsername>\.claude\skills\user-manual-generator D:\Ai\PM-Skill\user-manual-generator
mklink /D C:\Users\<YourUsername>\.claude\skills\system-knowledge-base-template D:\Ai\PM-Skill\system-knowledge-base-template
```

**Linux/macOS:**

```bash
# 创建符号链接
ln -s /path/to/PM-Skill/pencil-to-html ~/.claude/skills/pencil-to-html
ln -s /path/to/PM-Skill/pencil-design-modifier ~/.claude/skills/pencil-design-modifier
ln -s /path/to/PM-Skill/user-manual-generator ~/.claude/skills/user-manual-generator
ln -s /path/to/PM-Skill/system-knowledge-base-template ~/.claude/skills/system-knowledge-base-template
```

3. **验证安装**

```bash
# 检查符号链接是否创建成功
ls -la ~/.claude/skills/ | grep -E "pencil|user-manual|system-knowledge"

# 或在 Claude Code 中查看可用技能
claude skill list
```

## 使用方法

在 Claude Code 中，这些技能会根据您的需求自动触发。您也可以明确指定使用某个技能：

### 示例用法

**pencil-to-html:**
```
请将这个 Pencil 设计稿转换为 HTML 页面
```

**pencil-design-modifier:**
```
帮我批量修改这个 Pencil 设计文件中的颜色
```

**user-manual-generator:**
```
根据这个系统的知识库生成用户操作手册
```

**system-knowledge-base-template:**
```
帮我创建一个XX系统的知识库，按照规范格式组织
```

## 技能详细说明

每个技能都有详细的文档，请查看各技能目录下的 `skill.md` 或 `SKILL.md` 文件：

- [pencil-to-html 使用指南](./pencil-to-html/skill.md)
- [pencil-design-modifier 最佳实践](./pencil-design-modifier/SKILL.md)
- [user-manual-generator 使用说明](./user-manual-generator/SKILL.md)
- [system-knowledge-base-template 模板规范](./system-knowledge-base-template/SKILL.md)

## 更新日志

### v1.0.0 (2026-02-28)
- 初始版本发布
- 包含 4 个核心技能
- 统一目录结构和符号链接管理

## 贡献指南

欢迎贡献新技能或改进现有技能！

1. Fork 本仓库
2. 创建您的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

### 技能开发规范

创建新技能时，请确保包含以下文件：

```
skill-name/
├── SKILL.md          # 必需：技能定义和使用指南
├── README.md         # 必需：技能说明文档
├── references/       # 可选：参考文档和资源
└── scripts/          # 可选：辅助脚本
```

SKILL.md 格式要求：

```markdown
---
name: skill-name
description: |
  技能描述和使用场景
---

# 技能标题

详细的使用指南和最佳实践...
```

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 联系方式

如有问题或建议，请通过以下方式联系：

- 提交 Issue
- 发起 Discussion
- Pull Request

## 致谢

感谢所有为这个技能集合做出贡献的开发者和产品经理！

---

**Made with ❤️ for Product Managers**
