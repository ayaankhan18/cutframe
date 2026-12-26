# Operating State (`governance/cutframe/OPERATING-STATE.md`)

- **Project:** `cutframe` (Unified Code-Video + AI-Video Production Studio)
- **Version:** `1.0.0` (aligned across all 10 skills + `.claude-plugin/plugin.json` + `README.md`)
- **Last Updated:** `2026-12-26`
- **Architecture Pattern:** `two-tier` (`7` Tier A skills under `skills/` + `3` Tier B engines under `.agents/skills/`) + Shared Base Library (`library/`) + Isolated Platform Adapters (`platforms/code/` & `platforms/ai/`)
- **Surface:** `both` (Local Coding Agents & Code-Executing Web Sandboxes)
- **Target Agents:** `antigravity`, `claude`, `cursor`, `codex`, `gemini`, `copilot`

## Live Inventory Snapshot
- **Tier A Skills (`7`):** `cutframe-planner`, `cutframe-script`, `cutframe-audio`, `cutframe-code`, `cutframe-ai`, `cutframe-audit`, `cutframe-polish`
- **Tier B Internal Engines (`3`):** `skill-interact` (`state_manager.py`), `style-trainer` (`style_store.py` + 100-pt dashboard + `ensure-dev` + `check-collision` + non-regression `diff`/`save` + `rollback`), `self-heal` (`scripts/self_heal.py`)
- **Video Design Styles (`19` distinct):** `6` **Trained & Safe to Use** (`clay-3d-reel` `100/100`, `dark-mode-dev-motion` `100/100`, `editorial-data-explainer` `100/100`, `notebook-doodle-sketch` `100/100`, `saas-product-ui-motion` `100/100`, `vox-editorial` `95/100`) · `13` **Untrained (`12–20/100`, queued in [TRAINING-DASHBOARD.md](../../library/video-design-styles/TRAINING-DASHBOARD.md))**
- **Reference Contact Sheets (`13` total):** `clay-3d-reel` (`2` real + `1` blueprint), `dark-mode-dev-motion` (`1` real + `1` blueprint), `editorial-data-explainer` (`1` real + `1` blueprint), `notebook-doodle-sketch` (`1` real + `1` blueprint), `saas-product-ui-motion` (`1` real + `1` blueprint), `vox-editorial` (`2` real)
- **Script Frameworks (`7`):** `bitep` (flagship), `product-ad`, `explainer`, `tutorial-demo`, `story-brand-film`, `testimonial-case-study`, `social-short`
- **Platform Adapters:** `platforms/code/` (`gemini-web-tasks`, `claude-web`, `local-coding-agents`) · `platforms/ai/` (`google-flow` + `_new-ai-platform-template.md`)
- **Python Engine Scripts:** `14` AST-verified, crash-tested (`27/27` checks passing; voice-first `extract-voice` + `beats.json`, `richness_level`/`choreography_beats[]` validation, style-calibrated `EMPTY_VOID_STAGE`/`GENERIC_STATIC_SLIDE` forensics)
- **Behavioral Evals:** `10` `evals.json` files (`25/25` valid cases; `precision=1.00`, `recall=1.00`)
- **DEV Mode:** `OFF` (production-clean; release gate verified via `scripts/dev_mode.py release-check`)
