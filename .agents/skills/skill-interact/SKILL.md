---
name: skill-interact
description: "Internal inter-skill communication bus and engine-aware stage gatekeeper for cutframe. Coordinates optional handoffs (video-brief.json, project-state.json, 01-script.md, 02-design.md, 03-storyboard.md, project_spec.json, audit-report.json) across all 7 Tier A skills, branches cleanly between engine: code (cutframe-code) and engine: ai (cutframe-ai), auto-skips external TTS when voice_lock is true, enforces standalone-first fallback, and routes mandatory cutframe-audit gates. Use ONLY for internal pipeline handoffs between cutframe skills. Do NOT use directly for scriptwriting, audio mastering, HTML rendering, Flow prompts, or style training."
license: MIT (LICENSE.md)
metadata:
  version: "1.0.0"
  tier: internal-engine
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/cutframe
---

# skill-interact — Unified Handoff Bus & Engine Router

*Tier B internal engine skill (`.agents/skills/` ONLY — never copied into root `skills/`).*

## Core Responsibilities
1. **Engine-Aware Pipeline Routing (`video-brief.json`):**
   - Stage 0 (`cutframe-planner`) -> `00-video-plan.md` + `video-brief.json` *(locks `engine: code | ai`, `platform`, `voice_lock`)*
   - Stage 1 (`cutframe-script`) -> `01-script.md` + `script.txt` *(shared across BOTH engines)*
   - Stage 2 (`cutframe-audio`) -> Required for `engine: code` & silent `ai` clips; **auto-skipped** when `engine: ai` + `voice_lock: true`
   - Stage 3A (`cutframe-code`) when `engine: code` **OR** Stage 3B (`cutframe-ai`) when `engine: ai`
   - Stage 4 (`cutframe-audit --engine code|ai`) -> `audit-report.json` + Pass 1 & Pass 2 sheets
   - Stage 5 (`cutframe-polish`) -> chunk repair (`code`) or clip stitch (`ai`) + brand outro + thumbnail cover
2. **Stale-Stage & Approval Discipline:** Editing any approved stage marks downstream stages stale; never start stage `N+1` before stage `N` is approved.
3. **Standalone-First Fallback:** Any Tier A skill still runs cleanly solo when upstream files are absent.

## Workflows & State Engine
- [workflows/handoff-protocol.md](workflows/handoff-protocol.md)
- [workflows/audit-gates.md](workflows/audit-gates.md)
- **Deterministic State CLI:** `python -B .agents/skills/skill-interact/engine/state_manager.py init|status|check|approve|change|voice|platform` (schema: `schemas/project_state.schema.json`)
