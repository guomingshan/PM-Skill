# [系统名称] 知识库

> 版本：1.0.0 | 最后更新：YYYY-MM-DD

## 系统定位

**[一句话描述系统的核心价值]**

[系统名称] 是为 [目标用户] 提供的 [系统类型]，核心价值是 [核心价值主张]。

## 目标用户

- **主要用户**：[用户群体1] - [使用场景]
- **次要用户**：[用户群体2] - [使用场景]
- **管理用户**：[管理员群体] - [管理场景]

## 核心功能

```
[系统名称]
├── 前台（用户端）
│   ├── 功能模块1
│   ├── 功能模块2
│   └── 功能模块3
│
└── 后台（管理端）
    ├── 管理模块1
    ├── 管理模块2
    └── 系统配置
```

详见 [功能总览](functions/function-overview.md)

## 业务价值

### 核心价值
- **价值点1**：[具体描述]
- **价值点2**：[具体描述]
- **价值点3**：[具体描述]

### 预期收益
- 效率提升：[量化指标]
- 成本降低：[量化指标]
- 用户体验：[定性描述]

## 技术架构

**技术栈**：
- 前端：[技术栈]
- 后端：[技术栈]
- 数据库：[数据库类型]
- 部署：[部署方式]

详见 [技术架构](technical/architecture/tech-architecture.md)

## 快速导航

### 按角色查看

**开发人员**：
- [技术架构](technical/architecture/tech-architecture.md)
- [数据模型](technical/data-models/core-entities.md)
- [功能模块](functions/function-overview.md)

**产品经理**：
- [业务背景](requirements/business-background.md)
- [用户需求](requirements/user-needs.md)
- [功能总览](functions/function-overview.md)
- [权限体系](functions/permission-system.md)

**项目实施人员**：
- [使用场景](requirements/use-cases.md)
- [用户操作手册](../user-manuals/)
- [常见问题](appendix/faq.md)

### 按主题查看

**了解需求**：
- [业务背景](requirements/business-background.md) - 为什么做这个系统
- [用户需求](requirements/user-needs.md) - 用户需要什么
- [使用场景](requirements/use-cases.md) - 典型使用场景

**了解功能**：
- [功能总览](functions/function-overview.md) - 功能模块概览
- [权限体系](functions/permission-system.md) - 角色和权限
- [前台模块](functions/modules/frontend/) - 用户端功能
- [后台模块](functions/modules/backend/) - 管理端功能

**技术实现**：
- [技术架构](technical/architecture/tech-architecture.md) - 技术选型和架构
- [部署架构](technical/architecture/deployment.md) - 部署方案
- [核心实体](technical/data-models/core-entities.md) - 数据表设计
- [数据字典](technical/data-models/data-dictionary.md) - 枚举和码表

**参考信息**：
- [术语表](appendix/glossary.md) - 术语和缩写
- [常见问题](appendix/faq.md) - FAQ
- [变更日志](CHANGELOG.md) - 版本历史

## 文档分层

### 需求说明层 (requirements/)
描述"为什么做"和"做什么"，面向产品经理和实施人员。

### 功能说明层 (functions/)
描述"怎么做"，面向开发人员、产品经理、实施人员。

### 技术文档层 (technical/)
技术实现细节，面向开发人员。

### 附录层 (appendix/)
参考信息和工具文档。

## 使用方式

### 查询信息
```
示例：系统有哪些功能？
→ 查看 functions/function-overview.md

示例：学生的权限是什么？
→ 查看 functions/permission-system.md

示例：预约流程是怎样的？
→ 查看 functions/modules/frontend/booking.md
```

### 修改文档
1. 定位到对应文档
2. 按照文档模板格式修改
3. 更新 CHANGELOG.md
4. 如果修改功能文档，**必须**同步更新用户操作手册

### 添加新功能模块
1. 在 `functions/modules/` 下创建新文档
2. 使用 `appendix/templates/function-template.md` 模板
3. 更新 `functions/function-overview.md` 索引
4. 生成对应的用户操作手册
5. 更新 CHANGELOG.md

## 相关资源

- **UI设计稿**：`../assets/ui-design/` - Pencil设计文件
- **用户操作手册**：`../user-manuals/` - 面向最终用户的操作指南
- **变更日志**：[CHANGELOG.md](CHANGELOG.md) - 版本更新记录

## 联系方式

- **产品负责人**：[姓名] - [邮箱]
- **技术负责人**：[姓名] - [邮箱]
- **文档维护**：[姓名] - [邮箱]

---

**文档版本**：1.0.0
**最后更新**：YYYY-MM-DD
**维护者**：[维护者姓名]
