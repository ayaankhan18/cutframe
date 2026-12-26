# Reference: Common Execution Rules & Art-Director Playbook

These rules apply **unconditionally across EVERY platform** (Gemini Web Tasks, Claude.ai, Antigravity, Claude Code, Cursor, Codex, Gemini CLI, and Copilot). Never bypass them for speed.

## Contents
- [1. Format & Aspect-Ratio Matrix](#1-format--aspect-ratio-matrix)
- [2. Pre-Production & Storyboard Contract](#2-pre-production--storyboard-contract)
- [3. Audio & Natural Phrase Caption Standards](#3-audio--natural-phrase-caption-standards)
- [4. The 7 Anti-Blind-Spot Art-Director Rules](#4-the-7-anti-blind-spot-art-director-rules)
- [5. Rendering, Chunking & Mandatory 2-Pass Harsh QA](#5-rendering-chunking--mandatory-2-pass-harsh-qa)

---

## 1. Format & Aspect-Ratio Matrix

| Format | Resolution | FPS | Caption Chunk Budget | Headline Floor | Card Body / Min Label | Caption Safe Band |
|---|---|---|---|---|---|---|
| **9:16 Vertical (Reels / Shorts / TikTok)** | `1080x1920` | `30fps` | **2–4 words** | `52–72px` | `26–34px` / `18px` min | `bottom: 240–380px`, `max-width: 920px` |
| **16:9 Horizontal (YouTube / Explainer)** | `1920x1080` | `24fps` or `30fps` | **5–7 words** | `64–88px` | `26–34px` / `18px` min | `bottom: 44–84px`, `max-width: 1320px` |
| **1:1 Square (Feed Promo)** | `1080x1080` | `30fps` | **3–5 words** | `52–68px` | `24–32px` / `18px` min | `bottom: 72–110px`, `max-width: 900px` |

## 2. Pre-Production & Storyboard Contract
- **Never skip `project_spec.json`:** Before writing HTML/CSS/JS, generate a structured `project_spec.json` conforming to [../schemas/project_spec.schema.json](../schemas/project_spec.schema.json) listing every scene's `id`, `start_s`, `end_s`, `chapter`, `palette_temp`, `layout_archetype`, `visual_metaphor`, and `on_screen_copy`. This enables single-scene edits and partial chunk re-renders without rebuilding the whole video.
- **Exact Script Fidelity:** Use the user's approved script verbatim for voiceover and captions. Never condense, summarize, or speed up narration to hit a runtime target — if natural pacing runs longer, let the video run longer.
- **Ask Only Missing Essentials:** If aspect ratio, visual style, or brand logo/outro is unspecified, ask once concisely (recommended option first) or state the chosen default before rendering.

## 3. Audio & Natural Phrase Caption Standards
- **Pure `1.0x` Voiceover Only:** Never apply `atempo` speedup or mid-speech `silenceremove`. Preserve natural breathing pauses and normalize to **`-14 LUFS`** (`-1.5 dBTP`).
- **Seamless Audio Mix + Limiter:** Loop/trim instrumental background music to the full runtime with smooth fade-in (`0.8–1.5s`) and fade-out (`1.5–2.0s`), mixed quietly at **`12–16%`** (`0.12–0.16`, default `0.14–0.16`) with an FFmpeg audio limiter (`alimiter`) so speech stays crisp on phone speakers. For chunked renders, always mux **one single continuous audio master** after concatenating video chunks so there are zero audio seams.
- **Natural Phrase Captions:** Transcribe finalized audio with `word_timestamps=True`, `vad_filter=False`, `condition_on_previous_text=False` (`language="hi"` + `task="transcribe"` for Hinglish/Hindi). Group into natural spoken phrases (**5–7 words** for `16:9`, **2–4 words** for `9:16`), breaking on punctuation and pauses — never isolated single-word orphan chunks.

## 4. The 7 Anti-Blind-Spot Art-Director Rules
1. **Force Layout Diversity (Zero Consecutive Duplicates):** Pick from the active style's layout menu (split comparison, phone/app mockup, animated chart/meter, timeline rail, spreadsheet/table grid, exploded isometric stack, article clipping, formula banner, comment/CTA card). **Hard rule: never use the same `layout_archetype` in two consecutive scenes.**
2. **Stop Second-Half Fatigue:** On longer videos (2–10+ minutes), scenes in the final third MUST match Scene 1's animation density, custom SVG craft, and UI detail. Never simplify later scenes to finish faster. Rotate palette temperatures or insert high-contrast pattern-interrupt chapter cards across chapters on videos **> 2 minutes**.
3. **Enforce Hard Numeric Design Budgets (No Vibe Words):**
   - Headline: `52–88px` (by format); Card body: `26–34px`; Minimum readable label: `18px`.
   - Max on-screen copy per card: **`12–15 words`** (visualize instead of dumping prose paragraphs).
   - Hero stage dead whitespace ceiling: **`<= 30–35%`** (except deliberate high-whitespace notebook-sketch scenes where diagrams stay centered and crisp).
   - Animation cadence: at least **1 meaningful visual state change or micro-motion every `3–5 seconds`** (zero static slides).
4. **Match Every Style's Gold-Standard Code Snippet + Visual Design Sheet:** Before coding HTML/CSS/GSAP, inspect the active style's reference sheets in `library/video-design-sheets/<style>/` (if present for that style) via `read_file` AND follow its 25–40 line Gold-Standard HTML/CSS/GSAP snippet (or derive clean tokens from the style spec if it is a Base-Spec style).
5. **Force "Show, Don't Box" (`>= 60%` Visual Metaphor Floor):** At least **60% of scenes** MUST contain a concrete visual metaphor — inline SVG diagram, animated line/bar chart, UI mockup, cursor click, comparison toggle, progress meter, or exploded layer stack — NOT just text inside rounded boxes.
6. **Ban Hand-Guessed Timestamps:** Always anchor EVERY scene `start_s`/`end_s` and mid-scene reveal programmatically to exact Whisper word timestamps from `captions.json` — never estimate timings manually from reading a script.
7. **Audit Like a Harsh Art Director (Lint `0` Is Not Enough):** During 2-pass visual QA, actively hunt 4 creative flaws — **dead whitespace**, **consecutive lookalike layouts**, **text-heavy cards**, and **cramped/overlapping captions** — and fix the weakest scenes before delivering.
8. **Style-Authentic Richness & Voice-First Choreography (Zero Hardcoding):** When the user asks for *"rich animation"*, *"no generic animation"*, *"no unused space"*, or provides voice/video to design from:
   - Read `beats.json` from `cutframe-audio` so every spoken clause drives a concrete visual state change (`choreography_beats[]`: `draw`, `transform`, `highlight`, `compare`, `zoom`, `annotate`, `reveal-step`, `counter`) and follow a varied visual `energy_level` arc (`peak` -> `build` -> `reset` -> `peak`).
   - Adapt visual richness **strictly to the active style's own learned DNA** (its `.md` spec, `Adaptive Composition & Richness Profile`, and dual contact sheets — never force generic boxes or clutter that ruin the style). For example, in `notebook-doodle-sketch`, *"rich and no unused space"* means progressive multi-node drawn Bezier journeys, hand-drawn icons, circled keywords, and marginalia callouts filling the active stage cleanly while preserving editorial dot-grid margins — NOT neon gradients or rigid corporate grids.

## 5. Rendering, Chunking & Mandatory 2-Pass Harsh QA
- **Zero-Glitch 3D & First-Frame Rules:** Never nest `transform-style: preserve-3d`. Use one `.rig-3d` per stage, bake thickness via stepped `box-shadow` layers, and trigger the first visible element at **`sceneStart + 0.03s`** so transitions never flash blank frames.
- **Chunk Long Videos (`> 2 minutes`):** Render in **~90–95 second chunks** via `engine/render_stitch.py plan`, concatenate video losslessly (`-c:v copy`), and mux the single continuous voiceover + ducked BGM mix (`engine/render_stitch.py stitch`) for zero audio seams and zero timeouts.
- **Branding & Outro:** Place any user-provided logo cleanly in the closing outro frame. Never invent unrequested "next video" teasers unless explicitly asked.
- **Mandatory 2-Pass Visual QA:** Always generate and visually inspect **Pass 1** (overview contact sheet covering every scene) AND **Pass 2** (rapid `0.10–0.15s` frames at peak 3D motion, transitions, and closing logo frame). Fix any defect, re-render only the affected chunk, re-stitch, and re-verify before delivery.
