# Cutframe — Code-Video Runtime Adapters (`platforms/code/README.md`)

All `cutframe-code` runs enforce the **Common Art-Director Rules** ([../../skills/cutframe-code/references/common-execution-rules.md](../../skills/cutframe-code/references/common-execution-rules.md)), then load **exactly one** runtime adapter below:

| Runtime Environment | Adapter File | Persistence / Workspace | Key Platform Adaptation |
|---|---|---|---|
| **Gemini Web Tasks** | [gemini-web-tasks.md](gemini-web-tasks.md) | Ask-in-Chat attachments & downloads (no Plane 2) | Linux sandbox Node 22 + `~/.cache/hf-browser/chrome-headless-shell`, strict ~90s chunking |
| **Claude.ai (Code Execution)** | [claude-web.md](claude-web.md) | `/home/claude/` scratch + chat downloads (no Plane 2) | Portable execution, `--break-system-packages` bootstrap, chunked renders, `.md` download offer |
| **Local Coding Agents** *(Antigravity, Claude Code, Cursor, Codex, Gemini CLI, Copilot)* | [local-coding-agents.md](local-coding-agents.md) | Plane 2 at `~/Downloads/Cutframe User/cutframe/` | Cross-platform Windows/macOS/Linux paths, Scan-Then-Confirm dropzone, live `npx hyperframes preview` |
