# Style: 3D Claymorphic Vertical Reel (`clay-3d-reel`)

- **Slug:** `clay-3d-reel`
- **Supports:** `code`
- **Recommended:** `code` *(Deterministic HTML/CSS/SVG/GSAP claymorphism with zero text artifacts)*
- **Last Updated:** `2026-12-26`
- **Aliases:** `clay-3d`, `3d-clay`, `claymorphism-reel`, `mint-clay-reel`
- **Canvas:** `1080x1920` (9:16 vertical, `30fps`)
- **Source:** `trained-from-video` (distilled from 3 agreeing 9:16 claymorphic explainer Reels; 2 user-owned reference sheets stored in `../video-design-sheets/clay-3d-reel/`)
- **Confidence:** `high` *(16/16 frames agree across 3 reference videos; audio unverified from frames, mastered via Cutframe audio rules)*

## Contents
- [One-Sentence Look](#one-sentence-look)
- [Color Tokens & Brand-Swap Rules](#color-tokens--brand-swap-rules)
- [Typography & 2-Line Color-Coded Header Lockup](#typography--2-line-color-coded-header-lockup)
- [9:16 Mobile Safe Zones & Atmospheric Depth](#916-mobile-safe-zones--atmospheric-depth)
- [8 Recurring Clay UI Component Archetypes](#8-recurring-clay-ui-component-archetypes)
- [Caption Band Mechanics (3-State Active Word)](#caption-band-mechanics-3-state-active-word)
- [Zero-Glitch Headless Chromium (SwiftShader) Motion Rules](#zero-glitch-headless-chromium-swiftshader-motion-rules)
- [Gold-Standard HTML/CSS/GSAP Reference Snippet](#gold-standard-htmlcssgsap-reference-snippet)
- [Avoid](#avoid)
- [Evidence Log](#evidence-log)

---

## One-Sentence Look
Soft tactile 3D claymorphic white UI cards floating over a calm radial sage-mint studio backdrop with matte drifting edge spheres, bold 2-line color-coded headlines, and high-contrast yellow active-word captions. *(observed)*

## Color Tokens & Brand-Swap Rules
Default soft-mint studio palette *(observed across all 3 reference videos; frame-sampled values matched to clean CSS hex tokens)*:

| Role | Token / Hex | Usage |
|---|---|---|
| **Canvas Backdrop** | `#EBF2EC` (radial `#F4F8F4` -> `#DFEAE0`) | Full-bleed calm studio canvas with subtle center glow |
| **Primary Clay Surface** | `#FFFFFF` (`border-radius: 34px–42px`) | Extruded white clay cards, pill rows, app windows |
| **Clay Bevel Lip** | `#D5E0D7` -> `#C2D1C6` | Stepped 4px / 8px / 12px bottom rim shadows for physical thickness |
| **Primary Ink** | `#18201B` | Kicker headers, primary card titles, spoken caption words |
| **Secondary Ink** | `#54625A` / `#8C9892` | Subtitles, metadata chips, upcoming muted caption words |
| **Primary Accent** | `#6C4DF6` *(vibrant violet)* | Solution/step headlines, focus badges, product icons, send pills |
| **Alert Accent** | `#E84C4F` *(coral red)* | Pain-point headlines, broken/myth states, red X badges |
| **Success Accent** | `#17A36B` *(emerald green)* | Verified checkmarks, free/zero-cost metrics, final CTA button |
| **Caption Highlight** | `#FFE047` fill + `#141815` ink | Active spoken word pill with tight `4px–8px` padding |

**Brand-Swap Rule:** When the user supplies a specific brand palette, swap Canvas, Primary Accent, Alert Accent, and Caption Highlight tokens while keeping the 3D clay geometry, bevel depth, safe zones, typography contrast, and SwiftShader motion rules intact.

## Typography & 2-Line Color-Coded Header Lockup
Every scene anchors the upper canvas with a centered 2-line geometric sans-serif header *(observed)*:
- **Line 1 (Kicker / Setup):** `30px–36px`, SemiBold/Bold (`600–700`), `#18201B` (short 2–4 word setup phrase).
- **Line 2 (Hero Punchline):** `56px–70px`, ExtraBold (`800–900`), tight tracking (`-0.02em`), color-coded by emotional beat:
  - **Coral Red (`#E84C4F`)** for problem, pain point, error, or myth beats.
  - **Vibrant Violet (`#6C4DF6`)** for solution, step-by-step walkthrough, reveal, or CTA beats.

## 9:16 Mobile Safe Zones & Atmospheric Depth
Frame every scene tightly for phone feeds with zero dead vertical voids *(observed)*:
- **Stage Padding:** `padding: 188px 72px 490px` inside `1080x1920`.
- **Hero Clay Card Bounds:** Size primary cards to `870px–900px` wide and `750px–820px` tall so they anchor the upper two-thirds cleanly above captions.
- **Caption Band Safe Zone:** `bottom: 240px–380px`, `max-width: 920px`, centered, staying strictly above Instagram Reels / Shorts / TikTok bottom UI chrome.
- **Atmospheric Clay Spheres (`v4_3d_clean` signature):** Float 3–5 large smooth matte radial-gradient 3D spheres partially peeking from the 4 canvas edges (top-left, top-right, bottom-left, bottom-right) on slow pure 2D `x`/`y` drift tracks behind the cards.

## 8 Recurring Clay UI Component Archetypes
Mix and match these proven scene layouts every 3–6 seconds so visual momentum never stalls *(observed across all 3 videos)*:
1. **2-Column Split Comparison / Metric + Poster Card:** Left column with 2 stacked compact metric clay tiles; right column with a rich gradient product/poster card + animated price/action badge and pointer cursor click.
2. **Stacked Pill Checklist / Pain-Point Rows:** 3–4 full-width extruded white pill bars (`border-radius: 26px–32px`), each with a colorful rounded-square icon badge on the left, bold title + subtle subtitle in the middle, and circular status badge on the right (soft coral X or emerald checkmark).
3. **Interactive Settings / Toggle Stack:** Pill rows showing an animated pill switch toggling ON/OFF plus a clean breadcrumb pill below.
4. **App Window / Prompt Input Card:** Minimal window chrome, live blinking typing cursor (`|`), pill tag chip, and vibrant violet circular send button clicked by an animated pointer cursor.
5. **Product Hero Reveal Card:** Centered glowing app-icon clay tile, horizontal fill progress bar, and a 2x2 grid of platform compatibility chips popping in sequentially with green checkmarks.
6. **Exploded Isometric Layer Stack + Checklist:** 3–5 angled vibrant layered planes stacked in strict paint order (`z-index: 1..N`) above progressive emerald-checked feature pills.
7. **Myth-Buster + Dark Live-Type Strip:** Centered white verdict card with bold red X badge paired with a high-contrast dark charcoal pill (`#151B1E`) showing live typed multilingual/code text + cursor.
8. **Proof Collage Grid + Final CTA Card:** Multi-thumbnail proof card with 3 pill stat chips, closing on a clean centered CTA card featuring 3 pill badges and a wide emerald green `#17A36B` button clicked by a cursor.

## Caption Band Mechanics (3-State Active Word)
- Group aligned Whisper output into tight **2–4 word chunks** centered horizontally *(observed)*.
- Render 3 crisp word states:
  - **Spoken words:** Bold `#18201B` ink.
  - **Active spoken word:** Tight `#FFE047` warm yellow rounded highlight block (`border-radius: 8px`, `padding: 2px 10px`) with `#141815` ExtraBold ink locked strictly to word `[start, end]`.
  - **Upcoming words in chunk:** Soft muted `#8C9892` ink so the eye tracks forward smoothly.

## Zero-Glitch Headless Chromium (SwiftShader) Motion Rules
1. **Never Nest `transform-style: preserve-3d`:** Prevents Z-buffer half-card slicing and clipped `border-radius`.
2. **One `.rig-3d` Per `.stage-box`:** Set `perspective: 1400px` on `.stage-box`; apply 3D swing entrances (`rotationX`, `rotationY`, `scale`) to a single `.rig-3d` container (`backface-visibility: hidden`) and pop child pills/cards on flat `y` + `scale` planes.
3. **No Fractional Rotation Sweeps During Holds:** Settle into a crisp hero tilt (`restX: 3..5`, `restY: -5..5`) and drift purely vertically (`y: 0 -> -10 -> 0`) during holds to prevent multi-shadow subpixel shimmer.
4. **Stepped `box-shadow` Extrusion:** Build clay card thickness with stacked bottom rim shadows (`4px`, `8px`, `12px`) + top inner white highlight (`inset 0 2px 0 rgba(255,255,255,0.9)`) + soft ambient shadow.
5. **Isolated Isometric Stacks:** Apply `transformPerspective: 900, rotationX: 50, rotationZ: -22` individually per layer (`z-index: 1..N`) with separated `x`/`y` offsets, never inside a sibling checklist container.
6. **Eliminate Blank Start Frames:** Start the first visible element at **`sceneStart + 0.03s`** (verified against mid-fade blank frames observed in baseline renders around `t=26.57s`).

## Gold-Standard HTML/CSS/GSAP Reference Snippet
Match this exact shadow stack, bevel extrusion, single-rig perspective, and spring cadence:

```html
<style>
  .stage-box { width: 1080px; height: 1920px; padding: 188px 72px 490px; perspective: 1400px;
    background: radial-gradient(circle at 50% 35%, #F4F8F4 0%, #EBF2EC 55%, #DFEAE0 100%); }
  .rig-3d { backface-visibility: hidden; transform-origin: 50% 45%; }
  .clay-card { width: 880px; border-radius: 38px; background: #FFFFFF; padding: 44px;
    box-shadow: inset 0 2px 0 rgba(255,255,255,0.95), 0 4px 0 #DCE6DE, 0 8px 0 #CFDCD2,
      0 12px 0 #C2D1C6, 0 28px 54px rgba(24,32,27,0.14); }
  .kicker { font: 700 34px/1.2 'Plus Jakarta Sans', sans-serif; color: #18201B; text-align: center; }
  .headline { font: 800 66px/1.06 'Plus Jakarta Sans', sans-serif; color: #6C4DF6; letter-spacing: -0.02em; text-align: center; }
  .cap-active { background: #FFE047; color: #141815; border-radius: 8px; padding: 2px 10px; font-weight: 800; }
</style>
<script>
  // Single-rig 3D settle + pure vertical hover drift (zero SwiftShader shimmer)
  tl.fromTo('.rig-3d', { opacity: 0, y: 70, rotationX: 16, rotationY: -10, scale: 0.92 },
    { opacity: 1, y: 0, rotationX: 4, rotationY: -4, scale: 1, duration: 0.65, ease: 'back.out(1.4)' }, sceneStart + 0.03)
    .to('.rig-3d', { y: -10, duration: 1.8, yoyo: true, repeat: 1, ease: 'sine.inOut' }, sceneStart + 0.72)
    .from('.pill-row', { opacity: 0, y: 26, scale: 0.94, stagger: 0.14, duration: 0.42, ease: 'power3.out' }, sceneStart + 0.30);
</script>
```

## Avoid
- Nested `transform-style: preserve-3d` (causes Z-buffer card slicing in headless Chromium).
- Fractional continuous `rotateX`/`rotateY` sweeps during holds (causes multi-shadow shimmer).
- Dark harsh neon backgrounds or sharp `0px` flat rectangles that break tactile mint-clay depth.
- Captions sitting below `bottom: 240px` where Reels/Shorts UI overlaps text.

## Evidence Log
- **Real Reference Sheets (`../video-design-sheets/clay-3d-reel/sheet_01.jpg`, `sheet_02.jpg`):** Two 16-frame contact sheets extracted from `1080x1920`, `30fps`, `44.6s` claymorphic Reels confirming matte edge clay spheres (`t=0.87s..43.70s`), 2-column comparison, exploded isometric layer stack, dark live-type pill, proof grid, and emerald CTA button.
- **Synthetic Blueprint (`../video-design-sheets/clay-3d-reel/sheet_03.jpg`):** Original 6-panel HTML/CSS/SVG component & safe-zone blueprint rendered via `chrome-headless-shell` (visually verified).
- **Additional Non-Shipped Reference Study:** `720x1280`, `30fps`, `38.23s` — confirmed toggle switch rows, chat/prompt input card, and 3-state yellow caption highlight grammar (pure layout traits distilled; zero third-party handles or artwork stored).
