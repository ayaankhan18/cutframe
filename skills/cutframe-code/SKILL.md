---
name: cutframe-code
description: "Design and render deterministic HTML/CSS/SVG/GSAP motion videos via HyperFrames (chrome-headless-shell) using project_spec.json storyboards, shared code-compatible styles and dual reference sheets from library/video-design-styles/, runtime code adapters from platforms/code/ (Gemini Web Tasks, Claude.ai, Local Coding Agents), and chunked lossless FFmpeg stitching. Use when building programmatic coded 9:16 or 16:9 MP4 videos in HTML/CSS/GSAP with HyperFrames. Do NOT use for generative AI video clip prompts (Google Flow, Kling, Veo, Sora — use cutframe-ai), scriptwriting, forensic MP4 auditing, or final thumbnail polishing."
license: MIT (LICENSE.md)
compatibility: Works standalone or as Stage 3A (Code-Video Backend) of cutframe on Local Coding Agents, Gemini Web Tasks, and Claude.ai.
metadata:
  version: "1.0.0"
  stage: "3a-code-render"
  engine: "code"
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/cutframe
---

# cutframe-code — Deterministic Code-Video Render Studio (Stage 3A)

> **Engine Scope:** Pure deterministic HTML/CSS/SVG/GSAP rendered via **HyperFrames (`chrome-headless-shell`) + FFmpeg**. Zero generative AI video tools — for Google Flow / Kling / Veo prompt packs, route to `cutframe-ai`.

## First-Run Bootstrap & Platform Adapter
1. **Bootstrap Once:** Run `python -B engine/env_doctor.py --ensure --json` to verify/install missing prerequisites and lock `HYPERFRAMES_BROWSER_PATH` strictly to `chrome-headless-shell`.
2. **Load Common Art-Director Rules + 1 Code Platform Adapter:**
   - Enforce [references/common-execution-rules.md](references/common-execution-rules.md) (7 Art-Director anti-blind-spot rules + `project_spec.json`).
   - Load 1 adapter from [../../platforms/code/README.md](../../platforms/code/README.md): [gemini-web-tasks.md](../../platforms/code/gemini-web-tasks.md), [claude-web.md](../../platforms/code/claude-web.md), or [local-coding-agents.md](../../platforms/code/local-coding-agents.md).

## Shared Library Inheritance (Styles & Dual Design Sheets)
Pick any `supports: code` or `supports: both` style from [../../library/video-design-styles/README.md](../../library/video-design-styles/README.md) (or user memory via `.agents/skills/style-trainer/engine/style_store.py read --name <slug>`). Before writing HTML, visually inspect **both** its synthetic blueprint and real-footage study sheet in `../../library/video-design-sheets/<style>/` via `read_file` and copy its 25–40 line Gold-Standard HTML/CSS/GSAP snippet.

## Workflow & Core Engines
- Follow [workflows/produce-video.md](workflows/produce-video.md) and [references/hyperframes-render-contract.md](references/hyperframes-render-contract.md).
- **`engine/env_doctor.py`** — Idempotent prerequisite checker & auto-bootstrapper.
- **`engine/render_stitch.py`** — Validates `project_spec.json` ([schemas/project_spec.schema.json](schemas/project_spec.schema.json)), plans ~90s chunks (`> 2 min`), and stitches chunks losslessly (`-c:v copy`) over one continuous audio master.

## Non-Negotiables
1. **Whisper Timestamp Lock:** Never hand-guess scene timings; validate `project_spec.json` via `render_stitch.py validate-spec` before coding HTML.
2. **Zero-Glitch SwiftShader 3D:** One `.rig-3d` per stage, never nest `transform-style: preserve-3d`, first visible element at `sceneStart + 0.03s`.
3. **Mandatory Audit Handoff:** Always route the rendered MP4 + `project_spec.json` to `cutframe-audit` (`--engine code`) before final delivery.
