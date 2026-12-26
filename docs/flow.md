# 🔁 cutframe — Dual-Engine Production & Training Flows (`docs/flow.md`)

## Contents
- [1. Unified Code-Video and AI-Video Production Flow](#1-unified-code-video-and-ai-video-production-flow)
- [2. Unified Style and Script-Framework Training Flow](#2-unified-style-and-script-framework-training-flow)

---

## 1. Unified Code-Video and AI-Video Production Flow

```mermaid
flowchart TD
    S0["Stage 0 · cutframe-planner\n(Check TRAINING-DASHBOARD.md + lock engine: code|ai, platform, voice_lock)"] --> S1["Stage 1 · cutframe-script\n(Shared library/script-frameworks/: BITEP + 6 formats)"]
    S1 --> E{"Engine?"}
    E -->|code| S2["Stage 2 · cutframe-audio\n(extract-voice OR 1.0x TTS -> -14 LUFS + BGM + SFX + captions.json + beats.json)"]
    S2 --> S3C["Stage 3A · cutframe-code\n(project_spec.json choreography_beats + HyperFrames + platforms/code/)"]
    E -->|"ai (voice_lock: true)"| S3A["Stage 3B · cutframe-ai\n(02-design.md + 03-storyboard.md + platforms/ai/google-flow/)"]
    E -->|"ai (silent clips)"| S2A["Stage 2 · cutframe-audio"] --> S3A
    S3C --> S4["Stage 4 · cutframe-audit (--engine code|ai)\n(4-Layer video_forensics.py + Pass 1/2 QA)"]
    S3A -. "Downloaded AI Clips" .-> S4
    S4 --> S5["Stage 5 · cutframe-polish\n(Chunk Repair / Clip Stitch + Outro + 1280x720 Thumbnail)"]
```

## 2. Unified Style and Script-Framework Training Flow

```mermaid
flowchart TD
    T1["style_store.py ensure-dev (DEV auto-toggle OR MEMORY/Chat fallback)"] --> T2["3-Branch Intake (Trend Radar / Real Industry Name / Upgrade Check) + check-collision"]
    T2 --> T3["Anti-Loop Fast Capture (2-3 videos, 2-3 shots/call, pause+4.2s) OR temp/ MP4 extract-ref"]
    T3 --> T4["Author Style + Video-Derived Composition Profile -> style_store.py diff (Non-Regression Gate)"]
    T4 --> T5["style_store.py save (Auto-Backup Snapshot) + add-sheet (Pillow Hygiene) + sync-dashboard"]
    T5 --> T6["dev_mode.py off -> Automatically Inherited by cutframe-planner, cutframe-code, cutframe-ai & cutframe-audit"]
```
