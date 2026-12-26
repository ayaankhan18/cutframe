# Style: <Human-Readable Style Name> (`<style-slug>`)

- **Slug:** `<style-slug>` *(lowercase kebab-case)*
- **Supports:** `code` | `ai` | `both`
- **Recommended:** `code` | `ai` *(brief reason why this engine wins for this look)*
- **Aliases:** `<alias-1>`, `<alias-2>`
- **Canvas:** `<width>x<height>` (`9:16` / `16:9` / `1:1`, `30fps`)
- **Source:** `trained-from-video` | `trained-from-brief` | `authored`
- **Confidence:** `high` | `medium` | `low`
- **Last Updated:** `YYYY-MM-DD`

## One-Sentence Look
<Describe the overall aesthetic in one crisp sentence.> *(observed / inferred)*

## Color Tokens & Brand-Swap Rules
*(Note: Frame-sampled hex values are approximate.)*

| Role | Token / Hex | Usage |
|---|---|---|
| **Canvas Backdrop** | `#000000` | Main background |
| **Primary Surface** | `#FFFFFF` | Cards / UI containers |
| **Primary Ink** | `#111111` | Headlines & primary copy |
| **Secondary Ink** | `#666666` | Subtitles & muted labels |
| **Primary Accent** | `#6C4DF6` | Focus states & key callouts |
| **Caption Highlight** | `#FFE047` + `#111111` | Active spoken word pill |

## Typography & Header Hierarchy
- **Kicker / Setup:** `<size, weight, tracking>` *(observed / inferred)*
- **Hero Headline:** `<size, weight, color-coding rule>` *(observed / inferred)*
- **Body / UI Labels:** `<size, weight, contrast>` *(observed / inferred)*

## Safe Zones & Framing
- **Stage Padding:** `<top right bottom left>`
- **Hero Subject Bounds:** `<width x height>`
- **Caption Band:** `<position, max-width, platform chrome clearance>`
- **Background Depth / Texture:** `<ambient elements, gradients, or grid>`

## Adaptive Composition & Richness Profile *(Inferred from Studied Videos — Never Hardcode Across Styles)*
- **Whitespace Intent:** `airy-illustrated` | `balanced` | `dense-editorial` *(derived from real reference footage)*
- **Active Stage Occupancy Band:** `<min>–<max>%` *(e.g., `25–55%` for sketch diagrams with rich Bezier journeys; `45–75%` for UI/editorial charts)*
- **Motion Cadence Ceiling:** `<2.5–4.0>s` *(max hold before a meaningful draw, transform, highlight, or zoom beat)*
- **Style-Authentic Richness Drivers:** `<what makes this style feel richly crafted rather than generic — e.g., progressive multi-node SVG drawings, marginalia annotations, cursor micro-interactions, semantic 1px glows>`

## Recurring Visual Component Archetypes
1. `<Archetype 1 — e.g., Split Comparison Card>`
2. `<Archetype 2 — e.g., Metric / Chart Reveal>`
3. `<Archetype 3 — e.g., CTA Closing Card>`

## Caption Band Mechanics
- **Chunking:** `2–4 words per line`
- **Word States:** `<spoken / active / upcoming styling>`

## Zero-Glitch Headless Chromium (SwiftShader) Motion Rules
- Never nest `transform-style: preserve-3d`.
- Trigger first visible element at `sceneStart + 0.03s`.
- `<Style-specific easing, entrance, hold, and transition rules>`

## Gold-Standard HTML/CSS/GSAP Reference Snippet
Include one 25–40 line copy-pasteable HTML/CSS/GSAP reference block locking exact shadows, border radius, typography hierarchy, and ease curves:

```html
<style>
  /* Paste exact surface, typography, and accent tokens here */
</style>
<script>
  /* Paste exact GSAP/CSS entrance + hold cadence anchored to sceneStart + 0.03 */
</script>
```

## Avoid
- `<Visual defects, clutter, or off-style habits to exclude>`

## Evidence Log
- **Reference Sheets:** `../video-design-sheets/<style-slug>/sheet_01.jpg` *(if stored)*
- **Key Frame Timestamps:** `<list observed timestamps behind the rules above>`
- **Audio:** `unverified` *(not analyzed from frames)*
