# 技术设计：<模块名称>

| 字段 | 内容 |
|---|---|
| 编号 | NNN-module-name |
| 状态 | Draft |
| 关联需求 | `spec.md` |
| 最后更新 | YYYY-MM-DD |

## 1. 设计概述

- 模块职责：
- 与其它模块的关系：

## 2. 模块与包结构

```
com.health.<domain>
├── controller/
├── service/
├── repository/
├── entity/
└── dto/
```

| 类/文件 | 职责 |
|---|---|
| | |

## 3. 数据模型

### 3.1 表结构

| 表名 | 说明 |
|---|---|
| | |

```sql
-- 建表语句（定稿后同步到 sql/schema.sql）
```

### 3.2 枚举与字典

| 枚举 | 取值 | 说明 |
|---|---|---|
| | | |

## 4. 接口设计

> 遵循 `02-开发规范`：统一 `ApiResponse`、错误码、分页 `PageResult`。

| 方法 | 路径 | 权限 | 说明 |
|---|---|---|---|
| GET | /api/xxx | 登录 | |

### 4.1 接口详情：<名称>

- 请求参数 / 请求体示例：

```json
{}
```

- 响应示例：

```json
{ "code": 0, "message": "success", "data": {} }
```

- 错误码：

| code | 场景 |
|---|---|
| | |

## 5. 核心流程

```mermaid
sequenceDiagram
  participant U as 用户
  participant C as Controller
  participant S as Service
  participant D as DB
  U->>C: 请求
  C->>S: 调用
  S->>D: 读写
```

## 6. AI 设计（如适用）

- Prompt 模板文件与变量：
- 输入/输出 JSON Schema：
- 安全护栏（急症关键词、免责声明、内容过滤）：
- 降级与重试策略：
- 调用日志与成本统计：

## 7. 权限与安全

- 角色与接口权限：
- 数据归属校验：
- 敏感数据处理：

## 8. 测试要点

- 单元测试：
- 集成测试：
- 手工验证步骤：

## 9. 风险与备选方案

| 风险 | 影响 | 备选方案 |
|---|---|---|
| | | |

## 10. 变更记录

| 日期 | 版本 | 变更内容 | 变更人 |
|---|---|---|---|
| | v0.1 | 初稿 | |
