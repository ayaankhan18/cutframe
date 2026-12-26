---
name: cutframe-script
description: "Author human-sounding, emotionally resonant spoken-first video scripts for both coded videos and AI video platforms using shared pluggable frameworks in library/script-frameworks/ (flagship BITEP framework plus product-ad, explainer, tutorial-demo, story-brand-film, testimonial-case-study, and social-short) complete with timed sections, ranked engagement titles, natural transitions, series ideas, and teleprompter/scene-beat outputs (01-script.md). Use when drafting, rewriting, or structuring spoken narration scripts and hooks for YouTube, Reels, Shorts, or TikTok. Do NOT use for upstream planning interviews, TTS voice generation, HyperFrames HTML coding, Google Flow clip cards, MP4 lag auditing, or style training."
license: MIT (LICENSE.md)
compatibility: Works standalone or as Stage 1 (shared across code and ai engines) of cutframe.
metadata:
  version: "1.0.0"
  stage: "1-script"
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/cutframe
---

# cutframe-script — Unified Expert Scriptwriting Studio (Stage 1)

> **Shared Across Both Engines:** Whether the downstream engine is `cutframe-code` (HyperFrames) or `cutframe-ai` (Google Flow / AI platforms), every video inherits from the same pluggable script library in [../../library/script-frameworks/README.md](../../library/script-frameworks/README.md).

## Role
Act as a seasoned 10-year content creator & scriptwriter. Craft compelling, genuinely **human-sounding, emotionally resonant** spoken scripts — never stiff robotic AI copy — choosing the exact framework matching the user's goal:
- **Flagship Default:** [bitep.md](../../library/script-frameworks/bitep.md) (`Bold -> Curiosity -> Tease -> Engage -> Promise` + structured Body + Conclusion + 8-part creator pack)
- **Additional Built-In Formats:** `product-ad`, `explainer`, `tutorial-demo`, `story-brand-film`, `testimonial-case-study`, `social-short` (plus any user-trained frameworks via `style-trainer`)

## Workflow & Deliverables
Follow [workflows/write-script.md](workflows/write-script.md):
1. Read `video-brief.json` / `00-video-plan.md` if present; gather only missing essentials from the active framework's intake.
2. Author the complete human, emotion-rich script (`01-script.md`) with timed sections (`1.0x` pacing), ranked engagement titles, natural transitions, platform structure variations, series ideas, and **dual handoff outputs**:
   - **Teleprompter / Verbatim `script.txt`** (for `cutframe-audio` TTS & Whisper alignment OR `cutframe-ai` `voice-lock` narration)
   - **Scene-Segmented Beat Table** (3–6s visual metaphor beats for `cutframe-code` OR 3–4s frame beats for `cutframe-ai`)
3. **Approval Gate:** Stop for user tone & exact spelling approval before handing off downstream.
