# 项目说明

毕业设计：基于大模型的健康管理辅助诊疗系统。技术栈 Spring Boot 4.2.1 (Java 25, JPA) + MySQL 8.4 (Docker) + React 19 + Vite 8 + Ant Design 6。

## 动手前必读

- [docs/05-项目总计划与进度.md](docs/05-项目总计划与进度.md) —— **总计划与进度台账：每次会话先读，结束后更新进度日志**
- [docs/02-开发规范.md](docs/02-开发规范.md) —— 所有代码必须遵守的约定（包结构、命名、接口返回体、错误码、数据库、AI 接入、Git、协作方式）
- [docs/04-架构设计与迭代方法.md](docs/04-架构设计与迭代方法.md) —— 模块化单体、模块依赖方向、高内聚低耦合规则、扩展点、垂直切片迭代路线
- [docs/01-产品调研与功能规划.md](docs/01-产品调研与功能规划.md) —— 功能范围与开发阶段
- [docs/specs/README.md](docs/specs/README.md) —— 每个功能模块开发前先写 spec/design/tasks
- [docs/adr/README.md](docs/adr/README.md) —— 重大架构决策记 ADR
- [README.md](README.md) —— 环境启动方式（make db-up / backend / frontend / docs）

## 关键约定速查

- 统一返回体 `ApiResponse<T>{code,message,data}`，成功 code=0；业务异常抛 `BusinessException`
- 不用 Lombok；DTO 用 record；构造器注入
- 包按业务域划分：`com.health.<domain>/{controller,service,domain,repository,entity,dto}`；跨模块只能调对方 Service，禁止注入对方 Repository 或传 Entity
- 模块依赖方向见 04 文档；禁止循环依赖；`common` 不放业务
- 接口前缀 `/api`，管理端 `/api/admin/**`；JWT + 角色 USER/DOCTOR/ADMIN
- 大模型统一走 `llm` 域封装，Prompt 放 `resources/prompts/`，流式用 SSE
- 规则有变化：先改 `docs/02-开发规范.md`，再改代码
