<div align="center">

# cutframe

### *Unified Dual-Engine Video Studio — one shared library for planning, scripts, video design styles, dual sheets, training scorecards, forensic auditing, and polish, powering BOTH deterministic Code-Video (HyperFrames + FFmpeg + Whisper) and AI-Video platforms (Google Flow + extensible)*

**7 Standalone Tier A Skills · 3 Internal Tier B Engines · 19 Distinct Video Design Styles · Live Training Dashboard · 7 Script Frameworks · Dual Code + AI Backends**

<p align="center" style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px;"><a href="skills/cutframe-code/CHANGELOG.md" style="display:inline-block;"><img src="https://img.shields.io/badge/version-1.0.0-5b46e8?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> <a href="LICENSE.md" style="display:inline-block;"><img src="https://img.shields.io/badge/License-MIT-f59e0b?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> <a href="ROUTING.md" style="display:inline-block;"><img src="https://img.shields.io/badge/Skills-7_Tier_A_+_3_Tier_B-059669?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> <a href="library/video-design-styles/TRAINING-DASHBOARD.md" style="display:inline-block;"><img src="https://img.shields.io/badge/Styles_Trained-6%2F19_Safe-0284c7?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a> <a href="#cross-agent-architecture" style="display:inline-block;"><img src="https://img.shields.io/badge/Works_With-Antigravity_%7C_Claude_%7C_Cursor_%7C_Codex_%7C_Gemini_%7C_Copilot-0f172a?style=for-the-badge" alt="" style="display:inline-block;margin:0;" /></a></p>

<p align="center"><a href="#two-tier-skill-lineup">Skill Lineup</a> · <a href="#shared-base-library-write-once-train-once">Shared Library</a> · <a href="#style-training-readiness-dashboard">Training Dashboard</a> · <a href="#quick-start-60-seconds">Quick Start</a> · <a href="#documentation-and-manuals">Manuals</a></p>

</div>

---

> [!TIP]
> **Strategy / Adapter Architecture:** Write and train **once** in `library/` (`video-design-styles/`, `video-design-sheets/`, `script-frameworks/`) — both **`cutframe-code`** (deterministic HTML/CSS/SVG/GSAP via HyperFrames) and **`cutframe-ai`** (Google Flow clip cards & keyframe grids) inherit the same library with zero prompt cross-contamination.

## Contents

