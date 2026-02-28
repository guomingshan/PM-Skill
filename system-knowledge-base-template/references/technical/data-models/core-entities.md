# 核心实体

> 技术文档层 | 面向开发人员

---

## 核心实体关系图

```
user (用户) 1:N order (订单)
    │               │
    │               │ 1:1
    │               ▼
    │        payment (支付)
    │
    │ 1:1
    ▼
profile (用户资料)

product (产品) 1:N order_item (订单项)
category (分类) 1:N product (产品)
```

---

## 一、用户 (user)

**描述**：[实体描述]

| 字段名 | 类型 | 长度 | 必填 | 索引 | 说明 |
|--------|------|------|------|------|------|
| id | String | 32 | ✅ | PK | 用户ID（UUID） |
| username | String | 50 | ✅ | UQ | 用户名 |
| email | String | 100 | ✅ | UQ | 邮箱 |
| phone | String | 20 | ❌ | IDX | 手机号 |
| password_hash | String | 255 | ✅ | - | 密码哈希 |
| role | Enum | - | ✅ | IDX | 角色 |
| status | Enum | - | ✅ | IDX | 状态 |
| created_at | DateTime | - | ✅ | - | 创建时间 |
| updated_at | DateTime | - | ✅ | - | 更新时间 |

### 枚举值说明

**role（角色）**
- `USER`：普通用户
- `ADMIN`：管理员
- `SUPER_ADMIN`：超级管理员

**status（状态）**
- `ACTIVE`：激活
- `INACTIVE`：未激活
- `BANNED`：封禁

---

## 二、[实体名称]

**描述**：[实体描述]

| 字段名 | 类型 | 长度 | 必填 | 索引 | 说明 |
|--------|------|------|------|------|------|
| id | String | 32 | ✅ | PK | [说明] |
| [字段名] | [类型] | [长度] | [必填] | [索引] | [说明] |

---

## 索引设计

### 单表索引

**user 表**
- PRIMARY KEY (id)
- UNIQUE INDEX uk_username (username)
- UNIQUE INDEX uk_email (email)
- INDEX idx_role_status (role, status)

**[其他表]**
- [索引说明]

### 复合索引
- [复合索引说明]

---

## 数据完整性约束

### 约束规则

1. **业务约束**
   - [约束描述]

2. **状态流转约束**
   - [约束描述]

3. **唯一性约束**
   - [约束描述]

---

## 数据字典

### 常用前缀说明

**ID前缀**
- `USR`：用户（User）
- `ORD`：订单（Order）
- `PRD`：产品（Product）

**状态码**
- [状态码说明]

---

## 相关模块

- [功能模块1](../../functions/modules/module1.md) - [说明]
- [功能模块2](../../functions/modules/module2.md) - [说明]

---

**文档版本**：1.0.0
**最后更新**：YYYY-MM-DD
**维护者**：[维护者姓名]
