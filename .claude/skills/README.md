# 团队技能包（.claude/skills）

## 一、角色激活（新会话）

新会话第一句直接说角色：`你是技术总监` / `你是产品经理` / `你是 Agent 开发工程师` / `你是后端开发工程师` / `你是前端开发工程师` / `你是测试工程师` / `你是代码审查员`。
主 Agent 先加载对应 `role-<role>` 技能 → 读取 `.claude/agents/<role>.md`（含该角色 SOP 与方法论）→ 以该角色工作；未声明默认主 Agent（技术负责人/调度）。

## 二、角色 → 技能包

| 角色 | 核心技能包（按需用 Skill 工具加载） |
|---|---|
| 技术总监 technical-director | writing-plans、dispatching-parallel-agents、subagent-driven-development、skill-creator、verification-before-completion、architecture、quality、security |
| 产品经理 product-manager | brainstorming、requirements-elicitation、interview-design、questionnaire-design、stakeholder-analysis、requirements-packager、requirements-prioritizer、acceptance-criteria-writer、architecture(pm-methodology)、prd、personas、competitive-analysis、process-mapping、prototype、user-interviews |
| Agent 开发 agent-developer | writing-plans、spring-boot-scaffolding、spring-data-jpa、rest-api-conventions、openapi-first、testing-pyramid、spring-boot-verification、test-driven-development、systematic-debugging、receiving-code-review、architecture、backend、database、api、quality、security、debug |
| 后端开发 backend-developer | rest-api-conventions、spring-data-jpa、spring-security-jwt、openapi-first、testing-pyramid、spring-boot-verification、test-driven-development、systematic-debugging、verification-before-completion、receiving-code-review、backend、database、api、quality、security、debug |
| 前端开发 frontend-developer | frontend-design、ui-ux-pro-max、systematic-debugging、verification-before-completion、receiving-code-review、frontend、api、quality、debug |
| 测试 tester | webapp-testing、testing-pyramid、api-contract-testing、spring-boot-verification、test-driven-development、systematic-debugging、verification-before-completion、testing、quality、debug |
| 代码审查 code-reviewer | requesting-code-review、spring-security-review、rest-api-conventions、spring-boot-verification、verification-before-completion、quality、security、testing |

> 项目约定（`docs/governance/02-开发规范.md`、`docs/governance/00-协作规范.md`）与技能通用建议冲突时，以项目约定为准（如禁用 Spring AI 等现成 Agent 框架）。

## 三、来源与许可

第三方技能来源（均为 MIT / 官方）：`obra/superpowers`、`anthropics/skills`、`rrezartprebreza/spring-boot-skills`、`45ck/business-analysis-skills`、`nextlevelbuilder/ui-ux-pro-max-skill`、`xiaobei930/cc-best`、`Piheros/product-skills`。详见 `THIRD_PARTY_NOTICES.md`、`_licenses/`。`role-*` 为项目自建。
