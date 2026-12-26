# Platform: <AI Video Platform Name> (`platforms/ai/<slug>/PLATFORM.md`)

> [!IMPORTANT]
> Never guess or invent platform limits (clip duration, reference image count, native voice generation, aspect ratios). Verify every capability against official docs before removing `[VERIFY]` tags.

## Capabilities Matrix
- **Clip Duration Range:** `[VERIFY]`
- **Max Reference Images per Prompt:** `[VERIFY]`
- **Native Voiceover Support (`voice_lock`):** `true` | `false` *(if `false`, `cutframe-audio` supplies `-14 LUFS` voiceover, BGM & Whisper captions)*
- **Supported Aspect Ratios:** `16:9`, `9:16`, `1:1` `[VERIFY]`

## Required Deliverables (`04-<slug>/`)
1. `clip-plan.md` — Frame-to-clip grouping table (keep complex scenes 1 frame per clip).
2. `clip-01.md .. clip-NN.md` — Paste-ready standalone prompts restating subject, style, hex palette, aspect ratio, and reference sheets from `library/video-design-sheets/<style>/` (never write "same as before").

## Post-Generation Handoff
Once clips are downloaded, pass them to `cutframe-audit` (`--engine ai`) for lag/freeze/black-frame/style-drift QA and `cutframe-polish` (`stitch-clips`, `attach-outro`, `render-thumbnail`).
