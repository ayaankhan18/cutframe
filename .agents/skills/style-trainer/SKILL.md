---
name: style-trainer
description: "Internal training engine for cutframe that teaches both reusable video design styles (library/video-design-styles/) with dual reference sheets (library/video-design-sheets/) and reusable scriptwriting frameworks (library/script-frameworks/) so both cutframe-code and cutframe-ai inherit every trained asset automatically, respecting DEV vs MEMORY save modes. Use ONLY when training or upgrading a video design style, dual reference sheet, or scriptwriting framework. Do NOT use for writing a normal script, rendering coded videos, building Google Flow packs, or auditing MP4 files."
license: MIT (LICENSE.md)
metadata:
  version: "1.0.0"
  tier: internal-engine
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/cutframe
---

# style-trainer — Autonomous Video Design Style & Script Framework Trainer

*Tier B internal engine skill (`.agents/skills/` ONLY — train once, inherited by BOTH `cutframe-code` and `cutframe-ai`).*

## 1. Autonomous 3-Branch Intake & Real-Industry Naming
- **No style named** (*"train yourself on a new design"*): Ask whether the user wants to provide a style name/reference OR let `style-trainer` run a **fast capped trend check** (max 2 searches) to discover a trending video design style (or pick from the `Untrained` Queue). Learn its **real industry name** (never invent a made-up name), check `style_store.py check-collision`, and confirm: *"I found `<Real Industry Name>` (`<slug>`) trending — should I train myself on it?"*
- **Name and/or reference video given:** If unnamed or loosely described, research what the motion-design community actually calls that style, confirm the canonical name, and check `check-collision`.
- **Already-trained style given:** Ask: *"I'm already trained on `<slug>` (`<score>/100`). Should I update my training based on this new reference?"*

## 2. Strict Non-Regression Quality Gate, Snapshot & Rollback
Every upgrade to an existing style MUST stay **equal or better** across the 6-metric quality profile (`score`, `hex_count`, `archetype_count`, `has_snippet`, `confidence`, `composition_profile`).
- `style_store.py diff --name <slug> --file <draft.md> --json` checks before saving.
- `style_store.py save` **blocks regressions automatically (`Exit Code 4`)** and snapshots the prior style into `.backups/<slug>/<timestamp>/` before any valid overwrite.
- If quality would drop, **warn the user clearly** (*"I cannot apply this update by default because quality/score would drop..."*). Only pass `--force-downgrade --reason "<user override>"` if the user explicitly insists, logging a permanent Override Disclaimer. Use `style_store.py rollback --name <slug>` for instant 1-command recovery.

## 3. DEV Mode Auto-Guard + Graceful Fallback & Anti-Loop Capture
- Run `python -B .agents/skills/style-trainer/engine/style_store.py ensure-dev --json` first:
  - **Writable `cutframe` repo:** auto-enables `DEV` mode (`library/`), and ALWAYS disables `DEV` mode (`dev_mode.py off`) + runs verification when done.
  - **Read-only / sandbox / external plugin:** falls back gracefully to **`MEMORY` mode** (`~/Downloads/Cutframe User/cutframe/memory/`) or **chat download bundle** without crashing.
- **Anti-Loop Fast-Capture Caps:** Max **2 searches** to lock **2–3 videos**; max **2–3 shots per browser script** (immediate pause + `4.2s` mouse-outside fade); max **1 retry per shot**. If blocked/timed out, stop immediately and give the user exact video links to drop into `temp/`.

## 4. Dual Sheets, Video-Derived Composition Profile & CLI
- Pair visual references inside `library/video-design-sheets/<slug>/` without ever deleting existing sheets (`add-sheet` runs Pillow hygiene checks on resolution, aspect ratio, and non-blank variance):
  1. `synthetic-blueprint` — Original 6-panel HTML/CSS/SVG blueprint (`chrome-headless-shell`), brand-swappable and zero third-party logos.
  2. `real-video-study` — Uncropped 16:9 / 9:16 real video study contact sheet (study reference only).
- Infer each style's **Adaptive Composition & Richness Profile** directly from the studied videos — never hardcode generic rules that ruin a style.
- Follow [workflows/train-style.md](workflows/train-style.md).
- CLI (`engine/style_store.py`): `mode`, `ensure-dev`, `check-collision`, `diff`, `list`, `read`, `save`, `rollback`, `add-sheet`, `dashboard`, `sync-dashboard`.
