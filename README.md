# 基于大模型的健康管理辅助诊疗系统

毕业设计项目。

## 文档

| 文档 | 说明 |
|---|---|
| [00-协作规范](docs/governance/00-协作规范.md) | 团队角色、文档分层、流程、共识、负责人要求台账 |
| [02-开发规范](docs/governance/02-开发规范.md) | 代码/接口/数据库/AI/Git 规范 |
| [05-项目总计划与进度](docs/management/05-项目总计划与进度.md) | 阶段、里程碑、进度日志 |
| [任务总览](docs/management/tasks/BACKLOG.md) | 任务卡与派发状态 |
| [01-产品调研与功能规划](docs/product/01-产品调研与功能规划.md) | 定位、角色、竞品、功能清单、RAG 主线 |
| [04-架构设计与迭代方法](docs/tech/04-架构设计与迭代方法.md) | 模块化单体、依赖方向、迭代路线 |
| [ADR](docs/tech/adr/README.md) · [Specs](docs/specs/README.md) | 决策记录与模块规格 |

文档站：`make docs` → http://localhost:8000

## 技术栈（暂定，待 TASK-002 确认）

- 后端：Java + Spring Boot（后端骨架已初始化，最终以技术方案为准）
- 前端：React + Vite + Ant Design
- 数据库：待定（PostgreSQL+pgvector / MySQL）

## 快速开始

```bash
docker compose up -d      # 若使用现有本地中间件配置
cd backend && ./mvnw spring-boot:run
cd frontend && pnpm dev
make docs
```
