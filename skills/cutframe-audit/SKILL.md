---
name: cutframe-audit
description: "Run engine-aware 4-layer forensic video QA and harsh Art-Director audits on any coded HyperFrames MP4 or downloaded AI-generated MP4 (Google Flow, Kling, Veo) — mathematically detecting lag/frozen frames, FPS drops, blank/black flashes, audio LUFS/clipping/AV-drift anomalies, generating Pass 1 and Pass 2 motion contact sheets, checking AI style-drift or code layout rules, and emitting audit-report.json. Use when auditing, verifying, or QA-checking any rendered or AI-generated video for lag, glitches, audio issues, or visual consistency. Do NOT use for writing scripts, generating TTS voiceovers, coding initial HTML scenes, writing Flow clip prompts, or editing final polish."
license: MIT (LICENSE.md)
compatibility: Works standalone on any MP4 or as Stage 4 (shared across code and ai engines) of cutframe.
metadata:
  version: "1.0.0"
  stage: "4-audit"
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/cutframe
---

# cutframe-audit — 4-Layer Forensic & Art-Director Auditor (Stage 4)

> **Engine-Aware QA (`--engine code | ai`):** Works identically on **coded HyperFrames MP4s** AND **downloaded AI-generated MP4s** (Google Flow, Kling, Veo), automatically adapting its Layer 3/4 checks to the engine that produced the clip.

## The 4 Forensic Audit Layers
1. **Layer 1 — Lag, Frozen-Frame, Blank-Flash & FPS Forensics (`engine/video_forensics.py`):** Frame-to-frame normalized diff (`MAD`) catches stuck/lagged spans (`>= 0.65s`), blank flashes, black frames, and low FPS with exact millisecond timestamps.
2. **Layer 2 — Audio & A/V Sync Forensics (`engine/video_forensics.py`):** Checks A/V duration drift (`> 0.20s`), integrated loudness (`-14 LUFS`), and true-peak clipping (`> -0.8 dBTP`).
3. **Layer 3 — Mandatory 2-Pass Contact Sheets (`engine/frame_qa.py`):** Generates **Pass 1** (scene overview) and **Pass 2** (`0.10–0.15s` rapid transitions & peak motion) and inspects both via `read_file`:
   - **`--engine code`:** hunts SwiftShader Z-buffer slicing, clipped rounded corners, blank transition frames, and caption collisions.
   - **`--engine ai`:** hunts AI morph artifacts, broken text/hands, sudden lighting/character drift, and palette mismatch against `02-design.md` + `library/video-design-sheets/<style>/`.
4. **Layer 4 — Harsh Art-Director Creative Score (`references/forensic-rubric.md`):** Flags dead whitespace, consecutive duplicate layouts, text-heavy cards (`> 15 words`), and second-half fatigue -> outputs **`audit-report.json`**.

## Workflow & References
- Follow [workflows/audit-video.md](workflows/audit-video.md), [references/frame-qa-checklist.md](references/frame-qa-checklist.md), and [references/forensic-rubric.md](references/forensic-rubric.md).
- On any `CRITICAL` or `HIGH` finding, route `audit-report.json` to `cutframe-polish` (for code chunk repair or AI clip re-gen/trim guidance).
