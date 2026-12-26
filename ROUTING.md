# 🧭 cutframe — Master Intent & Skill Routing Guide (`ROUTING.md`)

**Root Pointers:** [SKILL.md](SKILL.md) · [AGENTS.md](AGENTS.md) · [CLAUDE.md](CLAUDE.md) · [GEMINI.md](GEMINI.md) · **Canonical Rules:** [.agents/rules/AGENTS.md](.agents/rules/AGENTS.md) · **Two-Tier Bridge:** [.agents/skills.json](.agents/skills.json)

---

## 1. Tier A — 7 Standalone User-Facing Skills (`skills/` ONLY)

| Stage | Slash Command | Target Skill (`SKILL.md`) | Shared Library / Platform Links | Primary Output |
|---:|---|---|---|---|
| **0** | `/plan-video` | [cutframe-planner](skills/cutframe-planner/SKILL.md) | [plan-video.md](skills/cutframe-planner/workflows/plan-video.md) · [TRAINING-DASHBOARD.md](library/video-design-styles/TRAINING-DASHBOARD.md) · [video_brief.schema.json](skills/cutframe-planner/schemas/video_brief.schema.json) | Approved `00-video-plan.md` + `video-brief.json` (`engine: code \| ai`, readiness check) |
| **1** | `/script-video` | [cutframe-script](skills/cutframe-script/SKILL.md) | [library/script-frameworks/README.md](library/script-frameworks/README.md) (`bitep` + 6 formats) | Human emotion-rich `01-script.md` + `script.txt` |
| **2** | `/audio-video` | [cutframe-audio](skills/cutframe-audio/SKILL.md) | [master-audio-and-captions.md](skills/cutframe-audio/workflows/master-audio-and-captions.md) · `audio_master.py` (`extract-voice`) · `sfx_gen.py` · `caption_sync.py` (`--beats-out`) | `-14 LUFS` voice, limited BGM, SFX, `captions.json` + `beats.json` *(auto-skipped on AI `voice_lock`)* |
| **3A** | `/code-video` | [cutframe-code](skills/cutframe-code/SKILL.md) | [library/video-design-styles/README.md](library/video-design-styles/README.md) · [platforms/code/README.md](platforms/code/README.md) · `env_doctor.py` · `render_stitch.py` | Validated `project_spec.json` + HyperFrames MP4 (chunked if >2m) |
| **3B** | `/ai-video` | [cutframe-ai](skills/cutframe-ai/SKILL.md) | [library/video-design-styles/README.md](library/video-design-styles/README.md) · [platforms/ai/README.md](platforms/ai/README.md) (`google-flow`) | `02-design.md`, `03-storyboard.md`, `04-google-flow/` clip & grid pack |
| **4** | `/audit-video` | [cutframe-audit](skills/cutframe-audit/SKILL.md) | [audit-video.md](skills/cutframe-audit/workflows/audit-video.md) · `video_forensics.py --engine code\|ai` · `frame_qa.py` | 4-layer `audit-report.json` + Pass 1 & Pass 2 sheets |
| **5** | `/polish-video` | [cutframe-polish](skills/cutframe-polish/SKILL.md) | [polish-and-finish.md](skills/cutframe-polish/workflows/polish-and-finish.md) · `polish_video.py` (`stitch-clips`, `attach-outro`, `reframe-plan`, `render-thumbnail`) | Repaired/stitched MP4, brand outro, `9:16` plan & `1280x720` cover PNG |

---

## 2. Shared Base Library & Platforms (Write Once, Train Once)

| Shared Resource | Location | Used By |
|---|---|---|
| **19 Distinct Video Design Styles (`Supports` + `Recommended`)** | [library/video-design-styles/README.md](library/video-design-styles/README.md) | `cutframe-planner`, `cutframe-code`, `cutframe-ai`, `style-trainer` |
| **Live Style Training Dashboard (`0–100` Scores & Safe-to-Use Gate)** | [library/video-design-styles/TRAINING-DASHBOARD.md](library/video-design-styles/TRAINING-DASHBOARD.md) | `cutframe-planner`, `style-trainer`, Maintainers |
| **Dual Reference Design Sheets** | `library/video-design-sheets/<style>/` | `cutframe-code`, `cutframe-ai`, `cutframe-audit`, `style-trainer` |
| **7 Unified Script Frameworks (`bitep` + 6 formats)** | [library/script-frameworks/README.md](library/script-frameworks/README.md) | `cutframe-script`, `style-trainer` |
| **Code & AI Platform Adapters** | [platforms/README.md](platforms/README.md) | `cutframe-code` (`platforms/code/`), `cutframe-ai` (`platforms/ai/`) |

---

## 3. Tier B — 3 Internal Engine Skills (`.agents/skills/` ONLY)

| Internal Skill | Role | Workflows / Engine |
|---|---|---|
| [skill-interact](.agents/skills/skill-interact/SKILL.md) | Engine-aware handoff bus (`code` vs `ai`, `voice_lock`), `project-state.json` tracker & audit gates | [handoff-protocol.md](.agents/skills/skill-interact/workflows/handoff-protocol.md) · [audit-gates.md](.agents/skills/skill-interact/workflows/audit-gates.md) · `state_manager.py` |
| [style-trainer](.agents/skills/style-trainer/SKILL.md) | Train/upgrade video design styles, dual sheets, script frameworks & live `0–100` training dashboard (`DEV` vs `MEMORY`) | [train-style.md](.agents/skills/style-trainer/workflows/train-style.md) · `style_store.py` |
| [self-heal](.agents/skills/self-heal/SKILL.md) | Two-Tier boundary, `library/` & dashboard integrity, AST & 11-way `LICENSE.md` verification | [invariant-check.md](.agents/skills/self-heal/workflows/invariant-check.md) · `scripts/self_heal.py` |

---

## 4. Root Maintenance, Tracking & Release Commands

| Operation | Command | Reference |
|---|---|---|
| **Live Style Training Dashboard, Non-Regression Gate & Rollback** | `python -B .agents/skills/style-trainer/engine/style_store.py ensure-dev\|check-collision\|diff\|save\|rollback\|dashboard\|sync-dashboard` | [library/video-design-styles/TRAINING-DASHBOARD.md](library/video-design-styles/TRAINING-DASHBOARD.md) |
| **Pipeline Project State Tracker** | `python -B .agents/skills/skill-interact/engine/state_manager.py init\|advance\|status` | [docs/cli_reference.md](docs/cli_reference.md) |
| **Local Reference Dropzone Scan (Confirm First)** | `python -B scripts/bridge_user_workspace.py scan` | [docs/cli_reference.md](docs/cli_reference.md) |
| **Two-Tier Health & AST Verification** | `python -B scripts/self_heal.py` | [docs/developer_guide.md](docs/developer_guide.md) |
| **Git-Ready Cleanup & Reset** | `python -B scripts/cleanup_workspace.py --git-ready` | [docs/developer_guide.md](docs/developer_guide.md) |
| **Pre-Push Release Gate & Dev Mode** | `python -B scripts/dev_mode.py on\|off\|release-check` | [.github/workflows/release-check.yml](.github/workflows/release-check.yml) |
