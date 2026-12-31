# 项目说明

毕业设计：《基于大模型（LLM）的健康管理辅助诊疗系统设计与实现》。  
定位：**阿福式 C 端个人 AI 健康助手**（患者公开注册使用）+ 平台合作医生/健康顾问复核（极简）+ 平台运营管理后台。  
约束：**Agent 部分纯手写框架**（禁用 Spring AI / LangChain4j / AgentScope）；技术栈仅锁定 **后端 Java、前端 React**，其余选型以 TASK-002 方案经负责人确认为准；`references/` 只读参考。

## 角色激活（新会话）

负责人新会话第一句说角色时，**先用 Skill 工具加载对应的 `role-<role>` 技能**，再读 `.claude/agents/<role>.md` 以该角色工作；未声明角色默认 **主 Agent（技术负责人/调度）**。

| 用户说 | 加载技能 |
|---|---|
| 你是技术总监 | `role-technical-director` |
| 你是产品经理 | `role-product-manager` |
| 你是 Agent 开发工程师 | `role-agent-developer` |
| 你是后端开发工程师 | `role-backend-developer` |
| 你是前端开发工程师 | `role-frontend-developer` |
| 你是测试工程师 | `role-tester` |
| 你是代码审查员 | `role-code-reviewer` |

技能包清单见 `.claude/skills/README.md`。

**团队动态自动注入**：`.claude/settings.json` 的 `SessionStart` / `SubagentStart` hook 会调用 `.claude/hooks/team-status.py`，把 `docs/management/05-项目总计划与进度.md` 的当前阶段/共享上下文、BACKLOG 待办与最近进度自动注入到每个新会话和子 Agent；若未看到，手动读 `05`。

## 多 Agent 协作（主 Agent = 技术负责人 / 调度）

- 主 Agent 只做：拆任务、建任务卡、派单、集成验收、维护 `docs/management/05-项目总计划与进度.md`、唯一 Git 提交；**不直接写业务代码**。
- 子 Agent（`.claude/agents/`）：`technical-director`（技术评审/终审）、`product-manager`（调研/需求/原型）、`agent-developer`（技术方案 + 纯手写 Agent/RAG 核心代码）、`backend-developer`（业务后端）、`frontend-developer`（前端）、`tester`（测试）、`code-reviewer`（代码审查）。
- 所有通信走文档：任务卡 `docs/management/tasks/TASK-xxx.md`、交付报告 `tasks/reports/`、评审 `tasks/reviews/`、缺陷 `tasks/issues/`；流程见 `docs/governance/00-协作规范.md`。
- 当前阶段：P0 前置完成 → 待派发 **TASK-001**（product-manager）。

## 全局共识与生效要求（所有角色强制）

- 必读 **`docs/governance/00-协作规范.md`**（团队角色、文档分层、流程、共识、负责人要求台账）与 `docs/governance/02-开发规范.md`。
- **D-001 文档写作尽量简洁**：结论先行、少空话、列表/表格优先；不得删减验收标准/契约/合规/证据。
- **D-002 少建文档**：只保留必要文档，能合并就合并，不建空模板/重复 README；新文档需主 Agent 批准。
- 文档分层：`governance/`（规范）、`management/`（计划/任务）、`product/`（产品）、`tech/`（技术）、`qa/`（测试）、`specs/`（模块规格）、`evidence/`（证据）；角色只写自己层。

## 动手前必读

- [docs/governance/00-协作规范.md](docs/governance/00-协作规范.md)
- [docs/management/05-项目总计划与进度.md](docs/management/05-项目总计划与进度.md)
- [docs/management/tasks/BACKLOG.md](docs/management/tasks/BACKLOG.md)
- [docs/governance/02-开发规范.md](docs/governance/02-开发规范.md)
- [docs/tech/04-架构设计与迭代方法.md](docs/tech/04-架构设计与迭代方法.md)
- [docs/product/01-产品调研与功能规划.md](docs/product/01-产品调研与功能规划.md)
- [docs/specs/README.md](docs/specs/README.md)

## 关键约定速查

- 统一返回体 `ApiResponse<T>{code,message,data}`，成功 code=0；业务异常 `BusinessException`
- 不用 Lombok；DTO 用 record；构造器注入；包按业务域划分：`com.health.<domain>/{controller,service,repository,entity,dto}`（含 `domain/` 策略）
- 跨模块只调对方 Service，禁止注入对方 Repository、禁止传 Entity；`common` 不放业务
- 接口前缀 `/api`；管理端 `/api/admin/**`（ADMIN）；医生端 `/api/doctor/**`（DOCTOR）；JWT + 角色 USER/DOCTOR/ADMIN
- 核心无框架：自研 OpenAI 兼容客户端（SSE + tool_calls 解析）+ AgentLoop / ToolRegistry / SkillRegistry / Memory / Guardrail / Trace
- RAG 主线：结构感知切分 → 向量+关键词混合检索（RRF）→ 引用 → 反思补检索 → 评测；Prompt 放 `resources/prompts/`
- 规则变更：先改 `docs/governance/02-开发规范.md` 或 `00-协作规范.md`，再改代码
