# 🛠️ cutframe — Developer & Maintainer Guide (`docs/developer_guide.md`)

## Contents
- [1. Training Built-In Video Design Styles and Script Frameworks](#1-training-built-in-video-design-styles-and-script-frameworks)
- [2. Live 100-Point Style Readiness Dashboard](#2-live-100-point-style-readiness-dashboard)
- [3. Adding a New AI Platform](#3-adding-a-new-ai-platform)
- [4. Pre-Push Release Gate](#4-pre-push-release-gate)

---

## 1. Training Built-In Video Design Styles and Script Frameworks
Shared assets live in `library/video-design-styles/`, `library/video-design-sheets/`, and `library/script-frameworks/` and are protected outside `DEV` mode. Every style must declare **`Supports: code | ai | both`**, **`Recommended: code | ai`**, and **`Last Updated: YYYY-MM-DD`**.

```bash
python -B scripts/dev_mode.py on
python -B .agents/skills/style-trainer/engine/style_store.py save --kind style --file temp/scratch/new-style.md --name new-style
python -B .agents/skills/style-trainer/engine/style_store.py add-sheet --name new-style --sheet temp/scratch/synthetic.jpg --kind synthetic-blueprint
python -B .agents/skills/style-trainer/engine/style_store.py add-sheet --name new-style --sheet temp/scratch/real.jpg --kind real-video-study
python -B .agents/skills/style-trainer/engine/style_store.py save --kind framework --file temp/scratch/new-fw.md --name new-fw
python -B .agents/skills/style-trainer/engine/style_store.py sync-dashboard
python -B scripts/dev_mode.py off
```

## 2. Live 100-Point Style Readiness Dashboard
Run `style_store.py dashboard` anytime to inspect which styles are **Trained (`Safe to Use`, 85–100/100)** vs **Untrained (`Needs Training`, 0–49/100)**, along with their exact missing rubric items:
- **Core Spec (`20 pts`):** Hex tokens (`+8`), Typography (`+4`), Pacing/Motion (`+4`), Avoid guardrails (`+4`).
- **Real Video Contact Sheet (`30 pts`):** Verified `real-video-study` sheet on disk in `library/video-design-sheets/<slug>/manifest.json`.
- **Blueprint / Layout System (`20 pts`):** Synthetic blueprint + Safe Zones (`code`/`both`), or 2+ contact sheets + trained AI prompting notes (`ai`).
- **Implementation Reference (`15 pts`):** Gold-Standard HTML/CSS/GSAP snippet (`code`/`both`) or detailed video-observed visual/motion playbook (`ai`).
- **Evidence Log & Confidence (`15 pts`):** `trained-from-video` with Evidence Log (`high` = `+15`, `medium` = `+10`, `low` = `+5`).

Always run `python -B .agents/skills/style-trainer/engine/style_store.py sync-dashboard` after training or editing any style to refresh [TRAINING-DASHBOARD.md](../library/video-design-styles/TRAINING-DASHBOARD.md) and update [library/video-design-styles/README.md](../library/video-design-styles/README.md).

## 3. Adding a New AI Platform
Copy [platforms/ai/_new-ai-platform-template.md](../platforms/ai/_new-ai-platform-template.md) into `platforms/ai/<slug>/PLATFORM.md`, verify all platform limits before removing `[VERIFY]` markers, and register it in [platforms/ai/README.md](../platforms/ai/README.md).

## 4. Pre-Push Release Gate
```bash
python -B scripts/dev_mode.py off
python -B scripts/cleanup_workspace.py --git-ready
python -B scripts/self_heal.py
python -B scripts/dev_mode.py release-check
```
`release-check` verifies `DEV` mode is OFF, Two-Tier boundaries + `library/` + `TRAINING-DASHBOARD.md` are intact (`7 Tier A + 3 Tier B`), all 10 `VERSION` files align at `v1.0.0`, all 11 `LICENSE.md` files are byte-identical, and every Python script AST-parses cleanly.
