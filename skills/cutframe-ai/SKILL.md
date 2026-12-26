---
name: cutframe-ai
description: "Produce generative AI video design briefs (02-design.md with copy-paste style prompt and reference contact sheets), frame-by-frame storyboards (03-storyboard.md with duration, complexity, camera, lighting, and narration), and paste-ready AI platform packs (Google Flow Agent Mode and Manual Mode clip cards, 3/6/9/12/15 keyframe grids, and voice-lock) from platforms/ai/. Use when producing videos with Google Flow, Kling, Veo, Sora, or other generative AI video platforms. Do NOT use for HyperFrames HTML/CSS/GSAP code rendering (use cutframe-code), greenfield scriptwriting, audio TTS generation, or forensic MP4 auditing."
license: MIT (LICENSE.md)
compatibility: Works standalone or as Stage 3B (AI-Video Backend) of cutframe on Local Coding Agents and Web Chatbots (Claude.ai, Gemini Web).
metadata:
  version: "1.0.0"
  stage: "3b-ai-pack"
  engine: "ai"
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/cutframe
---

# cutframe-ai — Generative AI Video Design, Storyboard & Platform Pack Studio (Stage 3B)

> **Engine Scope:** Generative AI video production packs (`Google Flow` + extensible `platforms/ai/`). Zero HyperFrames/HTML/CSS/Chromium code — for coded motion videos, route to `cutframe-code`.

## Shared Library Inheritance (Styles & Contact Sheets)
1. Pick any `supports: ai` or `supports: both` style from [../../library/video-design-styles/README.md](../../library/video-design-styles/README.md) (or user memory via `.agents/skills/style-trainer/engine/style_store.py read --name <slug>`).
2. Check `../../library/video-design-sheets/<slug>/` for reference contact sheets. Always hand over available sheets alongside the paste-ready style prompt: *"Add these contact sheets as reference images in Google Flow (or your AI video tool), together with this style prompt."*

## 3-Stage AI Production Pipeline (Strict Approval Gates)
Follow [workflows/build-ai-pack.md](workflows/build-ai-pack.md) and [references/design-and-storyboard-rules.md](references/design-and-storyboard-rules.md):
1. **Visual Design Brief (`02-design.md`):** Semantic color roles with hexes, typography/visual components, complete paste-ready style prompt with the approved script filled in (never `[PASTE SCRIPT HERE]`), and reference sheet list -> **User Approval Gate**.
2. **Frame-by-Frame Storyboard (`03-storyboard.md`):** Visual elements to establish first + 3–4s numbered frames (`Context`, `Action`, `Camera Angle`, `Lighting`, `Narration`, `Duration`, `Complexity: simple|complex`) -> **User Approval Gate**.
3. **AI Platform Pack (`04-<platform>/`):** Dispatch to [../../platforms/ai/README.md](../../platforms/ai/README.md) (default: [../../platforms/ai/google-flow/PLATFORM.md](../../platforms/ai/google-flow/PLATFORM.md) — Agent Mode 4-file pack OR Manual Mode 3-file + clip plan, clip cards & 3/6/9/12/15 keyframe grids with strict `voice-lock`).

## Post-Generation Handoff
Once the user downloads generated MP4 clip(s) from Google Flow or another AI platform, offer to run **`cutframe-audit` (`--engine ai`)** (checking lag/freeze/black frames, audio loudness/clipping, and visual style drift) and **`cutframe-polish`** (`stitch-clips`, `attach-outro`, `render-thumbnail`).

## Non-Negotiables
1. Never start Storyboard before Design is approved, or Platform Pack before Storyboard is approved.
2. Never state unverified platform limits; follow `platforms/ai/google-flow/blueprints/platform-facts-to-verify.md`.
3. Every clip prompt must be 100% standalone and paste-ready (restate subject, style, hex palette, aspect ratio, and voice — never write *"same as before"*).
4. When `voice_lock: true` (e.g., Google Flow Agent Mode), keep one consistent voice across all clips and never tell the user to record duplicate external voiceover.
