# Workflow: Plan & Align a Video Project (`cutframe-planner/workflows/plan-video.md`)

1. **Absorb Existing Inputs & Auto-Detect Intent:** Read the user's prompt, attachments, and (on local coding agents) scan `~/Downloads/Cutframe User/cutframe/reference/` and confirm before binding.
   - **Voice-First Detection:** If the user supplies a video/audio file and asks to *"extract voice and design according to what I said"*, set `audio_source: "byo"`, record `voice_source_media`, skip scripting, and route directly to `cutframe-audio` (`extract-voice --normalize` -> `caption_sync.py --beats-out beats.json`).
   - **Adaptive Richness Detection (Zero Hardcoding):** If the user asks for *"rich animation"*, *"no generic animation"*, *"no unused space"*, or *"expert-level animation"*, automatically set `richness_level: "rich"` and `anti_generic_priority: true` — adapting composition density and motion choreography to the **chosen style's own learned profile** (never overriding a style with rigid templates that break its aesthetic).
2. **Identify Genuine Gaps Only (Max 2–3 Questions Per Turn, Recommended First):**
   - **Goal, Audience & Language:** Core outcome, viewer persona, CTA, language (`en` / Hinglish / `hi`), and target runtime.
   - **Production Engine & Platform** (see [../references/alignment-interview-guide.md](../references/alignment-interview-guide.md)):
     - **`code` (`cutframe-code`):** Deterministic HTML/CSS/SVG/GSAP + HyperFrames (best for crisp UI demos, 3D claymorphic Reels, data charts, dot-grid diagrams, zero garbled text). Choose runtime: `local-coding-agents`, `gemini-web-tasks`, or `claude-web`.
     - **`ai` (`cutframe-ai`):** Generative AI video clips via `platforms/ai/` (best for cinematic live-action, handheld UGC, photoreal characters, 2.5D/collage films). For Google Flow, lock `platform_mode: agent|manual` and `voice_lock: true|false`.
   - **Video Design Style & Brand Assets:** Pick a matching style from [../../../library/video-design-styles/README.md](../../../library/video-design-styles/README.md) (`supports: code | ai | both`), confirm optional brand colors/logo outro.
3. **Emit `00-video-plan.md` + `video-brief.json`:**
   - Validate fields against [../schemas/video_brief.schema.json](../schemas/video_brief.schema.json).
   - State clearly which downstream skills will run (`cutframe-script` -> `cutframe-audio` [auto-skipped if AI `voice_lock: true`] -> `cutframe-code` OR `cutframe-ai` -> `cutframe-audit` -> `cutframe-polish`).
4. **Stop for Explicit Approval:** Confirm alignment before handing off to `cutframe-script` via `skill-interact`.
