# 基于大模型的健康管理辅助诊疗系统

> 毕业设计项目文档中心

## 项目简介

面向个人与家庭的 AI 健康管家：健康档案与指标监测、AI 智能问诊与分诊、体检报告解读、知识库问答、慢病管理、预约挂号，以及配套的管理后台。

**技术栈**：Java 25 · Spring Boot 4.2.1 · Spring Data JPA · MySQL 8.4 · React 19 · Vite 8 · Ant Design 6 · ECharts 6

## 文档导航

| 文档 | 内容 |
|---|---|
| [产品调研与功能规划](01-产品调研与功能规划.md) | 竞品调研、GitHub 同类项目、功能模块规划、代码量预估 |
| [开发规范](02-开发规范.md) | 项目"宪法"：包结构、命名、接口、错误码、数据库、AI 接入、Git 与协作约定 |
| [项目前置准备清单](03-项目前置准备清单.md) | 动工前要完成的事项、风险与 GitHub 工具清单 |
| [规格说明（Specs）使用指南](specs/README.md) | 每个模块的 spec / design / tasks 怎么写、怎么流转 |

## 本地开发

```bash
make db-up       # 启动 MySQL 8.4（Docker）
make backend     # 启动后端（http://localhost:8080）
make frontend    # 启动前端（http://localhost:5173）
make docs        # 启动本文档站（http://localhost:8000）
```
