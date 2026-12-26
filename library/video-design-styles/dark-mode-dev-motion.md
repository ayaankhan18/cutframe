# Style: Dark-Mode Developer Motion Graphics (`dark-mode-dev-motion`)

- **Slug:** `dark-mode-dev-motion`
- **Supports:** `both`
- **Recommended:** `code` *(Pixel-accurate split-pane terminals, JSX/code diff cards, semantic glowing node diagrams, benchmark bars, and beat-synced kinetic typography; `ai` fallback for volumetric dark lighting or 3D hardware shots)*
- **Last Updated:** `2026-12-26`
- **Aliases:** `dark saas`, `dev motion graphics`, `kinetic dev explainer`, `cli-motion`
- **Canvas:** Dual-ratio — **`1920x1080`** (16:9 YouTube/dev-tool launch widescreen, `30fps`) and **`1080x1920`** (9:16 Reels/Shorts/TikTok, `30fps`)
- **Source:** `trained-from-video` *(live-studied across 5 distinct dark-mode developer launch and motion-design videos on YouTube; zero third-party logos, handles, or copyrighted artwork reproduced in blueprints)*
- **Confidence:** `high` *(consistent obsidian-to-charcoal surface stepping, 1px hairline and glowing semantic borders, macOS terminal/diff chrome, monospace telemetry/keycap badges, and single-focal-word kinetic discipline observed across all 5 studied videos)*

