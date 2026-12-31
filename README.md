# 基于大模型的健康管理辅助诊疗系统

毕业设计项目。

## 文档

| 文档 | 说明 |
|---|---|
| [产品调研与功能规划](docs/01-产品调研与功能规划.md) | 竞品分析、GitHub 同类项目、功能模块与阶段规划 |
| [开发规范](docs/02-开发规范.md) | 包结构、命名、接口、错误码、数据库、AI 接入、Git 与协作约定 |
| [项目前置准备清单](docs/03-项目前置准备清单.md) | 动工前待办事项与工具清单 |
| [架构设计与迭代方法](docs/04-架构设计与迭代方法.md) | 模块化单体、高内聚低耦合规则、扩展点、垂直切片迭代路线 |
| [项目总计划与进度](docs/05-项目总计划与进度.md) | 生命周期阶段、里程碑、甘特图、风险登记、进度日志（**每次先看这个**） |
| [规格说明（Specs）](docs/specs/README.md) | 每个模块的 spec / design / tasks 模板与生命周期 |
| [架构决策记录（ADR）](docs/adr/README.md) | 重大决策记录 |

文档站：`make docs` 后访问 http://localhost:8000 。

## 技术栈

- 后端：Java 25 + Spring Boot 4.2.1 + Spring Data JPA + MySQL 8.4 + Maven
- 前端：React 19 + TypeScript + Vite 8 + Ant Design 6 + ECharts
- 数据库：MySQL 8.4（Docker）

## 目录结构

```
project/
├── docker-compose.yml   # MySQL 8.4
├── Makefile             # 常用开发命令（make help 查看）
├── mkdocs.yml           # 文档站配置
├── .env.example         # 环境变量示例（复制为 .env）
├── backend/             # Spring Boot 后端（端口 8080）
├── frontend/            # React 前端（端口 5173，/api 代理到 8080）
├── sql/                 # 数据库脚本（阶段 1 起维护 schema.sql）
├── docs/                # 文档、specs、adr、evidence
└── .github/             # Issue/PR 模板、CI
```

## 快速开始

```bash
cp .env.example .env     # 按需修改；至少填入 LLM_API_KEY（不填不影响除 AI 外的功能）
make db-up               # 启动 MySQL（库 health_db，health / health123456）
make backend             # 启动后端 http://localhost:8080
make frontend            # 启动前端 http://localhost:5173
make docs                # 启动文档站 http://localhost:8000
```

其他命令：`make help`。验证后端：`curl http://localhost:8080/api/system/health`。

## 大模型配置

通过环境变量覆盖（默认值见 `backend/src/main/resources/application.yml`）：`LLM_BASE_URL`、`LLM_API_KEY`、`LLM_MODEL`。
