#!/usr/bin/env python3
"""Claude Code hook：把最新团队动态注入到新会话 / 子 Agent 启动上下文。

用法：
  team-status.py session   # SessionStart：plain stdout 注入上下文
  team-status.py subagent  # SubagentStart：从 stdin 读事件 JSON，输出 additionalContext JSON
"""
import json
import os
import subprocess
import sys
from datetime import datetime

ROOT = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()


def read(rel):
    path = os.path.join(ROOT, rel)
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return ""


def extract_plan():
    """取 05 中 当前阶段 + 团队共享上下文（## 1 到 ## 2 之间）"""
    text = read("docs/management/05-项目总计划与进度.md")
    lines = text.splitlines()
    out, on = [], False
    for ln in lines:
        if ln.startswith("## 1. 当前阶段"):
            on = True
            continue
        if on and ln.startswith("## 2. 里程碑"):
            break
        if on:
            out.append(ln)

    # 最近 2 条进度日志
    recent, log_on = [], False
    for ln in lines:
        if ln.startswith("## 4. 进度日志"):
            log_on = True
            continue
        if log_on and ln.startswith("## "):
            break
        if log_on and ln.strip().startswith("|"):
            if set(ln.replace("|", "").replace("-", "").strip()) <= {" "}:
                continue
            recent.append(ln)
    # drop table header
    recent = recent[2:] if len(recent) > 2 else recent[-2:]
    recent = recent[-2:]

    return "\n".join(out).strip(), recent


def extract_ready_tasks():
    text = read("docs/management/tasks/BACKLOG.md")
    rows = []
    for ln in text.splitlines():
        if ln.startswith("|") and ("READY" in ln or "IN_PROGRESS" in ln):
            rows.append(ln.strip())
    return rows


def branch_info():
    try:
        br = subprocess.run(["git", "-C", ROOT, "rev-parse", "--abbrev-ref", "HEAD"],
                            capture_output=True, text=True, timeout=3).stdout.strip()
        st = subprocess.run(["git", "-C", ROOT, "status", "--porcelain"],
                            capture_output=True, text=True, timeout=3).stdout.strip()
        n = len([x for x in st.splitlines() if x.strip()])
        return f"分支 {br or '?'} · 未提交变更 {n} 个文件"
    except Exception:
        return ""


def build_context():
    plan, recent = extract_plan()
    ready = extract_ready_tasks()
    parts = []
    parts.append("【团队动态 · SessionStart/SubagentStart hook 自动注入】")
    parts.append("时间：" + datetime.now().strftime("%Y-%m-%d %H:%M") + " · " + branch_info())
    parts.append("说明：以下来自 docs/management/05-项目总计划与进度.md 与 BACKLOG.md；若与实际文档冲突，以文档为准。")
    parts.append("")
    parts.append("== 当前阶段与团队共享上下文 ==")
    parts.append(plan or "（未找到 05 项目总计划与进度，请检查）")
    if ready:
        parts.append("")
        parts.append("== 待派发/进行中任务（BACKLOG）==")
        parts.extend(ready)
    if recent:
        parts.append("")
        parts.append("== 最近进度 ==")
        parts.extend(recent)
    parts.append("")
    parts.append("开工规则：先读 CLAUDE.md + docs/governance/00-协作规范.md（含 D-001 简洁写作、D-002 少建文档）；"
                 "角色激活时按 role-* 技能执行；任务凭 docs/management/tasks/TASK-xxx.md；"
                 "交付报告开头写「结论摘要（给团队，3~5 条）」。")
    return "\n".join(parts)[:9500]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "session"
    ctx = build_context()
    if mode == "subagent":
        try:
            event = json.loads(sys.stdin.read() or "{}")
        except Exception:
            event = {}
        agent = event.get("agent_type") or "subagent"
        ctx = f"你作为子 Agent（{agent}）启动。\n\n" + ctx
        print(json.dumps({
            "hookSpecificOutput": {
                "hookEventName": "SubagentStart",
                "additionalContext": ctx
            }
        }, ensure_ascii=False))
    else:
        print(ctx)


if __name__ == "__main__":
    main()
