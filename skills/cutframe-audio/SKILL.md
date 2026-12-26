---
name: cutframe-audio
description: "Produce natural 1.0x neural TTS voiceovers, -14 LUFS loudness mastering, 12-16% ducked background music mixes with audio limiting, procedural clean UI micro-SFX cues, and dual-backend Whisper word-synced phrase captions (9:16 2-4w and 16:9 5-7w, Hinglish alignment) for coded videos and silent AI-video clips. Use when synthesizing narration, mastering audio loudness, creating sound effects, or syncing word-level captions and SRT subtitles. Do NOT use when an AI platform has native voice-lock enabled (e.g. Google Flow Agent Mode), or for scriptwriting, HTML rendering, MP4 auditing, or style training."
license: MIT (LICENSE.md)
compatibility: Works standalone or as Stage 2 of cutframe (required for engine: code; optional for silent engine: ai clips; auto-skipped when voice_lock is true).
metadata:
  version: "1.0.0"
  stage: "2-audio"
  author: Ayan Khan (ayaankhan18)
  repository: https://github.com/ayaankhan18/cutframe
---

# cutframe-audio — Voiceover, Music, SFX & Whisper Caption Studio (Stage 2)

> **Engine Awareness:**
> - **`engine: code` (HyperFrames):** Required stage — produces `voice_master.wav`, `music_bed.wav`, `audio_master.wav`, `sfx/`, and Whisper `captions.json` + `.srt`.
> - **`engine: ai` with `voice_lock: true`** *(e.g., Google Flow Agent Mode generating native speech)*: **Auto-skip external TTS** so speech is never duplicated; only run `music`/`caption_sync` later if the user asks to add background music or burned-in subtitles to downloaded clips.
> - **`engine: ai` with silent clips** *(e.g., Kling/Runway/Manual silent workflow)*: Runs identically to `code` to supply `-14 LUFS` voiceover, BGM, SFX, and Whisper captions.

## Bundled Deterministic Engines
- **`engine/audio_master.py`** — Direct `extract-voice` (strips clean `1.0x` voiceover WAV from any user video/audio with optional inline `-14 LUFS` normalization), natural `1.0x` `edge-tts` synthesis (never `atempo`), FFmpeg `-14 LUFS` / `-1.5 dBTP` `loudnorm`, smooth `fade-in`/`fade-out` music prep, and `12–16%` limited master mix (`alimiter`).
- **`engine/sfx_gen.py`** — Pure-Python procedural UI micro-SFX generator (`pop`, `click`, `whoosh`, `chime`, `tick`) outputting clean 48kHz WAV files.
- **`engine/caption_sync.py`** — Dual-backend Whisper (`faster-whisper` preferred with `vad_filter=False`, `condition_on_previous_text=False`; `openai-whisper` fallback), Hinglish/Hindi `language="hi"` + exact approved-script alignment, pause-aware phrases (`2–4w` for `9:16`, `5–7w` for `16:9`), zero 1-word orphans, and optional **`--beats-out beats.json`** spoken beat-map generation for voice-first scene choreography.

## Workflow & Reference
- Execute [workflows/master-audio-and-captions.md](workflows/master-audio-and-captions.md) alongside [references/audio-and-whisper-guide.md](references/audio-and-whisper-guide.md).
