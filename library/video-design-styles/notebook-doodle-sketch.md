# Style: Notebook Dot-Grid & Doodle Sketch Explainer (`notebook-doodle-sketch`)

- **Slug:** `notebook-doodle-sketch`
- **Supports:** `both`
- **Recommended:** `code` *(Crisp ivory dot-grid, progressive SVG timelines, and exact typography (ai fallback for freehand organic sketching; separate from productivity-doodle))*
- **Last Updated:** `2026-12-26`
- **Aliases:** `notebook-doodle`, `dot-grid-sketch`, `whiteboard-sketch`, `doodle-explainer`, `sketch-diagram`
- **Canvas:** Dual-ratio — **`1920x1080`** (16:9 YouTube/widescreen, `30fps`) and **`1080x1920`** (9:16 Reels/Shorts/TikTok, `30fps`)
- **Source:** `trained-from-video` *(live-studied across 3 non-live-action animated whiteboard/dot-grid explainers on YouTube; 1 overhead live-action hand video explicitly excluded; zero third-party logos, handles, or copyrighted frames stored)*
- **Confidence:** `high` *(light high-whitespace canvas, strict 1-accent discipline, progressive diagram disclosure, and crisp monoline/sketch SVG primitives observed across all 3 studied videos)*

## Contents
- [One-Sentence Look](#one-sentence-look)
- [Color Tokens & 1-Accent Discipline](#color-tokens--1-accent-discipline)
- [Typography & Hierarchy](#typography--hierarchy)
- [Dual-Ratio Safe Zones (16:9 & 9:16)](#dual-ratio-safe-zones-169--916)
- [7 Pure HTML/CSS/SVG Component Archetypes](#7-pure-htmlcsssvg-component-archetypes)
- [Caption Band Mechanics](#caption-band-mechanics)
- [Zero-Glitch Headless Chromium (SwiftShader) Motion Rules](#zero-glitch-headless-chromium-swiftshader-motion-rules)
- [Gold-Standard HTML/CSS/GSAP Reference Snippet](#gold-standard-htmlcssgsap-reference-snippet)
- [Avoid](#avoid)
- [Evidence Log](#evidence-log)

---

## One-Sentence Look
Minimalist, high-whitespace warm ivory dot-grid notebook canvas where dark-ink monoline cards, numbered step timelines, curved connector arcs, and hand-drawn SVG accents build progressively with disciplined single-accent highlighting. *(observed)*

## Color Tokens & 1-Accent Discipline
Keep **50–75% of the frame open breathing paper** and reserve **one bold signature accent** strictly for the active step, focal connector, or emphasis term *(observed across all 3 studied videos; frame-sampled hex values matched to crisp CSS tokens)*:

| Role | Token / Hex | Usage |
|---|---|---|
| **Notebook Paper Canvas** | `#F5F4EE` | Warm ivory/cream notebook background (never harsh `#FFFFFF` glare) |
| **Dot-Grid Pattern** | `#C8C7C0` (`1.6px` dots on `24px x 24px` grid) | Subtle CSS `radial-gradient` engineering/bullet-journal grid |
| **Card Fill (Upcoming)** | `#FFFFFF` (`2px solid #1A1A1A`) | Crisp unvisited step cards, concept boxes, speech bubbles |
| **Card Fill (Completed / Inactive)** | `#D9D9D4` | Already-covered steps (`1`, `2`) and muted inactive bars |
| **Primary Ink** | `#1A1A1A` | Monoline strokes (`2px–3.5px`), arrows, headlines, body labels |
| **Secondary Ink** | `#6E6E68` | Hairline vertical guide rules (`1px`), subtitles, muted annotations |
| **Signature Accent (Default)** | `#A81D2B` *(editorial burgundy)* | Active step card fill, circular corner badge, curved connector arcs, active timeline bar |
| **Inverted Chapter Canvas** | `#8F1D2C` *(deep burgundy + faint dot-grid)* | Occasional full-bleed color-flip chapter title cards for visual pacing resets |
| **Optional Marker Highlight** | `rgba(255, 224, 71, 0.55)` (`mix-blend-mode: multiply`) | Subtle highlighter underline/sweep for keyword emphasis or active captions |

**Accent-Swap Rule:** Keep the warm ivory dot-grid + `#1A1A1A` ink constant, and swap the single Signature Accent if requested (e.g., Blueprint Blue `#1D56A8`, Forest Ink `#1E6B4B`, or Marker Amber `#D97706`) — never introduce 4+ competing neon colors.

## Typography & Hierarchy
- **Editorial Concept Labels & Equations:** Classic serif (`Georgia` / `Newsreader` / `Libre Baskerville`-class), frequently **italicized** for axis labels (`time`, `effort`) and bold display equations (`SKILL x EFFORT = ACHIEVEMENT`). *(observed)*
- **Diagram Chips, Numbers & Step Titles:** Clean geometric sans-serif (`700–800` weight) inside numbered tiles (`1`–`10`), token chips (`Q`, `K`), and section banners. *(observed)*
- **Optional Hand-Lettered Notes:** Subtle handwritten/marker font (`Caveat` / `Patrick Hand`-class, bundled/self-hosted cleanly) strictly for short margin callouts or sticky-note annotations — never for dense paragraphs. *(observed)*

## Dual-Ratio Safe Zones (16:9 & 9:16)

| Zone | `1920x1080` (16:9 YouTube) | `1080x1920` (9:16 Reels / Shorts) |
|---|---|---|
| **Outer Safe Padding** | `80px 110px 90px 110px` | `200px 72px 430px 72px` |
| **Corner Step Badge** | Top-left (`top: 72px; left: 90px;`, `84px` circular double-ring badge) | Top-left or centered above header (`76px` circular double-ring badge) |
| **Primary Diagram Stage** | `1640px x 760px` centered with generous open dot-grid margins | `920px x 880px` vertical stack or 2-column sketch canvas |
| **Caption Band** | Optional subtle bottom bar (`bottom: 44px`) | Mandatory lower safe band (`bottom: 240px–360px`, `max-width: 920px`) |

## 7 Pure HTML/CSS/SVG Component Archetypes
Build diagrams **incrementally** synced to narration beats — never dump an entire complex flowchart in frame 1 *(observed across all 3 videos)*:
1. **Numbered Step-Sequence Timeline:** Row (16:9) or compact 2-row grid (9:16) of `2px` ink-outlined rounded squares (`border-radius: 10px`, soft `0 6px 14px rgba(0,0,0,0.08)` shadow) transitioning cleanly through 3 states — **upcoming** (`#FFFFFF`), **active** (`#A81D2B` + white text), **completed** (`#D9D9D4`) — linked by hairline vertical guides to a crisp horizontal black arrow axis with an italic serif label (`time`).
2. **Concept / Token Array + Curved SVG Connector Arcs + Speech Bubble:** Horizontal rounded word/concept cards with stacked mini state badges (`A`, `B`, `Q`, `K`), connected by smooth SVG cubic-Bezier arcs (`stroke-dashoffset` draw-on) pointing to a clean bordered speech-bubble insight callout.
3. **Core Equation / Principle Banner:** Large centered bold serif/sans formula (`INPUT x SYSTEM = OUTPUT`) with an animated SVG hand-drawn underline or multi-pass sketchy oval circling the key multiplier in the Signature Accent.
4. **Two-Column Sketch Comparison:** Side-by-side hand-drawn oval or rounded-box clusters comparing two ideas (`Talent` vs `Effort`, `Old Habit` vs `New System`) with clean connector arrows and accent-colored `VS` / `OR` divider.
5. **Full-Bleed Inverted Chapter Card:** Crisp color-flip onto `#8F1D2C` deep burgundy canvas (retaining faint `rgba(255,255,255,0.12)` dot-grid) with large white serif chapter title, optional strikethrough transformation, and a single flat monoline paper icon.
6. **Progressive Drawn List / Torn-Note Callout:** Short stacked uppercase/bold takeaways revealed one line per audio beat via mask wipe or SVG stroke draw-on, paired with a subtle angled torn-paper or highlighter strip accent.
7. **Corner Double-Ring Chapter Indicator:** Persistent circular badge (`border: 3px solid #1A1A1A`, inner `3px` white ring, `#A81D2B` core, bold white step number) anchoring multi-part explainers cleanly across scene cuts.

## Caption Band Mechanics
- **9:16 Vertical (Mandatory):** 2–4 word chunks in crisp `#1A1A1A` bold sans-serif over the dot-grid canvas; active spoken word gets either a warm translucent yellow marker highlight (`#FFE047` with `mix-blend-mode: multiply`) or a crisp `#A81D2B` accent underline + bold weight lock to `[start, end]`.
- **16:9 Horizontal (Optional):** Keep clean lower-third minimal or let progressive on-canvas diagram labels carry visual reading.

## Zero-Glitch Headless Chromium (SwiftShader) Motion Rules
1. **Steady-Velocity SVG Stroke Draw-On:** Drive all arrows, underlines, ovals, and connector arcs via deterministic JS `stroke-dasharray` / `stroke-dashoffset` tied directly to HyperFrames timeline `t`. Use linear or gentle ease-out curves (avoid exaggerated ease-in-out on long strokes so lines feel hand-drawn).
2. **Pre-Baked Sketch Variants Instead of Animated SVG Filters:** Never animate `feTurbulence` / `feDisplacementMap` per frame in SwiftShader (causes blur and slow renders). For sketchy hand-drawn energy, use clean slightly irregular SVG Bezier paths (or toggle between 2 pre-baked static path variants every 4–5 frames at `~6fps` for subtle boil).
3. **Flat 2D Canvas Pans & Clean State Transitions (Zero Nested `preserve-3d`):** Pan smoothly across virtual notebook clusters using pure 2D `translate(x, y)` and `scale`, and animate card state flips (`#FFFFFF` -> `#A81D2B` -> `#D9D9D4`) cleanly via CSS transitions/keyframes.
4. **Zero Blank Start Frames (`sceneStart + 0.03s`):** Keep the dot-grid paper continuous across scenes and trigger the first badge, axis, or stroke at `sceneStart + 0.03s`.

## Gold-Standard HTML/CSS/GSAP Reference Snippet
Match this exact warm ivory dot-grid paper, 3-state monoline step tile, double-ring corner badge, and steady SVG stroke draw:

```html
<style>
  .notebook-canvas { background-color: #F5F4EE; color: #1A1A1A;
    background-image: radial-gradient(#C8C7C0 1.6px, transparent 1.6px); background-size: 24px 24px; }
  .step-tile { width: 84px; height: 84px; border-radius: 12px; border: 2.5px solid #1A1A1A; background: #FFFFFF;
    font: 800 34px/80px 'Inter', sans-serif; text-align: center; box-shadow: 0 6px 14px rgba(26,26,26,0.08); }
  .step-tile.done { background: #D9D9D4; color: #555550; }
  .step-tile.active { background: #A81D2B; color: #FFFFFF; border-color: #1A1A1A; }
  .corner-badge { width: 78px; height: 78px; border-radius: 50%; background: #A81D2B; color: #FFFFFF;
    border: 3px solid #FFFFFF; box-shadow: 0 0 0 3px #1A1A1A, 0 8px 18px rgba(0,0,0,0.16);
    font: 800 34px/72px 'Inter', sans-serif; text-align: center; }
  .axis-label { font: italic 500 30px/1 Georgia, serif; color: #1A1A1A; }
</style>
<script>
  // Steady hand-drawn SVG connector arc + clean 3-state tile transition
  const arc = document.querySelector('#connector-arc');
  const len = arc.getTotalLength();
  gsap.set(arc, { strokeDasharray: len, strokeDashoffset: len });
  tl.from('.step-tile', { opacity: 0, y: 16, stagger: 0.06, duration: 0.3, ease: 'power2.out' }, sceneStart + 0.03)
    .to(arc, { strokeDashoffset: 0, duration: 0.75, ease: 'none' }, connectWordStart);
</script>
```

## Avoid
- Cluttered slides with < 40% whitespace or multi-sentence wall-of-text paragraphs.
- Generic photographic cutout hands pasted clumsily over crisp modern vector diagrams (prefer clean self-drawing SVG strokes unless the user explicitly asks for a whiteboard hand).
- Rainbow palettes (more than 1 primary accent + subtle marker highlight breaks the calm notebook aesthetic).
- Copying any creator's portrait sketches, logos, channel watermarks, or copyrighted summaries.

## Evidence Log
- **Synthetic Blueprint (`../video-design-sheets/notebook-doodle-sketch/sheet_01.jpg`):** Original royalty-free 6-panel HTML/CSS/SVG blueprint rendered via `chrome-headless-shell` (Art-Director verified).
- **Real Video Study Sheet (`../video-design-sheets/notebook-doodle-sketch/sheet_02.jpg`):** 6 uncropped 16:9 real video frames captured from the studied YouTube dot-grid/whiteboard explainers (player chrome removed; study reference only — never copy third-party portraits or artwork).
- **Live Study 1 (`watch?v=Pj70LdIwEpo`, 12:05, `2:25` paused & verified via screenshot, plus `4:50`, `5:10`, `7:15`, `9:40`):** Confirmed warm cream dot-grid paper (`#F5F4EE` + `#C8C7C0` dots), numbered `1`–`10` rounded step tiles with 3 states (muted gray completed, `#A81D2B` active, white upcoming), hairline vertical guides onto horizontal `time` italic-serif arrow axis, circular double-ring corner badge (`2`), curved connector arcs + `Q`/`K` chips (`5:10`), and inverted full-bleed burgundy dot-grid chapter card (`7:15`).
- **Live Study 2 (`watch?v=sWctLEdIgi4`, 6:17, `1:15`, `2:31`, `3:46`, `5:01`):** Confirmed sketchy multi-pass ovals (`Talent` vs `Effort`), bold serif equation with solid underline (`SKILL x EFFORT = ACHIEVEMENT`), crimson accent text emphasis, numbered section banners, and continuous 2D whiteboard panning.
- **Live Study 3 (`watch?v=Ku0K-SxHwIM`, 9:00, `0:05`, `1:48`, `3:36`, `5:51`, `7:12`):** Confirmed high-whitespace monochrome ink discipline, single focal torn-note accent strip (`3:36`), starburst/badge pop-ins (`5:51`), and sequential line-by-line uppercase text reveals (`7:12`).
- **Excluded Source:** `watch?v=7BtnVJIe5NQ` was verified as live-action overhead hand filming and excluded cleanly from deterministic code-rendered style rules.
- **Audio:** `unverified` *(not analyzed from browser frames; mastered via Cutframe `-14 LUFS` + `0.16` music rules)*.