## Contents
- [One-Sentence Look](#one-sentence-look)
- [Dark Surface Hierarchy & Semantic Color Tokens](#dark-surface-hierarchy--semantic-color-tokens)
- [Typography, Keycaps & Telemetry Micro-HUD](#typography-keycaps--telemetry-micro-hud)
- [Dual-Ratio Safe Zones (16:9 & 9:16)](#dual-ratio-safe-zones-169--916)
- [7 Pure HTML/CSS/SVG Component Archetypes](#7-pure-htmlcsssvg-component-archetypes)
- [Pacing, Motion & Caption Band Mechanics](#pacing-motion--caption-band-mechanics)
- [Zero-Glitch Headless Chromium (SwiftShader) Motion Rules](#zero-glitch-headless-chromium-swiftshader-motion-rules)
- [Gold-Standard HTML/CSS/GSAP Reference Snippet](#gold-standard-htmlcssgsap-reference-snippet)
- [Avoid](#avoid)
- [Evidence Log](#evidence-log)

---

## One-Sentence Look
High-craft dark-mode developer explainer motion rendered on ultra-deep obsidian canvases — pairing beat-synced geometric kinetic typography with crisp `1px`-bordered macOS terminals, emerald code diffs, glowing semantic node diagrams, benchmark bars, and monospace keycap shortcuts. *(observed)*

## Dark Surface Hierarchy & Semantic Color Tokens
Never dump flat `#000000` cards with harsh thick white borders, and never assign decorative rainbow colors without meaning. Use stepped obsidian/charcoal surfaces plus **role-based semantic tokens** (swappable via CSS variables so any developer product adapts cleanly without hardcoding a single brand) *(observed; frame-sampled across 5 real dev videos)*:

| Role | Token | Default Hex | Semantic Meaning & Usage |
|---|---|---|---|
| **Obsidian Canvas Backdrop** | `--bg-obsidian` | `#08090C` / `#0A0B0F` | Deep matte stage with subtle radial vignette, micro-dots, or faint `->` arrow matrix |
| **Elevated Window / Shell** | `--surface-shell` | `#0E1015` / `#13161E` | macOS terminal windows, editor frames, benchmark panels, architecture containers |
| **Nested Card / Block** | `--surface-card` | `#181B24` *(1px `#262B38` border)* | Collapsible CLI command blocks, nested prompt rows, keycap chips |
| **Primary Ink** | `--ink-primary` | `#F3F5F8` | Kinetic display words, active headers, primary prompt copy |
| **Secondary / Legacy Ink** | `--ink-muted` | `#8B93A5` / `#525866` | Legacy baseline bars, file-path metadata, telemetry stamps, line numbers |
| **Win / Diff / Storage Accent** | `--sem-mint` | `#22C55E` / `#2FD19B` | Completed CLI checkmarks (`✓`), diff addition backgrounds (`#0B2114`), faster benchmark bars, storage/data pipelines |
| **Subject / Compute / Active** | `--sem-amber` | `#F5A623` / `#D98A42` | Compute/CPU nodes, generating/pending status dots, animated headline underlines |
| **Action / Step / Command** | `--sem-blue` | `#4C7CFF` / `#60A5FA` | CLI commands, action buttons, interactive steps, function identifiers |
| **Focus / Alert / Problem** | `--sem-coral` | `#F24822` / `#E14444` | Single focal kinetic word (`PURPOSE.`), AI launcher edge rim, bottleneck or cost warnings |

**Brand-Swap & Restraint Rule (Anti-Hardcoding):** Keep the obsidian/charcoal surface hierarchy fixed, use **at most 1–2 semantic accents per scene**, and freely override `--sem-mint` / `--sem-coral` / `--sem-blue` to match the user's product accent whenever brand consistency takes precedence over multi-state color coding. Optionally wrap floating dark macOS windows in a soft warm or cool studio frame only when illustrating desktop context.

## Typography, Keycaps & Telemetry Micro-HUD
- **Kinetic Display & Section Headings:** Bold geometric/condensed sans-serif (`Inter` / `Space Grotesk` / `Segoe UI`, weights `700–900`, tight `-0.03em` tracking). Highlight ONLY ONE focal word or phrase per beat via accent color or animated curved underline. *(observed)*
- **Monospace Code, Paths & Metrics:** Crisp monospace (`JetBrains Mono` / `Cascadia Mono` / `Consolas`) for terminal logs, file paths (`~/projects/api-service`), gutter line numbers, speedup badges (`78% FASTER`), and subtle corner HUD telemetry (`• LIVE`, `P50 · P95 · P99`, timecodes). *(observed)*
- **Keyboard Keycap Pills:** Compact bordered dark chips (`^C`, `ESC`, `⌘K`, `↵`) anchored in card footers or headers to signal authentic developer ergonomics. *(observed)*

## Dual-Ratio Safe Zones (16:9 & 9:16)

| Zone | `1920x1080` (16:9 Dev Launch / Explainer) | `1080x1920` (9:16 Reels / Shorts) |
|---|---|---|
| **Outer Safe Padding** | `64px 96px 76px 96px` | `180px 64px 420px 64px` |
| **Kinetic Headline / HUD Zone** | Full-stage asymmetrical quadrants (`96px–140px`) or top-left header (`48px–64px`) + corner mono telemetry | Centered top 2-line punchline (`48px–60px` bold) with single semantic color word or underline |
| **Primary Terminal / Diagram Stage** | `1560px x 760px` split-pane terminal, code diff, node diagram, or benchmark card | `940px x 780px` single-pane terminal, 2-node vertical stack, or compact 3-row benchmark card |
| **Keycap & Status Footer** | Bottom-left/right inside window chrome (`14px` mono chips) | Directly inside the bottom of the focal UI card above captions |
| **Caption Band** | Optional subtle bottom bar (`bottom: 44px`, `max-width: 1180px`) | Mandatory safe band (`bottom: 240px–360px`, `max-width: 920px`) |

## 7 Pure HTML/CSS/SVG Component Archetypes
Switch archetypes every 2–4 seconds on vocal or rhythmic beats to keep developer audiences hooked *(observed across all 5 studied videos)*:
1. **Asymmetrical Kinetic Headline + Corner Telemetry HUD:** Deep obsidian canvas with 3–4 oversized staggered display words (`EVERY / FRAME / ON / PURPOSE.`), one focal word in `--sem-coral` or `--sem-amber`, subtle dot bokeh behind the punch word, and tracked monospace corner stamps.
2. **Split-Pane macOS Terminal + Collapsible CLI Blocks:** Dark macOS window with traffic-light dots, left/right panes separated by a crisp `1px` `--sem-mint` vertical divider, bordered command blocks showing mint checkmarks (`✓`), amber active indicator (`● Generating...`), and bottom keycap hints (`^C`, `⌘K`).
3. **1px Bordered Code Diff Editor Card:** Dark editor shell with a `2px` mint-underlined active tab (`Requested Edit`), gutter line numbers, deep emerald diff addition fill (`#0B2114`) with crisp syntax highlighting, and clean `ESC` / `Apply` action bar.
4. **Glowing Semantic Architecture Node Pipeline:** Pure obsidian canvas with an outer `1px` dark-slate grouping frame containing `1px` glowing semantic cards (e.g., amber `Compute` + mint `Storage`, `10%` tinted inner fill + subtle outer glow) connected by a vertical `2px` glowing trace with animated circular packet nodes.
5. **Before-vs-After Benchmark Comparison Bars:** Dark window accented with a faint `->` arrow matrix top/bottom, pairing muted slate `LEGACY` baseline bars against vibrant `--sem-mint` `NEW ENGINE` bars, inline latency tags (`1.8s` vs `0.4s`), and right-aligned uppercase speedup callouts (`78% FASTER`).
6. **Luminous 1px-Bordered AI / Command Prompt Card:** Slightly tilted dark translucent launcher card framed by a glowing `1px` accent border, showing a prompt input row, tool-step completion row (icon + mint checkmark ring), inline accent-highlighted response span, and `Paste to ↵` / `Actions ⌘K` footer chips.
7. **Kinetic Checklist / File-Tree Reveal:** Vertical stack of `1px` bordered dark items popping sequentially with spring easing (`back.out(1.5)`), turning pending amber dots into mint checkmarks synced to narrated steps.

## Pacing, Motion & Caption Band Mechanics
- **Pacing & Motion:** Snappy, rhythmic spring entrances (`power3.out` for window reveals, `back.out(1.4)` for checkmarks/badges, crisp `0.25s–0.45s` bar fills and word snaps synced to spoken beats or `120–130 BPM` cadence). Never leave static dead frames longer than 3 seconds without a cursor pulse, packet dot, or new CLI line. *(observed)*
- **9:16 Vertical Captions (Mandatory):** 2–4 word chunks in bold geometric sans with high-contrast `--sem-mint` (`#07130B` ink) or `--sem-amber` active-word highlight pill inside the `bottom: 240px–360px` safe band.
- **16:9 Horizontal Captions (Optional):** Omit during full-bleed kinetic typography beats; use a slim bottom-third caption line during terminal or architecture walkthroughs.

## Zero-Glitch Headless Chromium (SwiftShader) Motion Rules
1. **Crisp 1px Glowing Borders Without Heavy Filter Thrash:** Create neon/semantic card glows using static `box-shadow: 0 0 24px rgba(47, 209, 155, 0.18)` + `1px solid #2FD19B` + low-opacity tinted background (`rgba(47, 209, 155, 0.10)`) — never animate large SVG `feGaussianBlur` filters per frame in SwiftShader.
2. **Smooth 2D Packet Pulses & Bar Fills:** Animate benchmark bars via `scaleX` (`transform-origin: left`) and architecture data packets via `translateY` (`GPU/compositor-friendly transform`), avoiding layout-reflowing `width`/`top` animations that stutter at 30fps.
3. **Subtle Background Texture Without Shimmer:** Render faint arrow grids or micro-dot bokeh as crisp static CSS `background-image` patterns or low-opacity inline SVG paths (`opacity: 0.06–0.12`) so H.264/YUV420 compression never causes banding flicker.
4. **Immediate Beat-0 Entry (`sceneStart + 0.03s`):** Paint the obsidian canvas, window shell, and opening kinetic word immediately at `sceneStart + 0.03s` — zero black dead frames between scenes.

## Gold-Standard HTML/CSS/GSAP Reference Snippet
Swap `--sem-mint`, `--sem-amber`, or `--sem-coral` to adapt to any developer tool brand while preserving obsidian depth and semantic clarity:

```html
<style>
  :root {
    --bg-obsidian: #08090C;
    --surface-shell: #111419;
    --border-subtle: #262B33;
    --sem-amber: #D98A42;
    --sem-mint: #2FD19B;
    --ink: #F3F5F8;
  }
  .dev-stage { background: radial-gradient(circle at 50% 55%, #0D1415 0%, var(--bg-obsidian) 70%); color: var(--ink); }
  .arch-frame { background: var(--surface-shell); border: 1px solid var(--border-subtle); border-radius: 10px; padding: 20px; display: flex; gap: 18px; }
  .sem-node { width: 220px; height: 140px; border-radius: 8px; display: grid; place-items: center; font: 600 20px/1.2 Inter, sans-serif; }
  .sem-node.compute { background: rgba(217, 138, 66, 0.10); border: 1px solid var(--sem-amber); box-shadow: 0 0 24px rgba(217, 138, 66, 0.16); color: #F4C08A; }
  .sem-node.storage { background: rgba(47, 209, 155, 0.10); border: 1px solid var(--sem-mint); box-shadow: 0 0 24px rgba(47, 209, 155, 0.16); color: #5EEAD4; }
  .bench-bar { height: 12px; border-radius: 3px; transform-origin: left center; }
  .bench-bar.win { background: var(--sem-mint); }
</style>
<script>
  // Crisp node reveal + compositor-safe packet pulse + benchmark bar scaleX
  tl.from('.sem-node', { y: 24, opacity: 0, stagger: 0.14, duration: 0.45, ease: 'power3.out' }, sceneStart + 0.03)
    .fromTo('.packet-dot', { y: 0, opacity: 0 }, { y: 110, opacity: 1, duration: 0.75, ease: 'power1.inOut', repeat: 2 }, sceneStart + 0.45)
    .from('.bench-bar.win', { scaleX: 0, duration: 0.55, stagger: 0.12, ease: 'power3.out' }, benchBeatStart);
</script>
```

## Avoid
- Light/white backgrounds (use `clean-light-explainer` or `saas-product-ui-motion` Light Studio Mode instead).
- Hardcoding a single vendor's logo, product name, or rigid single-color look that breaks semantic visual clarity.
- Using 4+ bright neon accents simultaneously in one card — keep each scene focused on 1–2 semantic roles.
- Raw, unframed full-screen IDE captures with tiny unreadable 10px code instead of cleanly zoomed, generously padded terminal/diff cards.

## Evidence Log
- **Synthetic Blueprint (`../video-design-sheets/dark-mode-dev-motion/sheet_01.jpg`):** Original royalty-free, domain-agnostic 6-panel HTML/CSS/SVG blueprint rendered via `chrome-headless-shell` (`1600x960`) and visually verified via `read_file`.
- **Real Video Study Sheet (`../video-design-sheets/dark-mode-dev-motion/sheet_02.jpg`):** 6 uncropped 16:9 real video frames captured across 5 distinct dark-mode developer YouTube videos (YouTube chrome removed; study reference only — never copy third-party logos, handles, or artwork) and visually verified via `read_file`.
- **Live Study 1 (`watch?v=SJExtzzI82c`, 0:15, paused `0:12` verified via screenshot):** Confirmed ultra-dark obsidian stage (`#0E0E0E`), asymmetrical condensed kinetic typography (`EVERY / FRAME / ON / PURPOSE.`), single burnt-coral focal word (`#F24822`), subtle multicolor bokeh dots, and monospace corner HUD telemetry (`129 BPM`, `• REC`, timecode).
- **Live Study 2 (`watch?v=k9BRhSbVSpI`, 2:26, paused `0:56` & `1:14` verified via screenshot):** Confirmed macOS traffic-light dark shell (`#0E1015`), collapsible `1px` bordered CLI command cards with mint checkmarks (`✓`), `1px` emerald split-pane divider, amber pending indicator (`● Generating command...`), keycap badges (`^C`, `ESC`), and emerald-filled JSX diff block (`#0A2212`) with syntax highlighting (`1:14`).
- **Live Study 3 (`watch?v=wLAeC-r4kfE`, 3:28, paused `1:02` verified via screenshot):** Confirmed pure obsidian `#060708` canvas, outer `1px` dark-slate container (`#15181C` / `#262A30`), glowing `1px` semantic cards (`Compute` in amber `#D98A42`, `Storage` in mint `#2FD19B`), and glowing vertical emerald pipeline trace with circular pulse nodes.
- **Live Study 4 (`watch?v=gBLl4nhC_HY`, 3:23, paused `1:01` verified via screenshot):** Confirmed dark `#070809` benchmark window framed by faint `->` arrow rows, slate `#525866` `LEGACY` bars vs. vibrant `#22C55E` `FORGE` bars, inline latency values (`1.8S` vs `0.8S`), and tracked uppercase monospace speedup callouts (`75% FASTER`, `34% FASTER`).
- **Live Study 5 (`watch?v=czz9Tbf8VaE`, 0:51, paused `0:41` verified via screenshot):** Confirmed dark translucent AI launcher card (`#1C1415`) with luminous `1px` coral-red perimeter border (`#E14444`), tool-execution row with mint checkmark ring, inline colored text emphasis, and `Paste to ↵` / `Actions ⌘ K` keycap footer.
- **Audio:** `unverified` *(not analyzed from browser frames; mastered via Cutframe `-14 LUFS`, `-1.5 dBTP`, and crisp UI click/keystroke/whoosh SFX rules)*.
