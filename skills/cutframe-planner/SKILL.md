---
name: cutframe-planner
description: "Interview users to align expectations, audience goals, production engine (code-video via HyperFrames vs AI-video via Google Flow/Kling/Veo), visual design style, format, and brand assets before production, outputting an approved 00-video-plan.md and video-brief.json creative blueprint. Use when starting a new video project, clarifying ambiguous briefs, choosing between coded vs AI video production, or aligning scope before scripting. Do NOT use for writing full spoken scripts, generating TTS voiceovers, coding HyperFrames HTML, building Flow clip cards, auditing MP4 files, or training styles."
license: MIT (LICENSE.md)
compatibility: Works standalone or as Stage 0 of cutframe on Local Coding Agents, Gemini Web Tasks, and Claude.ai.
metadata:
  version: "1.0.0"
  stage: "0-plan"
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/cutframe
---

# cutframe-planner — Creative Alignment & Engine Selector (Stage 0)

> **Role:** Eliminate vague or misaligned outputs **before** any script, voiceover, HTML code, or AI clip prompt is generated. Runs a focused adaptive Q&A so you and the user share the exact same mental picture, locks **`engine: code | ai`** + platform, and outputs an approved **`00-video-plan.md` + `video-brief.json`**.

## 4-Step Alignment Loop
1. **Check Context First:** On local coding agents, scan `~/Downloads/Cutframe User/cutframe/reference/` (confirm before binding). Read everything already provided so you **never re-ask answered questions**.
2. **Run Adaptive Alignment Q&A:** Follow [workflows/plan-video.md](workflows/plan-video.md) and [references/alignment-interview-guide.md](references/alignment-interview-guide.md) — ask **2–3 focused questions per turn max**, `(Recommended)` first, locking:
   - Goal, audience, language, format (`9:16`/`16:9`/`1:1`) & target length
   - **Production Engine & Platform:** `code` (`HyperFrames` on Local / Gemini Web Tasks / Claude.ai) vs `ai` (`Google Flow` Agent/Manual Mode or other AI platform + `voice_lock: true|false`)
   - **Video Design Style:** Pick a compatible style from [../../library/video-design-styles/README.md](../../library/video-design-styles/README.md) (`supports: code | ai | both`) + brand logo/outro
3. **Draft Blueprint:** Author **`00-video-plan.md`** + **`video-brief.json`** conforming to [schemas/video_brief.schema.json](schemas/video_brief.schema.json).
4. **Explicit "Same Page" Approval Gate:** Confirm: *"Are we 100% on the same page before moving to scripting?"* Only hand off to `cutframe-script` via `skill-interact` once approved.
