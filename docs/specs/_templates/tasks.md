# 任务清单：<模块名称>

| 字段 | 内容 |
|---|---|
| 编号 | NNN-module-name |
| 状态 | Draft |
| 关联设计 | `design.md` |
| 最后更新 | YYYY-MM-DD |

> 状态：TODO / DOING / DONE / BLOCKED

## 任务列表

| 编号 | 任务 | 依赖 | 预估(h) | 状态 | 验收/备注 |
|---|---|---|---|---|---|
| T-01 | 建表 + 实体 + Repository | | 2 | TODO | |
| T-02 | Service 业务逻辑 | T-01 | | TODO | |
| T-03 | Controller + DTO | T-02 | | TODO | |
| T-04 | 单元测试 / 集成测试 | T-02 | | TODO | |
| T-05 | 前端页面与联调 | T-03 | | TODO | |
| T-06 | 文档更新 + 截图存档 | T-05 | | TODO | |

## 完成定义（DoD）

- [ ] 代码实现通过构建（后端 `./mvnw test`，前端 `pnpm build`）
- [ ] 单元测试覆盖核心逻辑，集成测试跑通主流程
- [ ] 接口契约与 `docs/tech/10-接口设计.md` / Swagger 一致
- [ ] 数据库变更已同步到 `sql/schema.sql`（如有）
- [ ] 截图、测试结果存入 `docs/evidence/`
- [ ] `spec.md` / `design.md` / `tasks.md` 状态更新为 Done
