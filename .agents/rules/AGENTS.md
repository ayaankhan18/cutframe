# cutframe — Core Operational Rules (`AGENTS.md`)

> [!IMPORTANT]
> **Single Source of Truth:** All canonical rules for **`cutframe`** (unified Code-Video + AI-Video production studio) live here. Thin root entry pointers (`SKILL.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/cutframe.mdc`, `.github/copilot-instructions.md`) must never duplicate these rules.

## 1. Strict Two-Tier Skill Boundary & Shared Base Library
- **Tier A — 7 Standalone User-Facing Skills (`skills/` ONLY):** `cutframe-planner`, `cutframe-script`, `cutframe-audio`, `cutframe-code`, `cutframe-ai`, `cutframe-audit`, `cutframe-polish`. Never copy these into `.agents/skills/`.
- **Tier B — 3 Internal Engine Skills (`.agents/skills/` ONLY):** `skill-interact`, `style-trainer`, `self-heal`. Never copy these into root `skills/`.
- **Shared Base Class (`library/` + `platforms/`):**
  - `library/video-design-styles/` (`19` distinct styles declaring `Supports: code | ai | both`, `Recommended: code | ai`, and `Last Updated`, tracked live in `TRAINING-DASHBOARD.md`)
  - `library/video-design-sheets/` (dual synthetic blueprints + real cropped video study sheets)
  - `library/script-frameworks/` (`7` unified frameworks led by `bitep`)
  - `platforms/code/` (`gemini-web-tasks`, `claude-web`, `local-coding-agents`) vs `platforms/ai/` (`google-flow` + extensible template)
- **Zero Cross-Contamination Rule:** `cutframe-code` renders 100% deterministic HTML/CSS/SVG/GSAP via HyperFrames + FFmpeg + Whisper (never invoking AI video gen). `cutframe-ai` builds AI-video design briefs, storyboards, and platform clip/grid packs (never invoking HyperFrames/HTML). Both inherit cleanly from `library/`.

## 2. Environment-Aware Reference Policy (`surface: both`)
- **Local Coding Agents** *(Antigravity, Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot)*:
  - Use Plane 2 at **`~/Downloads/Cutframe User/cutframe/`** (`reference/`, `outputs/`, `memory/`).
  - Run `python -B scripts/bridge_user_workspace.py scan` first — **NEVER blindly auto-bind**; always ask: *"I see these files in your reference folder — should I use them for this run, or would you like to provide different files?"* Save chat uploads via `save-ref`.
- **Code-Executing Web Sandboxes** *(Gemini Web Tasks, Claude.ai)*:
  - Skip Plane 2 completely. Use Ask-in-Chat attachments and deliver rendered MP4s, prompt packs, thumbnails, or `.md` files directly as chat downloads.

## 3. Mandatory Production, Alignment & Quality Gates
1. **Upstream Alignment, Readiness & Engine Lock (`cutframe-planner`):** For any new or ambiguous video request, run `cutframe-planner` first to lock `engine: code | ai` (defaulting to the style's `Recommended` engine), `platform`, `voice_lock`, and user-approved `00-video-plan.md` + `video-brief.json`. Always check `library/video-design-styles/TRAINING-DASHBOARD.md` and warn the user before using an **Untrained** style.
2. **Mandatory Core Runtime Auto-Load Rule (`HyperFrames` + `FFmpeg` + `Whisper`):** Before producing, extracting audio, syncing captions, or rendering any video in Agent Mode, **ALWAYS** run `python -B skills/cutframe-code/engine/env_doctor.py --ensure --json` first. If **HyperFrames**, **FFmpeg**, or **Whisper** is missing from the environment, load/install it automatically before starting video production (never skip or render half-broken outputs). Official repositories for agent lookup & fallback installation:
   - **HyperFrames:** https://github.com/heygen-com/hyperframes (`npx --yes hyperframes@latest check`, locking `HYPERFRAMES_BROWSER_PATH` strictly to `chrome-headless-shell`)
   - **FFmpeg:** https://github.com/FFmpeg/FFmpeg (binaries: https://ffmpeg.org/download.html · Python fallback: https://github.com/imageio/imageio-ffmpeg via `pip install imageio-ffmpeg`)
   - **Whisper:** https://github.com/SYSTRAN/faster-whisper (preferred: `pip install faster-whisper`) · fallback: https://github.com/openai/whisper (`pip install openai-whisper`)
3. **Engine-Aware Audio, Voice-First Extraction & Captions (`cutframe-audio`):** Pure `1.0x` voiceover (`-14 LUFS`, `-1.5 dBTP`, never `atempo` or mid-speech `silenceremove`), optional direct `extract-voice --normalize` from user video/audio, `12–16%` ducked BGM + `alimiter`, procedural SFX (`sfx_gen.py`), Whisper (`vad_filter=False`, `condition_on_previous_text=False`, `language="hi"` + script alignment for Hinglish/Hindi; `2–4w` for `9:16`, `5–7w` for `16:9`) + spoken beat-map (`--beats-out beats.json`). Auto-skipped when `engine: ai` + `voice_lock: true`.
4. **Engine-Aware 4-Layer Forensic Audit (`cutframe-audit`):** Run `video_forensics.py --engine code|ai --style <slug>` (lag, audio, style-calibrated `EMPTY_VOID_STAGE` & `GENERIC_STATIC_SLIDE`) + Pass 1 & Pass 2 visual QA before delivering any final MP4. Route `CRITICAL`/`HIGH` findings to `cutframe-polish` and re-verify.
5. **Autonomous Training, Non-Regression Gate & Anti-Loop Caps (`style-trainer`):** Run `style_store.py ensure-dev` first (auto-enabling `DEV` mode inside writable repos or falling back cleanly to `MEMORY` / chat download). Always confirm discovered trending styles using their real industry name (`check-collision`), enforce strict non-regression `diff`/`save` with automatic `.backups/` snapshots + `rollback` (refusing quality drops unless user explicitly forces with disclaimer), obey hard fast-capture caps (max 2 searches, 2–3 videos, 2–3 shots/call, immediate pause + `4.2s` fade, max 1 retry -> link fallback), never delete existing sheets, and run `style_store.py sync-dashboard` + `dev_mode.py off` after training.

## 4. Quality, Licensing & Maintainer Mode
- Never invent unverified metrics, unverified AI platform limits, fake render logs, or claim to have inspected frames you did not view.
- Keep root `LICENSE.md` and all 10 skill `LICENSE.md` files byte-identical (`v1.0.0` unified across all 10 `VERSION` files).
- Turn off dev mode (`python -B scripts/dev_mode.py off`) and verify `python -B scripts/self_heal.py` and `python -B scripts/dev_mode.py release-check` pass (`Exit Code 0`) before pushing.
