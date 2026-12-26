# 🏛️ cutframe — Unified Dual-Engine Architecture (`docs/architecture.md`)

## Contents
- [1. Strategy and Adapter Pattern](#1-strategy-and-adapter-pattern)
- [2. Dual-Plane Persistence (Local vs Web Sandbox)](#2-dual-plane-persistence-local-vs-web-sandbox)
- [3. Style Engine Compatibility and Readiness Scoring](#3-style-engine-compatibility-and-readiness-scoring)
- [4. Complete Module Directory](#4-complete-module-directory)

---

## 1. Strategy and Adapter Pattern

```mermaid
flowchart LR
    PTR["6 Agent Pointers"] --> RULES[".agents/rules/AGENTS.md + ROUTING.md"]
    RULES --> A0["0. cutframe-planner\n(Readiness Gate + Engine Lock)"]
    A0 --> A1["1. cutframe-script"]
    A1 --> A2["2. cutframe-audio"]
    A2 --> A3C["3A. cutframe-code (HyperFrames)"]
    A1 --> A3A["3B. cutframe-ai (Google Flow / AI)"]
    A3C --> A4["4. cutframe-audit (--engine code|ai)"]
    A3A -. "Downloaded AI MP4" .-> A4
    A4 --> A5["5. cutframe-polish"]
    LIB["Shared library/\n(19 styles · TRAINING-DASHBOARD.md · dual sheets · 7 script frameworks)"] -.-> A0
    LIB -.-> A1
    LIB -.-> A3C
    LIB -.-> A3A
    B1["Tier B: skill-interact\n(state_manager.py)"] -.-> A0
    B2["Tier B: style-trainer\n(style_store.py)"] <--> LIB
```

## 2. Dual-Plane Persistence (Local vs Web Sandbox)
- **Plane 1 (Repository):** `skills/` (`7` Tier A), `.agents/skills/` (`3` Tier B), `library/` (shared video design styles, training dashboard, dual sheets & script frameworks), `platforms/` (`code/` & `ai/`), `schemas/` (`config.schema.json`, `project_state.schema.json`), and `governance/`.
- **Plane 2 (Local Coding Agents Only):** `~/Downloads/Cutframe User/cutframe/` (`reference/`, `outputs/`, `memory/`).
- **Web Sandboxes (`Gemini Web Tasks`, `Claude.ai`):** Skip Plane 2 completely and use Ask-in-Chat files & direct downloads.

## 3. Style Engine Compatibility and Readiness Scoring
- **Two-Field Engine Tagging:** Every style in `library/video-design-styles/` declares both `Supports: code | ai | both` and `Recommended: code | ai` (plus `Last Updated`). Distinct visual aesthetics are never forcibly merged (`vox-editorial` stays separate from `editorial-data-explainer`; `productivity-doodle` stays separate from `notebook-doodle-sketch`).
- **Automated 100-Point Dashboard (`TRAINING-DASHBOARD.md`):** Computed directly from disk evidence by `.agents/skills/style-trainer/engine/style_store.py` (`dashboard` / `sync-dashboard`). Styles scoring `85–100` with verified real-video contact sheets are flagged **Trained (`Safe to Use`)**; starter stubs (`0–49`) are flagged **Untrained (`Needs Training`)** so `cutframe-planner` warns users before production.

## 4. Complete Module Directory
- **Shared Base Library:** [library/video-design-styles/README.md](../library/video-design-styles/README.md) · [TRAINING-DASHBOARD.md](../library/video-design-styles/TRAINING-DASHBOARD.md) · [_new-style-template.md](../library/video-design-styles/_new-style-template.md) · [library/script-frameworks/README.md](../library/script-frameworks/README.md) · [_new-framework-template.md](../library/script-frameworks/_new-framework-template.md)
- **Isolated Platforms:** [platforms/README.md](../platforms/README.md) · [platforms/code/README.md](../platforms/code/README.md) · [platforms/ai/README.md](../platforms/ai/README.md) · [platforms/ai/google-flow/PLATFORM.md](../platforms/ai/google-flow/PLATFORM.md) · [_new-ai-platform-template.md](../platforms/ai/_new-ai-platform-template.md)
- **Tier A Skills:** [cutframe-planner](../skills/cutframe-planner/SKILL.md) · [cutframe-script](../skills/cutframe-script/SKILL.md) · [cutframe-audio](../skills/cutframe-audio/SKILL.md) · [cutframe-code](../skills/cutframe-code/SKILL.md) · [cutframe-ai](../skills/cutframe-ai/SKILL.md) · [cutframe-audit](../skills/cutframe-audit/SKILL.md) · [cutframe-polish](../skills/cutframe-polish/SKILL.md)
- **Tier B Internal Engines:** [skill-interact](../.agents/skills/skill-interact/SKILL.md) · [style-trainer](../.agents/skills/style-trainer/SKILL.md) · [self-heal](../.agents/skills/self-heal/SKILL.md)
- **Governance & State:** [governance/README.md](../governance/README.md) · [DECISION-LOG.md](../governance/cutframe/DECISION-LOG.md) · [OPERATING-STATE.md](../governance/cutframe/OPERATING-STATE.md)
