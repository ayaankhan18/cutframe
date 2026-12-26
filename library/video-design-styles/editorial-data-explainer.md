# Style: Editorial Data & Paper-Cutout Explainer (`editorial-data-explainer`)

- **Slug:** `editorial-data-explainer`
- **Supports:** `both`
- **Recommended:** `code` *(Razor-sharp SVG data charts, inline year badges, and highlighter wipes (ai fallback for generative cutaway B-roll; separate from vox-editorial))*
- **Last Updated:** `2026-12-26`
- **Aliases:** `editorial-explainer`, `data-journalism`, `paper-cutout-data`, `chart-explainer`
- **Canvas:** Dual-ratio — **`1920x1080`** (16:9 YouTube/widescreen, `30fps`) and **`1080x1920`** (9:16 Reels/Shorts/TikTok, `30fps`)
- **Source:** `trained-from-video` *(live-studied across 4 multi-timestamp editorial/data-journalism explainers on YouTube + 1 pure 2D collage breakdown; zero third-party logos, watermarks, or copyrighted frames stored)*
- **Confidence:** `high` *(consistent canvas neutrality, 3–4 role color discipline, in-place data badges, and highlighter mechanics observed across all 4 studied videos)*

## Contents
- [One-Sentence Look](#one-sentence-look)
- [Dual Canvas Modes & Color Tokens](#dual-canvas-modes--color-tokens)
- [Typography & Inline Source Attribution](#typography--inline-source-attribution)
- [Dual-Ratio Safe Zones (16:9 & 9:16)](#dual-ratio-safe-zones-169--916)
- [7 Pure HTML/CSS/SVG Component Archetypes](#7-pure-htmlcsssvg-component-archetypes)
- [Caption Band Mechanics](#caption-band-mechanics)
- [Zero-Glitch Headless Chromium (SwiftShader) Motion Rules](#zero-glitch-headless-chromium-swiftshader-motion-rules)
- [Gold-Standard HTML/CSS/GSAP Reference Snippet](#gold-standard-htmlcssgsap-reference-snippet)
- [Avoid](#avoid)
- [Evidence Log](#evidence-log)

---

## One-Sentence Look
Authoritative explanatory journalism rendered in pure 2D HTML/CSS/SVG — alternating between matte charcoal grid canvases with progressive multi-series yellow-accented charts and warm newsprint paper cutouts marked up with animated fluorescent highlighter wipes. *(observed)*

## Dual Canvas Modes & Color Tokens
Avoid sterile `#000000` or `#FFFFFF` backgrounds. Alternate deliberately between **Dark Data Grid** and **Warm Newsprint Paper** across scenes to reset cognitive load *(observed; frame-sampled hex values matched to crisp CSS tokens)*:

| Role | Dark Data Grid Mode | Warm Newsprint Paper Mode | Usage |
|---|---|---|---|
| **Canvas Backdrop** | `#141615` (faint `#242826` 64px square grid) | `#E8E5DC` (subtle paper grain / `#D5D1C6` hairline rules) | Full-bleed matte editorial canvas |
| **Card / Paper Surface** | `#222524` (subtle `1px solid #343937`) | `#F5F3EC` (crisp drop shadow `0 10px 28px rgba(0,0,0,0.12)`) | Article clippings, comparison panels, callout cards |
| **Primary Ink** | `#EAECE9` | `#181A1B` | Headlines, axis text, baseline curve/bars |
| **Secondary / Muted Ink** | `#8E9590` | `#5F6360` | Gridlines, source tags, historical/inactive series |
| **Series Progression Ramp** | `#4E5B53` -> `#68826E` -> `#81A87B` | `#B8BDB7` -> `#7A827D` -> `#3B423E` | Multi-year historical chart lines or stepped bars |
| **Hero Focal Accent** | `#F2E205` *(editorial yellow)* | `#F2E205` / `#E3EB34` *(translucent highlighter)* | Active focal curve, full-bleed chapter cards, text highlighter wipe |
| **Alert / Anomaly Accent** | `#D94A4A` *(editorial crimson)* | `#E03E26` *(red ink marker)* | Recession shading, warning bars, circled anomalies, red pen arrows |

**Brand-Swap Rule:** Swap only the Hero Focal Accent and Alert Accent if the user specifies brand colors; keep matte charcoal/newsprint neutrality and strict 1-accent-per-scene discipline intact.

## Typography & Inline Source Attribution
- **Primary Display & Data Labels:** Heavy grotesque geometric sans-serif (`800–900` weight, tight `-0.02em` tracking). Chart titles and key phrases often sit on solid rectangular highlight strips (`#F2E205` fill with `#141615` ink). *(observed)*
- **Editorial Contrast (Quotes & Clippings):** Classic high-contrast editorial serif (`Georgia` / `Newsreader` / `Playfair`-class) for article clippings, printed research excerpts, and lower-third quote headers, often separated by a thin `2px` accent rule. *(observed)*
- **Tabular Numbers & Axis Tags:** Crisp tabular/monospace-feel bold numerals inside inline rectangular badges (`2012`–`2020`) placed directly on data lines rather than distant legends; small tracked uppercase sans (`14px–18px`, `letter-spacing: 0.08em`) in a top or bottom corner for source credits (`SOURCE: ...`). *(observed)*

## Dual-Ratio Safe Zones (16:9 & 9:16)

| Zone | `1920x1080` (16:9 YouTube) | `1080x1920` (9:16 Reels / Shorts) |
|---|---|---|
| **Outer Safe Padding** | `72px 108px 96px 108px` | `190px 68px 430px 68px` |
| **Headline / Title Strip** | Top-left aligned (`max-width: 1180px`, `52px–64px` bold) with italic subtitle below | Centered or left-aligned top lockup (`48px–58px` bold, 2 lines max) |
| **Primary Graphic / Chart Stage** | `1640px x 680px` centered below header | `940px x 860px` upper-middle stage above captions |
| **Source Attribution Tag** | Top-left or bottom-left corner (`16px` muted uppercase) | Directly beneath chart card (`18px` muted uppercase, above caption band) |
| **Caption Band** | Optional subtle bottom bar (`bottom: 48px`, `max-width: 1200px`) | Mandatory safe band (`bottom: 240px–360px`, `max-width: 920px`) |

## 7 Pure HTML/CSS/SVG Component Archetypes
Alternate analytical graphics with tactile paper/chapter resets every 3–6 seconds *(observed across all 4 studied videos)*:
1. **Multi-Series Progressive SVG Line Chart + In-Place Boxed Badges:** Draw baseline series in muted off-white (`stroke-dashoffset`), layer intermediate years in graduated sage-green, and snap the final focal curve in `5px` editorial yellow (`#F2E205`) with rectangular year badges positioned directly along each curve.
2. **Article / Study Clipping + Animated Highlighter Swipe:** Tilted `-1deg` to `1deg` off-white paper card with multi-column serif body text; a semi-transparent yellow highlight bar (`mix-blend-mode: multiply`, `transform-origin: left`) wipes across the key sentence locked to the exact spoken words.
3. **Sparkline Timeline Strip / Anomaly Bar Chart:** Row of compact mini-chart cells or vertical bars over faint dashed horizontal gridlines; baseline items stay neutral while anomaly windows gain muted crimson column shading (`rgba(217, 74, 74, 0.25)`) or an orange-red focal bar.
4. **Full-Bleed Yellow Definition / Chapter Card:** Instant hard cut to `#F2E205` full-screen background with bold `#141615` centered headline + thin divider rule to reset viewer attention between dense charts.
5. **Angled Bracket & Red-Ink Callout Overlay:** Crisp SVG L-brackets or hand-drawn red-ink circles/arrows isolating a specific spike, valley, or metric with an uppercase tracked label (`MORNING RAMP`, `PEAK DROP`).
6. **2- or 3-Column Split Paper Comparison Cards:** Side-by-side textured paper cards with distinct muted color header stripes (blue, crimson, charcoal) comparing regions, policies, or before/after outcomes.
7. **Stacked Unit Metaphor + Trend Slope Bar:** Repeated flat geometric SVG unit icons (bills, blocks, tiles) stacking sequentially per audio beat, linked by a crisp sloped trend line and ticking tabular counter.

## Caption Band Mechanics
- **9:16 Vertical (Mandatory):** 2–4 word chunks in bold grotesque sans-serif with editorial yellow (`#F2E205`) active-word block and `#141615` ink on dark scenes (or dark charcoal `#141615` active block with `#F2E205` ink on light paper scenes) for unwavering contrast.
- **16:9 Horizontal (Optional / Subtle):** Clean bottom-third bar or omit when full-screen kinetic headlines carry the key phrases.

## Zero-Glitch Headless Chromium (SwiftShader) Motion Rules
1. **Pure 2D Layered Depth (Zero Nested `preserve-3d`):** Build paper-collage depth with crisp `box-shadow` offsets, slight static `rotate(-1.2deg)` tilts, and smooth 2D `translate`/`scale(1 -> 1.03)` slow camera push-ins — never animate slow 3D tilts across multi-shadow paper cards.
2. **Intentional Stepped Paper Pops vs. Smooth Data Draws:** Animate SVG chart paths (`stroke-dashoffset`) and highlighter wipes smoothly at `30fps`, while giving paper cutouts and unit stacks crisp snappy entrances (or `12fps`-feel discrete step pops via `steps(4)` / quantized keyframes) for authentic handmade documentary energy *(inferred from observed editorial pacing)*.
3. **Avoid Heavy SVG `feTurbulence` Filters Animated Per Frame:** Render paper grain once as a static lightweight inline SVG noise data-URI or CSS radial pattern so SwiftShader never drops frames or introduces compression shimmer.
4. **Hard Cuts & Immediate Entry (`sceneStart + 0.03s`):** Trigger the canvas, grid, and first graphic element at `sceneStart + 0.03s` on audio beats — never leave empty fade-through frames between scenes.

## Gold-Standard HTML/CSS/GSAP Reference Snippet
Match this exact dark square-grid canvas, inline series pill, paper clipping highlighter wipe, and GSAP timeline discipline:

```html
<style>
  .editorial-dark { background: #141615; color: #EAECE9;
    background-image: linear-gradient(#242826 1px, transparent 1px), linear-gradient(90deg, #242826 1px, transparent 1px);
    background-size: 64px 64px; }
  .series-badge { display: inline-block; padding: 4px 12px; font: 800 22px/1 'JetBrains Mono', monospace;
    background: #F2E205; color: #141615; letter-spacing: 0.02em; }
  .paper-clip { background: #F5F3EC; color: #181A1B; padding: 36px 42px; transform: rotate(-1deg);
    box-shadow: 0 14px 36px rgba(0,0,0,0.22); font: 400 28px/1.45 Georgia, serif; }
  .hl-mark { position: relative; display: inline-block; z-index: 1; }
  .hl-mark::before { content: ''; position: absolute; inset: 2px -6px; background: #F2E205; z-index: -1;
    mix-blend-mode: multiply; transform-origin: left center; transform: scaleX(var(--hl, 0)); }
</style>
<script>
  // Smooth SVG stroke draw + crisp highlighter swipe + stepped paper pop (zero nested 3D)
  const len = document.querySelector('#focal-curve').getTotalLength();
  gsap.set('#focal-curve', { strokeDasharray: len, strokeDashoffset: len });
  tl.to('#focal-curve', { strokeDashoffset: 0, duration: 1.4, ease: 'power2.out' }, sceneStart + 0.03)
    .from('.series-badge', { opacity: 0, scale: 0.85, duration: 0.28, ease: 'steps(4)' }, sceneStart + 0.90)
    .to('.hl-mark', { '--hl': 1, duration: 0.55, ease: 'power2.out' }, highlightWordStart);
</script>
```

## Avoid
- Pure `#000000` or `#FFFFFF` sterile slides with neon SaaS gradients or generic corporate clip-art.
- Separate distant chart legends when direct inline labels fit cleanly.
- Dumping an entire 9-series chart in frame 1 instead of building baseline -> comparison -> focal curve progressively.
- Copying any third-party publication logo, watermark, archival photograph, or copyrighted article text.

## Evidence Log
- **Synthetic Blueprint (`../video-design-sheets/editorial-data-explainer/sheet_01.jpg`):** Original royalty-free 6-panel HTML/CSS/SVG blueprint rendered via `chrome-headless-shell`.
- **Real Video Study Sheet (`../video-design-sheets/editorial-data-explainer/sheet_02.jpg`):** 6 uncropped 16:9 real video frames captured from the studied YouTube editorial/data explainers (player chrome removed; study reference only — never copy third-party logos or artwork).
- **Live Study 1 (`watch?v=YYLzss58CLs`, 3:57, paused `1:35` verified via screenshot):** Confirmed `#141615` square-grid dark canvas, stepped sage-green multi-series SVG lines, `#F2E205` focal curve with inline boxed year badges (`2012`–`2020`), top-left `CAISO` source credit, amber `MORNING RAMP` bracket (`0:48`), and full-bleed yellow definition card (`3:10`).
- **Live Study 2 (`watch?v=xiiHjrewXNI`, 3:52, `0:03`, `0:46`, `1:32`, `2:28`, `3:05`):** Confirmed matte dark slate canvas (`#2A2B2E`), horizontal sparkline timeline cells, muted crimson recession shading (`1:32`), flat paper-cutout placard (`2:28`), and stacked flat unit columns connected by a crisp white trend line (`3:05`).
- **Live Study 3 (`watch?v=bX4qUsgHa4Y`, 7:09, `1:25`, `2:51`, `4:37`, `5:43`):** Confirmed matte paper sheets (`#E6E8EA`), serif multi-column study cutouts swept with translucent fluorescent yellow highlighter (`2:51`), orange-red focal bar annotation (`4:37`), and bottom-left source attribution (`5:43`).
- **Live Study 4 (`watch?v=VRtwUd0jwZA`, 12:50, `2:37`, `5:05`, `8:19`, `10:12`):** Confirmed warm stone/newsprint paper (`#D8D6D0`), serif + sans lower-third separated by a thin gold rule (`2:37`), and 3-column color-coded split paper cards (`8:19`).
- **Audio:** `unverified` *(not analyzed from browser frames; mastered via Cutframe `-14 LUFS` + `0.16` music rules)*.
