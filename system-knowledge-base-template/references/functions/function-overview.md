# 功能总览

> 功能说明层 | 面向开发人员、产品经理、项目实施人员

---

## 功能模块树

```
[系统名称]
├── 前台（用户端）
│   ├── 模块1（P0）
│   │   ├── 子功能1.1
│   │   └── 子功能1.2
│   ├── 模块2（P0）
│   └── 模块3（P1）
│
└── 后台（管理端）
    ├── 资源管理（P0）
    ├── 用户管理（P0）
    ├── 权限管理（P0）
    ├── 系统配置（P1）
    └── 统计报表（P1）
```

---

## 前台（用户端）模块

### 1. [模块名称]

> **优先级**：P0 | **用户角色**：[角色1, 角色2]

**功能定位**：
[一句话描述模块的核心价值]

**核心功能**：
- 功能点1：[简要描述]
- 功能点2：[简要描述]
- 功能点3：[简要描述]

**详细文档**：[modules/frontend/module-name.md](modules/frontend/module-name.md)

---

### 2. [模块名称]

> **优先级**：P1 | **用户角色**：[角色1]

**功能定位**：
[一句话描述模块的核心价值]

**核心功能**：
- 功能点1：[简要描述]
- 功能点2：[简要描述]

**详细文档**：[modules/frontend/module-name.md](modules/frontend/module-name.md)

---

## 后台（管理端）模块

### 1. [模块名称]

> **优先级**：P0 | **用户角色**：[管理员]

**功能定位**：
[一句话描述模块的核心价值]

**核心功能**：
- 功能点1：[简要描述]
- 功能点2：[简要描述]
- 功能点3：[简要描述]

**详细文档**：[modules/backend/module-name.md](modules/backend/module-name.md)

---

## 模块依赖关系

```
[模块A] ← 依赖 ─ [模块B]
    ↓
[模块C]
```

**依赖说明**：
- 模块B依赖模块A：[依赖原因]
- 模块C依赖模块A：[依赖原因]

---

## 功能索引

### 按用户角色查找

**[角色1，如"学生"]**：
- [模块1](modules/frontend/module1.md) - [简要说明]
- [模块2](modules/frontend/module2.md) - [简要说明]

**[角色2，如"管理员"]**：
- [模块3](modules/backend/module3.md) - [简要说明]
- [模块4](modules/backend/module4.md) - [简要说明]

---

### 按优先级查找

**P0 级功能（核心功能）**：
- [模块1](modules/frontend/module1.md) - [简要说明]
- [模块2](modules/backend/module2.md) - [简要说明]

**P1 级功能（重要功能）**：
- [模块3](modules/frontend/module3.md) - [简要说明]
- [模块4](modules/backend/module4.md) - [简要说明]

**P2 级功能（可选功能）**：
- [模块5](modules/frontend/module5.md) - [简要说明]

---

### 按功能类型查找

**核心业务功能**：
- [模块列表]

**管理配置功能**：
- [模块列表]

**统计分析功能**：
- [模块列表]

---

## 共享逻辑

### 通用业务规则
详见 [modules/shared/common-rules.md](modules/shared/common-rules.md)
- 规则类别1：[简要说明]
- 规则类别2：[简要说明]

### 通用数据模型
详见 [../technical/data-models/core-entities.md](../technical/data-models/core-entities.md)
- 核心实体：[实体列表]

### 通用业务流程
详见 [modules/shared/workflows.md](modules/shared/workflows.md)
- 流程1：[简要说明]
- 流程2：[简要说明]

---

## 平台特性

### 可配置性
[描述系统的可配置能力]

### 扩展性
[描述系统的扩展能力]

### 灵活性
[描述系统的灵活程度]

---

## 开发优先级

### 第一阶段（MVP）
**目标**：[阶段目标]
**功能模块**：
- ✅ [模块1] - [预计完成时间]
- ✅ [模块2] - [预计完成时间]
- ✅ [模块3] - [预计完成时间]

### 第二阶段
**目标**：[阶段目标]
**功能模块**：
- 🔮 [模块4] - [预计完成时间]
- 🔮 [模块5] - [预计完成时间]

### 第三阶段
**目标**：[阶段目标]
**功能模块**：
- 🔮 [模块6] - [预计完成时间]
- 🔮 [模块7] - [预计完成时间]

---

## 相关文档

- [权限体系](permission-system.md) - 角色和权限定义
- [需求说明](../requirements/user-needs.md) - 功能对应的需求
- [数据模型](../technical/data-models/core-entities.md) - 数据表设计
- [技术架构](../technical/architecture/tech-architecture.md) - 技术选型

---

**文档版本**：1.0.0
**最后更新**：YYYY-MM-DD
**维护者**：[维护者姓名]
