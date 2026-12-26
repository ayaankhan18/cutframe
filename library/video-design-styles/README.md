# cutframe — Unified Video Design Styles Library (`library/video-design-styles/README.md`)

**Write once, train once — inherited by BOTH `cutframe-code` and `cutframe-ai`.** Every style declares **`Supports: code | ai | both`**, **`Recommended: code | ai`**, and **`Last Updated`**. Dual reference sheets live under `library/video-design-sheets/<slug>/`.

> **Live Training Tracker & Scores:** Open **[TRAINING-DASHBOARD.md](TRAINING-DASHBOARD.md)** (or run `python -B .agents/skills/style-trainer/engine/style_store.py dashboard`) to see which styles are **Trained & Safe to Use (`95–100/100`)**, which are **Untrained (`Needs Training`)**, their **Last Updated** dates, and what is missing for each style.

## Built-In Video Design Styles (`19` Distinct Styles)

| Style Slug | Supports | Recommended | Status | Score | Aliases | Best For | Reference Sheets |
|---|---|---|---|---|---|---|---|
| [clay-3d-reel.md](clay-3d-reel.md) | `code` | `code` | **Trained (Safe)** | `100/100` | `clay-3d`, `3d-clay`, `mint-clay-reel` | Tactile 3D claymorphic 9:16 Reels/Shorts/TikToks, SaaS & tool launches | 2 real + 1 blueprint |
| [editorial-data-explainer.md](editorial-data-explainer.md) | `both` | `code` | **Trained (Safe)** | `100/100` | `editorial-explainer`, `data-journalism`, `chart-explainer` | Dark-grid progressive SVG data charts, inline series badges, newsprint highlighter clips | 1 real + 1 blueprint |
| [notebook-doodle-sketch.md](notebook-doodle-sketch.md) | `both` | `code` | **Trained (Safe)** | `100/100` | `notebook-doodle`, `dot-grid-sketch`, `whiteboard-sketch`, `sketch-diagram` | High-whitespace ivory dot-grid timelines, curved Bezier arcs, 1-accent SVG sketch diagrams | 1 real + 1 blueprint |
| [vox-editorial.md](vox-editorial.md) | `ai` | `ai` | **Trained (Safe)** | `95/100` | `vox style`, `fox style`, `paper collage animation`, `cutout animation` | Handmade paper-collage editorial animations & archival cutouts in AI video platforms | 2 real |
| [saas-product-ui-motion.md](saas-product-ui-motion.md) | `both` | `code` | **Trained (Safe)** | `100/100` | `dev style`, `saas animation`, `product motion`, `product-launch-ui` | Dual dark/light SaaS UI launches, 1px specular popovers, cursor click ripples, frosted glass flows | 1 real + 1 blueprint |
| [dark-mode-dev-motion.md](dark-mode-dev-motion.md) | `both` | `code` | **Trained (Safe)** | `100/100` | `dark saas`, `dev motion graphics`, `kinetic dev explainer`, `cli-motion` | Obsidian kinetic dev typography, split-pane CLI terminals, emerald code diffs, semantic node graphs | 1 real + 1 blueprint |
| [clean-light-explainer.md](clean-light-explainer.md) | `both` | `code` | Untrained | `20/100` | `light flat explainer`, `friendly flat` | Education, finance, health, and general explainers | 0 *(needs training)* |
| [swiss-brutalist.md](swiss-brutalist.md) | `both` | `code` | Untrained | `20/100` | `brutalist`, `swiss style`, `neo-brutalism` | Bold manifestos, design statements, typography promos | 0 *(needs training)* |
| [hud-sci-fi-ui.md](hud-sci-fi-ui.md) | `both` | `code` | Untrained | `20/100` | `hud`, `futuristic ui`, `tech hud` | Tech, AI, security, and data-heavy interfaces | 0 *(needs training)* |
| [flat-vector-explainer.md](flat-vector-explainer.md) | `both` | `ai` | Untrained | `20/100` | `kurzgesagt style`, `flat vector`, `science explainer` | Science, philosophy, and big-idea explainers | 0 *(needs training)* |
| [productivity-doodle.md](productivity-doodle.md) | `ai` | `ai` | Untrained | `20/100` | `productivity style`, `abdaal style`, `talking-head doodle` | Talking-head education & productivity explainers with doodle overlays | 0 *(needs training)* |
| [cinematic-live-action.md](cinematic-live-action.md) | `ai` | `ai` | Untrained | `20/100` | `cinematic`, `filmic` | Brand films, lifestyle, and physical product spots | 0 *(needs training)* |
| [ugc-handheld-social.md](ugc-handheld-social.md) | `ai` | `ai` | Untrained | `20/100` | `ugc`, `creator style`, `handheld` | Social shorts, testimonials, creator-style promos | 0 *(needs training)* |
| [documentary-parallax.md](documentary-parallax.md) | `ai` | `ai` | Untrained | `20/100` | `documentary style`, `magnates style` | Business & history rise-and-fall storytelling | 0 *(needs training)* |
| [parallax-2-5d.md](parallax-2-5d.md) | `ai` | `ai` | Untrained | `12/100` | `photo parallax`, `depth parallax`, `2.5d` | Bringing archival photos and still visuals to life | 0 *(needs training)* |
| [mixed-media-collage.md](mixed-media-collage.md) | `ai` | `ai` | Untrained | `20/100` | `collage`, `paper collage`, `stop-motion collage` | Art, culture, music, and youth-oriented edits | 0 *(needs training)* |
| [agency-neon-edit.md](agency-neon-edit.md) | `ai` | `ai` | Untrained | `20/100` | `agency style`, `hustle edit`, `gadzhi style` | High-energy business and promo edits | 0 *(needs training)* |
| [isometric-animation.md](isometric-animation.md) | `ai` | `ai` | Untrained | `20/100` | `isometric`, `iso vector` | Systems, logistics, cities, and architecture | 0 *(needs training)* |
| [rubber-hose.md](rubber-hose.md) | `ai` | `ai` | Untrained | `20/100` | `1930s cartoon`, `rubber hose` | Retro humor and nostalgic brand stories | 0 *(needs training)* |

## Training or Upgrading Any Style
Follow [train-style.md](../../.agents/skills/style-trainer/workflows/train-style.md) (or copy [_new-style-template.md](_new-style-template.md)), then run `python -B .agents/skills/style-trainer/engine/style_store.py sync-dashboard` to recalculate scores and refresh [TRAINING-DASHBOARD.md](TRAINING-DASHBOARD.md).
