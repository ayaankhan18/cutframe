# Style: Dev / SaaS Product UI Motion (`saas-product-ui-motion`)

- **Slug:** `saas-product-ui-motion`
- **Supports:** `both`
- **Recommended:** `code` *(Crisp browser/app UI mockups, 1px specular borders, cursor click ripples, and live micro-copy; `ai` fallback for cinematic 3D studio hardware or volumetric hero shots)*
- **Last Updated:** `2026-12-26`
- **Aliases:** `dev style`, `saas animation`, `product motion`, `product-launch-ui`
- **Canvas:** Dual-ratio — **`1920x1080`** (16:9 YouTube/product launch widescreen, `30fps`) and **`1080x1920`** (9:16 Reels/Shorts/TikTok, `30fps`)
- **Source:** `trained-from-video` *(live-studied across 3 distinct SaaS product launch videos on YouTube covering light-studio glass UI, high-contrast split-rail web tours, and dark-mode precision macro UI; zero third-party logos, handles, or copyrighted artwork reproduced in blueprints)*
- **Confidence:** `high` *(consistent surface elevation hierarchy, 1px hairline border craft, single-accent discipline, macro UI isolation, and crisp cursor/popover choreography observed across all 3 studied videos)*

## Contents
- [One-Sentence Look](#one-sentence-look)
- [Dual Canvas Modes & Brand-Swappable Color Tokens](#dual-canvas-modes--brand-swappable-color-tokens)
- [Typography & Micro-Copy Hierarchy](#typography--micro-copy-hierarchy)
- [Dual-Ratio Safe Zones (16:9 & 9:16)](#dual-ratio-safe-zones-169--916)
- [7 Pure HTML/CSS/SVG Component Archetypes](#7-pure-htmlcsssvg-component-archetypes)
- [Pacing, Motion & Caption Band Mechanics](#pacing-motion--caption-band-mechanics)
- [Zero-Glitch Headless Chromium (SwiftShader) Motion Rules](#zero-glitch-headless-chromium-swiftshader-motion-rules)
- [Gold-Standard HTML/CSS/GSAP Reference Snippet](#gold-standard-htmlcssgsap-reference-snippet)
- [Avoid](#avoid)
- [Evidence Log](#evidence-log)

---

## One-Sentence Look
Sleek, software-first product launch motion that turns clean browser/app UI controls into cinematic focal points — using crisp `1px` hairline/frosted cards, deliberate macro zooms into 1–3 active controls, snappy cursor-click choreography, and a single swappable brand accent on either a **Dark Precision** or **Light Studio** stage. *(observed)*

## Dual Canvas Modes & Brand-Swappable Color Tokens
Never hardcode a single company's brand palette into this style. Choose **Dark Precision Mode** (developer/pro SaaS) or **Light Studio Mode** (collaborative/enterprise SaaS) — or pair them via high-contrast split rails — and swap ONLY `--brand-accent` to match the user's product *(observed; frame-sampled neutral scales matched to clean CSS custom properties)*:

| Role | Dark Precision Mode | Light Studio Mode | Usage |
|---|---|---|---|
| **Canvas Backdrop (`--bg-canvas`)** | `#0B0D12` -> `#141824` *(subtle radial studio glow)* | `#F4F7FC` -> `#DCE7FB` *(or pure `#FFFFFF` on split-rail stage)* | Full-bleed atmospheric stage behind floating UI windows |
| **Elevated UI Surface (`--surface`)** | `#13161F` / `#171A24` *(subtle top-lit gradient)* | `#FFFFFF` / `rgba(255,255,255,0.88)` *(frosted card)* | Browser frames, feature popovers, diagnostic and metric cards |
| **Hairline / Specular Border (`--border`)** | `rgba(255,255,255,0.12)` *(top rim `0.22`)* | `#E2E8F0` *(or `rgba(255,255,255,0.72)` on colored glass)* | Razor-thin `1px` borders separating UI depth layers without heavy shadows |
| **Primary Ink (`--ink`)** | `#F3F5F9` | `#0F172A` | Feature headlines, active controls, modal titles |
| **Secondary / Muted Ink (`--muted`)** | `#8E95A5` | `#64748B` | Sublabels, inactive stepper items, metadata timestamps |
| **Swappable Brand Accent (`--brand-accent`)** | `#5E6AD2` *(default indigo — swap to user brand hex)* | `#3B82F6` *(default cobalt — swap to user brand hex)* | Active checkboxes, toggle fills, comment pins, highlight pills, browser chrome strip |
| **Semantic Status Accents** | `#10B981` *(healthy/live)*, `#EA580C` *(input/action)* | `#10B981` *(score ring/ready)*, `#EA580C` *(input badge)* | Live status dots, score gauges (`98`–`100`), workflow state micro-pills |

**Brand-Swap Rule (Anti-Hardcoding):** Treat `--brand-accent` and Canvas Mode (Dark vs. Light) as runtime theme variables, not fixed constants. Keep neutral backgrounds, `1px` specular/hairline borders, and single-accent-per-scene restraint intact so any SaaS product looks native without inheriting another brand's visual identity.

## Typography & Micro-Copy Hierarchy
- **Primary Display & UI Labels:** Neutral geometric/grotesque sans-serif (`Inter` / `Segoe UI` / `Plus Jakarta Sans`, weights `500–800`, tight `-0.02em` headline tracking). Keep visible UI copy scannable (1–5 words per control row). *(observed)*
- **Monospace Micro-Copy:** Crisp tabular monospace (`JetBrains Mono` / `Consolas`) exclusively for live URLs (`preview-84a2.app.example`), git branches (`feat/onboarding`), timestamps (`08:45 UTC`), numeric score rings (`99`), and inline code blocks. *(observed)*
- **Uppercase Micro-Pills:** Compact tracked uppercase tags (`10px–13px`, `letter-spacing: 0.06em`, `font-weight: 800`) for workflow node types (`TRIGGER`, `INPUT`, `ACTION`) and preview kickers (`LIVE PREVIEW`). *(observed)*

## Dual-Ratio Safe Zones (16:9 & 9:16)

| Zone | `1920x1080` (16:9 Product Launch) | `1080x1920` (9:16 Reels / Shorts) |
|---|---|---|
| **Outer Safe Padding** | `64px 96px 76px 96px` | `180px 64px 420px 64px` |
| **Headline / Stepper Lockup** | Left rail (`280px–340px` wide) or top-left header (`52px–68px` bold) | Centered top 2-line headline (`48px–60px` bold) with `--brand-accent` highlight pill |
| **Primary UI Window Stage** | `1280px–1620px` wide floating browser/popover stage centered or right-of-rail | `940px x 820px` tightly cropped focal UI card (zoomed into 1–3 controls max) |
| **Cursor & Micro-Callouts** | Crisp `24px–32px` vector cursor + spring-in comment pin / floating status pill | Oversized `36px` vector cursor + bold single-row popover so mobile viewers read effortlessly |
| **Caption Band** | Optional subtle bottom bar (`bottom: 44px`, `max-width: 1180px`) | Mandatory safe band (`bottom: 240px–360px`, `max-width: 920px`) |

## 7 Pure HTML/CSS/SVG Component Archetypes
Rotate visual archetypes every 2.5–5 seconds to sustain launch-reel energy without crowding any frame *(observed across all 3 studied videos)*:
1. **Hero Floating UI Card + Ambient Parallax Depth:** Central crisp frosted panel (`1px` border, diffused shadow) flanked by softly recessed side UI panels and a floating live status pill (`Resolving in progress...` with pulsing green dot).
2. **Browser Frame + Animated Cursor Click Ripple & Comment Pin:** Rounded browser window with colored top chrome bar and monospace preview URL; an animated SVG cursor travels onto a target element, triggers an expanding radial click ring, and pops a numbered spatial pin (`1`) + dark collaborator avatar dock.
3. **Dark Macro Popover + Specular Edge Toggle Zoom:** Tight close-up of a single elevated popover card (`rotate(-2deg)` subtle tilt) with `1px` specular top edge, interactive checkboxes filling sequentially in `--brand-accent`, and a sliding toggle switch (`Deploy when ready`).
4. **Frosted Glassmorphic Workflow Sequence:** Numbered circular nodes (`1`, `2`, `3`) connected by a thin vertical stem beside stacked translucent glass step cards, each labeled with a crisp semantic pill (`TRIGGER`, `INPUT`, `ACTION`) over a soft blurred parent modal.
5. **High-Contrast Split-Rail Stepper + Metric Score Grid:** Solid `#07080B` left typographic step rail (`Build -> Preview -> Ship`) paired against a clean `#F8FAFC` right stage showing a 2x2 or 2x3 deployment card grid with circular emerald score rings (`98`, `100`) and monospace branch tags.
6. **Collaborative Spec Table + Inline Mention Caret & Code Block:** Elevated dark document card featuring a clean 3-row state table, an active `--brand-accent` inline `@mention` pill with blinking caret, and a nested syntax-highlighted code snippet.
7. **Kinetic Headline + Single-Control Zoom Reveal:** Bold 2-line value proposition that scales cleanly aside as a single interactive command bar or toggle card slides up with `power3.out` easing.

## Pacing, Motion & Caption Band Mechanics
- **Pacing & Motion:** Smooth, confident ease-out curves (`power3.out` / `expo.out` for window entries and camera zooms; snappy `back.out(1.4)` for cursor click pins, checkboxes, and pill reveals). Hold settled UI frames `1.2s–2.2s` crystal-sharp so viewers can actually read the interface before the next zoom or cut. *(observed)*
- **9:16 Vertical Captions (Mandatory):** 2–4 word phrase chunks in crisp bold grotesque sans with active-word `--brand-accent` pill fill (`#FFFFFF` ink) over a high-contrast surface — never overlapping the focal UI card.
- **16:9 Horizontal Captions (Optional):** Omit when kinetic UI headlines and left-rail steppers carry the message, or place a slim bottom-third bar.

## Zero-Glitch Headless Chromium (SwiftShader) Motion Rules
1. **Simulate Macro Depth Without Heavy Real-Time Blur:** Never animate `backdrop-filter: blur()` or large `filter: blur()` values per frame in SwiftShader (causes frame drops and banding). Instead, pre-bake subtle background opacity layers (`rgba(255,255,255,0.34)` translucent fills + static `blur(2px)` on non-moving background cards) and animate ONLY `transform` (`translate3d`, `scale`, subtle 2D `rotate`) and `opacity`.
2. **Zero Nested `preserve-3d` Card Stacks:** Achieve the signature macro tilt look using clean 2D `rotate(-2deg)` + layered `box-shadow` and `1px` specular top border (`border-top-color: rgba(255,255,255,0.26)`) rather than nested 3D transforms that jitter on software rasterizers.
3. **Razor-Sharp Settled Endpoints:** Keep scaled UI containers at crisp integer-friendly scales (`1.0` -> `1.08` max, or build native large-font macro cards directly at `1.0` scale) so text inside popovers never rasterizes blurry during zooms.
4. **Immediate Frame-1 Entry (`sceneStart + 0.03s`):** Render the studio gradient backdrop and opening UI anchor immediately at `sceneStart + 0.03s` — zero blank fade-in gaps.

## Gold-Standard HTML/CSS/GSAP Reference Snippet
Swap `--brand-accent` (and toggle `.mode-light` vs. `.mode-dark`) for any product without rewriting component geometry:

```html
<style>
  :root {
    --bg-canvas: #0B0D12;
    --surface: #151822;
    --border: rgba(255, 255, 255, 0.13);
    --border-top: rgba(255, 255, 255, 0.26);
    --ink: #F3F5F9;
    --muted: #8E95A5;
    --brand-accent: #5E6AD2; /* Swap per user brand */
  }
  .saas-stage { background: radial-gradient(circle at 65% 35%, #181D2C 0%, var(--bg-canvas) 68%); color: var(--ink); }
  .ui-popover {
    background: linear-gradient(180deg, #181C27 0%, var(--surface) 100%);
    border: 1px solid var(--border); border-top-color: var(--border-top);
    border-radius: 14px; padding: 18px 20px; transform: rotate(-2deg);
    box-shadow: 0 28px 60px rgba(0, 0, 0, 0.62);
  }
  .ui-check { width: 18px; height: 18px; border-radius: 5px; background: var(--brand-accent); color: #FFF; }
  .cursor-ripple {
    width: 48px; height: 48px; border-radius: 50%;
    border: 2px solid var(--brand-accent); background: rgba(94, 106, 210, 0.16);
  }
</style>
<script>
  // Smooth popover rise + cursor travel + crisp click ripple + checkbox confirmation
  tl.from('.ui-popover', { y: 36, opacity: 0, scale: 0.96, duration: 0.55, ease: 'power3.out' }, sceneStart + 0.03)
    .to('#ui-cursor', { x: 210, y: 124, duration: 0.48, ease: 'power2.inOut' }, sceneStart + 0.55)
    .fromTo('.cursor-ripple', { scale: 0.2, opacity: 0.9 }, { scale: 1.45, opacity: 0, duration: 0.45, ease: 'power2.out' }, sceneStart + 1.02)
    .from('.ui-check', { scale: 0.4, opacity: 0, stagger: 0.12, duration: 0.28, ease: 'back.out(1.6)' }, sceneStart + 1.05);
</script>
```

## Avoid
- Hardcoding a single third-party company's colors, logos, product copy, or UI chrome into reusable templates.
- Showing a full, zoomed-out 20-column dashboard with tiny unreadable text — always crop or macro-zoom into 1–3 active controls.
- Garish rainbow gradients, heavy 3D bevels, or competing accent hues in the same scene.
- Animating `backdrop-filter: blur()` frame-by-frame inside Chromium renders or pausing mid-transition on blurry text.

## Evidence Log
- **Synthetic Blueprint (`../video-design-sheets/saas-product-ui-motion/sheet_01.jpg`):** Original royalty-free, domain-agnostic 6-panel HTML/CSS/SVG blueprint rendered via `chrome-headless-shell` (`1600x960`) and visually verified via `read_file`.
- **Real Video Study Sheet (`../video-design-sheets/saas-product-ui-motion/sheet_02.jpg`):** 6 uncropped 16:9 real video frames captured across 3 distinct YouTube SaaS product launch videos (YouTube chrome removed; study reference only — never copy third-party logos, handles, or artwork) and visually verified via `read_file`.
- **Live Study 1 (`watch?v=awUYikrGsKk`, 1:36, paused `0:20` & `1:07` verified via screenshot):** Confirmed cool off-white-to-periwinkle light studio stage (`#F4F7FC` -> `#B7C7F7`) with volumetric light beams, floating frosted diagnostic card + `Resolving in progress...` status pill (`0:20`), and stacked translucent glass workflow cards (`1 / MESSAGE`, `2 / INPUT`, `3 / MESSAGE`) with vertical stem over a softly blurred background modal (`1:07`).
- **Live Study 2 (`watch?v=3m1FcGW6V4g`, 0:41, paused `0:20` & `0:28` verified via screenshot):** Confirmed high-contrast `#000000` left typographic stepper rail (`Develop / Preview -> Comment / Ship -> Inspect`) paired with a crisp `#FFFFFF` browser stage, animated cursor clicking a numbered spatial comment pin (`1`) with floating dark collaborator dock (`0:20`), and a 2x3 light dashboard card grid featuring circular emerald metric score rings (`94`–`100`) and monospace git-branch pills (`0:28`).
- **Live Study 3 (`watch?v=cqUgMrqNsog`, 0:53, paused `0:26` & `0:37` verified via screenshot):** Confirmed deep obsidian dark precision mode (`#090A0D`–`#14161D`) with `1px` specular top rim on elevated popovers, single indigo-violet accent (`#5E6AD2`) on active checkboxes and toggle switch (`0:26`), and angled macro framing isolating a structured state table, inline `@mention` caret pill, and nested syntax-highlighted code snippet (`0:37`).
- **Audio:** `unverified` *(not analyzed from browser frames; mastered via Cutframe `-14 LUFS`, `-1.5 dBTP`, and subtle soft-click/whoosh SFX rules)*.
