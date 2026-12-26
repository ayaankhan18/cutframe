# cutframe — Agent Entry Pointer (`AGENTS.md`)

> **Single Source of Truth:** All canonical rules live in [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md).

1. Read [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md).
2. Open [ROUTING.md](ROUTING.md) to dispatch to the single matching Tier A skill under `skills/` (coordinated by Tier B `.agents/skills/`).
3. On local coding agents, scan `~/Downloads/Cutframe User/cutframe/reference/` via `python -B scripts/bridge_user_workspace.py scan` and confirm before binding.
