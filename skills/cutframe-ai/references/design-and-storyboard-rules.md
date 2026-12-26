# Reference: AI-Video Design & Storyboard Craft Rules (`cutframe-ai`)

## Design Brief Rules (`02-design.md`)
- Every color has an explicit **semantic role** (canvas, subject, action, emphasis, warning) with exact hex code.
- Never copy a real third-party brand logo, creator handle, character portrait, or copyrighted music into the prompt.
- Attach or list all available contact sheets from `library/video-design-sheets/<style>/` so the AI video generator matches the exact look visually rather than relying on text alone.
- Never leave placeholder tokens like `[PASTE YOUR SCRIPT HERE]` inside the paste-ready prompt.

## Storyboard Rules (`03-storyboard.md`)
- Target **3–4 seconds per frame** (`~2.5` spoken words/sec); never cram multiple actions into one frame. When `beats.json` is supplied from voice-first extraction, anchor each frame directly to the spoken beat timestamps and energy shifts.
- Always label `Complexity: simple` or `Complexity: complex` so downstream clip planners know which adjacent frames can safely share a single clip and which must stay isolated.
- Keep zero consecutive duplicate compositions, translate *"rich, non-generic, no unused space"* into **style-authentic** visual richness (learned from the style's `.md` + dual contact sheets — never rigid templates), and maintain visual energy all the way through the final third.
- Respect `voice_lock`: when the AI platform generates speech natively (Google Flow Agent Mode), lock one voice descriptor across every single clip prompt and never switch voices mid-video.
