# Architecture Decision Log (`governance/cutframe/DECISION-LOG.md`)

## ADR-001 — Cross-Agent Portable Foundation
- **Date:** `2026-12-26`
- **Status:** Accepted
- **Decision:** Adopted `surface: both` (Local Coding Agents + Code-Executing Web Sandboxes) with thin entry pointers for `antigravity`, `claude`, `cursor`, `codex`, `gemini`, and `copilot`, plus Plane 2 local dropzone (`~/Downloads/Cutframe User/cutframe/`) with mandatory Scan-Then-Confirm gating.

## ADR-002 — Two-Tier Modular Split & Upstream Planner Gate
- **Date:** `2026-12-26`
- **Status:** Accepted
- **Decision:** Evolved from a single skill into a strict Two-Tier architecture (`skills/` for user-facing Tier A skills; `.agents/skills/` bridged via `.agents/skills.json` for internal Tier B engines `skill-interact`, `style-trainer`, `self-heal`). Added Stage 0 `cutframe-planner` as the mandatory alignment gate so goals, style, format, and engine are confirmed before scripting or rendering.

## ADR-003 — Unified Dual-Engine Strategy / Adapter Architecture (`cutframe-code` + `cutframe-ai`)
- **Date:** `2026-12-26`
- **Status:** Accepted
- **Decision:** Unified deterministic Code-Video (`cutframe-code` via HyperFrames + FFmpeg + Whisper) and generative AI-Video (`cutframe-ai` via Google Flow + extensible `platforms/ai/`) under one shared root base library (`library/video-design-styles/`, `library/video-design-sheets/`, `library/script-frameworks/`) while strictly isolating engine-specific platform adapters (`platforms/code/` vs `platforms/ai/`). Train once in `library/` and both engines inherit automatically with zero cross-contamination.

## ADR-004 — BITEP Flagship & Pluggable Script Frameworks Library
- **Date:** `2026-12-26`
- **Status:** Accepted
- **Decision:** Elevated the human, emotion-first **BITEP** framework (`library/script-frameworks/bitep.md`) as the default scriptwriting methodology alongside 6 modular video formats (`product-ad`, `explainer`, `tutorial-demo`, `story-brand-film`, `testimonial-case-study`, `social-short`) plus `_new-framework-template.md` for future additions via `style-trainer`.

## ADR-005 — Strict Style Separation (No Forced Visual Merges)
- **Date:** `2026-12-26`
- **Status:** Accepted
- **Decision:** Kept visually distinct design traditions as completely separate styles with dedicated contact sheet folders: `vox-editorial` (`ai` paper-collage animation) stays separate from `editorial-data-explainer` (`both` dark-grid SVG charts + newsprint), and `productivity-doodle` (`ai` talking-head + doodle overlay) stays separate from `notebook-doodle-sketch` (`both` ivory dot-grid diagrams), bringing the unified library to `19` distinct styles.

## ADR-006 — Dual `Supports` + `Recommended` Engine Tags & Live 100-Point Training Dashboard
- **Date:** `2026-12-26`
- **Status:** Accepted
- **Decision:** Retained `code`, `ai`, and `both` in `Supports:` so dual-compatible styles are never duplicated, and paired every style with an explicit `Recommended: code | ai` engine tag and `Last Updated` date. Built an objective `0–100` readiness scorer in `.agents/skills/style-trainer/engine/style_store.py` (`dashboard` / `sync-dashboard`) generating `library/video-design-styles/TRAINING-DASHBOARD.md` so users and `cutframe-planner` immediately see which styles are **Trained & Safe to Use (`85–100`)** vs **Untrained (`Needs Training`)**.

## ADR-007 — Brand-Swappable Dual-Sheet Training for `saas-product-ui-motion` & `dark-mode-dev-motion`
- **Date:** `2026-12-26`
- **Status:** Accepted
- **Decision:** Trained `saas-product-ui-motion` (3 distinct SaaS launch videos) and `dark-mode-dev-motion` (5 distinct dark-mode developer launch/motion videos) to `100/100` each with original `chrome-headless-shell` 6-panel blueprints (`sheet_01.jpg`) and uncropped 16:9 real-video study sheets (`sheet_02.jpg`), bringing trained readiness to `6/19` (`44.6/100` average). Enforced CSS custom-property brand-swap rules (`--brand-accent`, semantic tokens) and domain-agnostic blueprints so no third-party brand identity is hardcoded into reusable video styles.

## ADR-008 — Autonomous Self-Training, Non-Regression Quality Gate, Anti-Loop Capture & Voice-First Adaptive Richness
- **Date:** `2026-12-26`
- **Status:** Accepted
- **Decision:** Upgraded `style-trainer` (`style_store.py` + `train-style.md`) with 3-branch autonomous intake (capped trend discovery with real-industry naming, collision checks, and upgrade confirmation), strict 6-metric non-regression blocking (`Exit Code 4` + `.backups/` snapshot & 1-command `rollback`), `ensure-dev` auto-toggle with `MEMORY`/`CHAT_DOWNLOAD` fallback, Pillow `add-sheet` hygiene, and hard anti-loop browser capture caps (max 2 searches, 2–3 videos, 2–3 shots/call, pause + `4.2s` fade, max 1 retry -> link handoff). Upgraded `cutframe-audio` (`extract-voice` + `--beats-out beats.json`), `cutframe-planner`/`cutframe-code`/`cutframe-ai` (`richness_level`, `choreography_beats[]`, `energy_level`, zero-hardcoding style-authentic richness), and `cutframe-audit` (`video_forensics.py --style` calibrating `EMPTY_VOID_STAGE` and `GENERIC_STATIC_SLIDE` dynamically per style).
