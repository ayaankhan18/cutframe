---
name: self-heal
description: "Internal Two-Tier invariant guard, library integrity checker, AST verifier, and runtime diagnostic recovery skill for cutframe. Lives strictly inside .agents/skills/ to detect Tier A/Tier B boundary leaks, missing skills.json bridges, SemVer or LICENSE drift across all 10 skills, Windows UTF-8 BOM issues, and Python syntax errors. Use ONLY for repository health verification and invariant repair. Do NOT use for video scripting, audio mastering, HTML rendering, Flow prompts, or MP4 auditing."
license: MIT (LICENSE.md)
metadata:
  version: "1.0.0"
  tier: internal-engine
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/cutframe
---

# self-heal — Cutframe Two-Tier & Library Invariant Guard

*Tier B internal engine skill (`.agents/skills/` ONLY — never copied into root `skills/`).*

## Invariants Enforced
1. **Strict Two-Tier Boundary (`7 Tier A + 3 Tier B`):** Tier A (`cutframe-planner`, `cutframe-script`, `cutframe-audio`, `cutframe-code`, `cutframe-ai`, `cutframe-audit`, `cutframe-polish`) live strictly in `skills/`; Tier B (`skill-interact`, `style-trainer`, `self-heal`) live strictly in `.agents/skills/`. Zero cross-copying.
2. **Shared Base Library & Platforms:** `library/video-design-styles/`, `library/video-design-sheets/`, `library/script-frameworks/`, `platforms/code/`, and `platforms/ai/` are intact and bridged via `.agents/skills.json`.
3. **Unified Parity & AST:** All 10 `VERSION` files + `README.md` badge + `.claude-plugin/plugin.json` align at `1.0.0`; all 11 `LICENSE.md` files (root + 10 skills) are byte-identical; every Python script AST-parses cleanly.

## Workflow
- Follow [workflows/invariant-check.md](workflows/invariant-check.md) and run `python -B scripts/self_heal.py` + `python -B scripts/dev_mode.py release-check`.
