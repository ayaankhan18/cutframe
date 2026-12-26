---
name: cutframe-polish
description: "Repair scene and chunk defects flagged by cutframe-audit, losslessly stitch downloaded AI-video clips (with optional external voiceover/BGM), attach clean brand logo intros and outros, adapt 16:9 horizontal videos into 9:16 vertical Shorts/Reels plans, and render crisp 1280x720 YouTube thumbnails or 1080x1920 Reel covers via chrome-headless-shell. Use when polishing any coded or AI-generated MP4, stitching downloaded clips, fixing audit findings, adding a closing brand outro, repurposing aspect ratios, or generating matching thumbnails. Do NOT use for greenfield scripting, initial TTS generation, initial HTML video rendering, writing Flow prompts, or forensic-only auditing."
license: MIT (LICENSE.md)
compatibility: Works standalone on any MP4 or as Stage 5 (shared across code and ai engines) of cutframe.
metadata:
  version: "1.0.0"
  stage: "5-polish"
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/cutframe
---

# cutframe-polish — Surgical Repair, Clip Stitch, Brand Outro & Thumbnails (Stage 5)

> **Engine-Aware Finishing:** Works cleanly for **BOTH** `cutframe-code` and `cutframe-ai` projects:
> - **`code` engine:** surgical single-chunk HTML repair + lossless re-stitch (`-c:v copy`) + brand outro + `16:9->9:16` reframe + `1280x720`/`1080x1920` cover PNGs.
> - **`ai` engine:** lossless clip stitching (`polish_video.py stitch-clips`) of downloaded Google Flow/Kling/Veo clips (optionally muxing external `-14 LUFS` voiceover + `12–16%` BGM on silent clips), brand logo outro attachment, and matching HTML/CSS-rendered thumbnail covers!

## Workflows & Engine
- **Defect Repair, Clip Stitch & Outro:** [workflows/polish-and-finish.md](workflows/polish-and-finish.md)
- **Cross-Format Repurposing & Thumbnails:** [workflows/repurpose-and-thumbnail.md](workflows/repurpose-and-thumbnail.md)
- **Deterministic CLI:** `engine/polish_video.py` (`stitch-clips`, `attach-outro`, `reframe-plan`, `render-thumbnail`).