- [Two-Tier Skill Lineup](#two-tier-skill-lineup)
- [Shared Base Library (Write Once, Train Once)](#shared-base-library-write-once-train-once)
- [Style Training Readiness Dashboard](#style-training-readiness-dashboard)
- [Quick Start (60 Seconds)](#quick-start-60-seconds)
- [Cross-Agent Architecture](#cross-agent-architecture)
- [Workspace Hygiene and Git-Ready Reset](#workspace-hygiene-and-git-ready-reset)
- [Documentation and Manuals](#documentation-and-manuals)
- [License](#license)

## Two-Tier Skill Lineup

### Tier A — 7 Standalone User-Facing Skills (`skills/`)

| Stage | Skill | Engine Scope | What It Delivers |
|---:|---|---|---|
| **0** | [`cutframe-planner`](skills/cutframe-planner/SKILL.md) | Both | Adaptive alignment Q&A locking goal, audience, `engine: code \| ai`, platform, `voice_lock`, style readiness check (`TRAINING-DASHBOARD.md`), and approved `00-video-plan.md` + `video-brief.json`. |
| **1** | [`cutframe-script`](skills/cutframe-script/SKILL.md) | Both | Human, emotion-rich scripts from `library/script-frameworks/` (**BITEP** flagship + 6 proven formats) with ranked titles & dual teleprompter/beat outputs (`01-script.md`). |
| **2** | [`cutframe-audio`](skills/cutframe-audio/SKILL.md) | `code` + silent `ai` | Natural `1.0x` voiceover (`-14 LUFS`), `12–16%` faded BGM + `alimiter`, pure-Python micro-SFX (`sfx_gen.py`), and Whisper phrase captions (`9:16` 2–4w, `16:9` 5–7w). Auto-skipped on AI `voice_lock`. |
| **3A** | [`cutframe-code`](skills/cutframe-code/SKILL.md) | `code` ONLY | `project_spec.json` Art-Director validation, HyperFrames HTML/CSS/SVG/GSAP rendering, `platforms/code/` adapters (Gemini Web Tasks, Claude.ai, Local), and ~90s chunked lossless stitch. |
| **3B** | [`cutframe-ai`](skills/cutframe-ai/SKILL.md) | `ai` ONLY | Paste-ready AI design brief (`02-design.md`), frame-by-frame storyboard (`03-storyboard.md`), and `platforms/ai/` packs (**Google Flow** Agent & Manual Mode clip cards, 3–15 keyframe grids, `voice-lock`). |
| **4** | [`cutframe-audit`](skills/cutframe-audit/SKILL.md) | Both (`--engine code\|ai`) | 4-layer forensic lag/frozen-frame, blank/black-flash, FPS & audio LUFS/clipping/AV-drift scan (`video_forensics.py`) + Pass 1 & Pass 2 visual Art-Director / AI style-drift QA (`audit-report.json`). |
| **5** | [`cutframe-polish`](skills/cutframe-polish/SKILL.md) | Both | Surgical chunk repair (`code`), lossless clip stitch (`ai` `stitch-clips`), brand logo outro (`attach-outro`), `16:9` -> `9:16` reframe plans, and `1280x720` / `1080x1920` cover PNGs. |

### Tier B — 3 Internal Engine Skills (`.agents/skills/`)
- **[`skill-interact`](.agents/skills/skill-interact/SKILL.md):** Engine-aware stage handoff bus (`code` vs `ai`, `voice_lock`), `state_manager.py` project tracker, standalone fallback & audit gates.
- **[`style-trainer`](.agents/skills/style-trainer/SKILL.md):** Trains video design styles, dual reference sheets & script frameworks ONCE into `library/` (`DEV`) or user memory (`MEMORY`), plus live `0–100` training dashboard scoring (`style_store.py dashboard|sync-dashboard`).
- **[`self-heal`](.agents/skills/self-heal/SKILL.md):** Two-Tier boundary guard, `library/` & dashboard integrity check, 11-way `LICENSE.md` parity & Python AST verification.

## Shared Base Library (Write Once, Train Once)

- **[19 Distinct Video Design Styles (`library/video-design-styles/`)](library/video-design-styles/README.md):** Every style declares **`Supports: code | ai | both`**, **`Recommended: code | ai`**, and **`Last Updated`** (`vox-editorial` & `productivity-doodle` kept strictly separate from `editorial-data-explainer` & `notebook-doodle-sketch`).
- **[7 Unified Script Frameworks (`library/script-frameworks/`)](library/script-frameworks/README.md):** Flagship **BITEP** framework (`bitep.md`) + `product-ad`, `explainer`, `tutorial-demo`, `story-brand-film`, `testimonial-case-study`, `social-short`.
- **[Isolated Platform Adapters (`platforms/`)](platforms/README.md):** `platforms/code/` (`gemini-web-tasks`, `claude-web`, `local-coding-agents`) and `platforms/ai/` (`google-flow` + `_new-ai-platform-template.md`).

## Style Training Readiness Dashboard

Track exactly which styles are **Trained & Safe to Use**, which still **Need Training**, their objective **`0–100`** readiness score, and **Last Updated** date in **[TRAINING-DASHBOARD.md](library/video-design-styles/TRAINING-DASHBOARD.md)**:

- **Trained & Safe to Use (`6/19`):** `clay-3d-reel` (`100/100`, `code`), `dark-mode-dev-motion` (`100/100`, `both` → `code`), `editorial-data-explainer` (`100/100`, `both` → `code`), `notebook-doodle-sketch` (`100/100`, `both` → `code`), `saas-product-ui-motion` (`100/100`, `both` → `code`), `vox-editorial` (`95/100`, `ai`).
- **Untrained Queue (`13/19`):** Preserved with starter tokens (`12–20/100`) and an exact checklist of what to train next. `cutframe-planner` warns you before using any untrained style.

```bash
python -B .agents/skills/style-trainer/engine/style_store.py dashboard
python -B .agents/skills/style-trainer/engine/style_store.py sync-dashboard
```

## Quick Start (60 Seconds)

```bash
git clone https://github.com/ayaankhan18/cutframe.git
cd cutframe
bash install.sh --all
python -B skills/cutframe-code/engine/env_doctor.py --ensure
python -B scripts/bridge_user_workspace.py init
python -B .agents/skills/style-trainer/engine/style_store.py dashboard
python -B scripts/self_heal.py
```

## Cross-Agent Architecture

- [SKILL.md](SKILL.md) · [AGENTS.md](AGENTS.md) · [CLAUDE.md](CLAUDE.md) · [GEMINI.md](GEMINI.md) · [.cursor/rules/cutframe.mdc](.cursor/rules/cutframe.mdc) · [.github/copilot-instructions.md](.github/copilot-instructions.md) -> [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) & [ROUTING.md](ROUTING.md) -> Tier A `skills/cutframe-*/SKILL.md` + Tier B `.agents/skills/*/SKILL.md`

## Workspace Hygiene and Git-Ready Reset

```bash
python -B scripts/dev_mode.py off
python -B scripts/cleanup_workspace.py --git-ready
python -B scripts/self_heal.py
python -B scripts/dev_mode.py release-check
```

## Documentation and Manuals

- [Architecture (`docs/architecture.md`)](docs/architecture.md) · [Production & Training Flows (`docs/flow.md`)](docs/flow.md) · [CLI Reference (`docs/cli_reference.md`)](docs/cli_reference.md) · [Developer Guide (`docs/developer_guide.md`)](docs/developer_guide.md) · [Commands (`commands/COMMANDS.md`)](commands/COMMANDS.md) · [Training Dashboard (`TRAINING-DASHBOARD.md`)](library/video-design-styles/TRAINING-DASHBOARD.md) · [Governance (`governance/README.md`)](governance/README.md)

## License

Copyright (c) 2026 **Ayan Khan** (`ayaankhan18`). Licensed under the **MIT License** — see [LICENSE.md](LICENSE.md) for terms and user-responsibility disclaimer.
