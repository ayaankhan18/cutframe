---
name: vox-editorial
label: Vox-style paper-collage editorial motion graphics
aliases: [fox style, vox style, paper collage animation, cutout animation, mixed-media motion graphics, editorial collage]
best_for: news and data explainers, history and place stories, short ads that need a handmade editorial feel
source: trained-from-video
confidence: medium
---
# Style: Vox-style paper-collage editorial motion graphics (`video-design-styles/vox-editorial.md`)

- **Supports:** `ai`
- **Recommended:** `ai` *(Handmade paper-collage photo cutouts and torn archival textures (separate from editorial-data-explainer))*
- **Last Updated:** `2026-12-26`

Design Type: Photographs and illustrations cut out, layered on textured paper, and moved with simple, deliberate motion; short highlighted labels carry the story. "Vox style" is a reference, not a technique: in prompts, say "paper collage" or "mixed-media motion graphics".

* Canvas: cream, card or newsprint paper with visible grain; an aged-paper variant for history and map stories. 16:9 for explainers; vertical or square works for ads. (observed)
* Color Coding: a direction, NOT a fixed palette. Hex values are approximate, by eye. (observed in the guide's example frames and in the paper-collage and newsprint parts of the reel)
  * paper: warm cream or off-white, about `#FCF9EF`, or aged beige and sepia for archival scenes
  * ink: near-black for type, line art and engravings; greys for newsprint halftones
  * accents, used sparingly and usually as torn paper shapes: signal red, mustard yellow, occasional cobalt blue
  * highlight: solid yellow behind label text
  * Not part of the base look: neon glow, saturated tech colours, glossy gradients. Navy and red appear only in the optional Map mode below.
* Typography: (observed)
  * labels: short bold sans-serif, ALL CAPS, black on a solid yellow highlight box like a marker on a printed page; 2 to 6 words ("LOOK CLOSER." style); an optional second line in italic serif
  * titles on newsprint: serif with a dark label bar and a dotted rule
  * thin yellow marker underline on key words in kinetic text on cream paper (seen in the reel)
  * type is added as a separate layer, never generated inside images
* Visuals: (observed)
  * real-looking photo cutouts on paper, correct perspective and light, even if the arrangement is surreal
  * torn or cut edges, never clean vector shapes; a white scissor-style border on some cutouts
  * visible layers with soft shadows between them, for depth without 3D
  * archival texture: engravings, halftone dots, contact prints, old cracked maps, diagrams, handwriting, newspaper text
  * annotation: hand-drawn red circle, arrows, marker strokes, route dashes, simple charts over images
  * reveals: a sheet peels back, a map unfolds, a pencil sketch becomes the photograph. The new image must differ from the one already showing
  * extras seen in the reel: smoke and ink-splatter overlays, pinned photos at angles; tape and red string are typical of the style (inferred from the guide)
* Pacing & Motion: (from the guide and the reel; stills cannot show motion)
  * restrained: slow push-ins, gentle parallax between layers, pieces sliding or snapping into place, light camera drift
  * stepped, slightly stuttered handmade feel: some elements animated at about 12 fps inside a 24 fps edit (stated in the guide; not observed in the reel)
  * one idea per scene; about 2 to 3 seconds per beat (estimated from frame times in the reel, about 14 cuts in 42 s)
* Camera & Transitions: simple cuts; a torn strip of paper ripped away to show the next scene; peel or unfold reveals. No fancy digital transitions.
* Sound: unverified, supplied by user. The reel has no audio track. The guide mentions narration plus music only, not their character.
* Avoid: glossy 3D, neon glow, smooth gradients, clean vector shapes and flat solid-colour graphics (that is flat motion graphics, a different style), too much polish (it starts to look like an ad), text generated inside images (misspelled or blurred), fabric that floats or moves wrongly, extra detail on machines and hands, characters or products that change between scenes.

## Optional: Map mode
Use only when the video is about a place, a country comparison or a data-by-region story, and say so in the design brief. Everything else (labels, restrained motion, simple cuts, no neon) still applies.
* Observed in the reel at 35.5 s and 40.7 s: flat world or regional map in deep navy with light land shapes, one country filled solid signal red with a thin white outline, small round icon badges with white caps labels, bold white grotesque numbers, and an L-shaped chart axis. (observed)
* Prefer the paper version when the story is historical: an aged cream map with sepia line work, a red circle or route dash, and a small ship or marker (reel, 11.8 s). The navy version is the modern, data-led variant.
* Keep the red as the one highlighted element per map. Spell out all map labels and numbers exactly, since the reel shows garbled text.
* The glow around the red country and the navy gradient in the reel lean towards a broadcast look; for a closer Vox feel keep the outline thin and the gradient off.
* Mark this mode as `inferred` from one reel; it is not confirmed by the guide, which only says maps and annotation matter, and traces old cartography.

Production notes for AI tools (from the guide; not tested here):
* Prompt for images with no text, then typeset every label separately with exact spelling.
* Approve still images before animating; reuse the first approved image as the reference for later scenes.
* Remove audio from any animation model and use only approved narration and music.
* Script rule: each scene has one idea, one spoken line and one short label.

Evidence:
* Reel `3ed1fe18-Untitled_design.mp4`, 42 s, 1920x1080, no audio. Observed as Vox: 1.3 to 11.8 s (aged-paper collage, cracked maps, pinned photos, red circle), 14.5 to 19.7 s (newsprint halftone cutouts, brush-edge masks, serif titles), 38.1 s (cream paper, yellow marker underline). Kept as optional Map mode: 35.5 s and 40.7 s. Different styles, left out of the style: 22.3 to 32.8 s (neon counters, tile grid, 3D arcade, app dashboards, person at laptop). Contact sheets: sheet 1 is the reel with the arcade, dashboard and laptop frames (27.6 to 32.8 s) replaced by three guide panels (slots 11 to 13); slots 9 and 10 are the neon frames, kept as a record only. Sheet 2 is 15 example panels from the guide (torn edges, highlighted labels, sketch-to-photo reveal, red, mustard and blue paper shapes). Garbled on-screen text in several frames suggests an AI template reel.
* Guide: vox.style blog article "What is Vox-style animation called?" (6 Nov 2026): seven techniques and nine example ad frames. It is an independent site, not affiliated with Vox, and says it was drafted with AI assistance and then edited, so it is a reference, not an official definition.
* Not copied: any creator's artwork, logos, characters, music or on-screen text. The corner watermark in the reel was ignored.
