# Workflow: Grid Key Frames per Clip (`workflows/grid-keyframes.md`)

Each clip gets ONE key-frame grid image that shows how the clip flows from first to last moment.

## 1. Choose the grid size
| Grid | Layout (cols x rows) | Use when |
|---|---|---|
| 3 | 3x1 | one simple static beat, one subject, little movement |
| 6 | 3x2 | one action with a clear start, middle, and end |
| 9 | 3x3 | two merged simple frames, or one frame with two distinct actions |
| 12 | 4x3 | complex action, several elements, or a transition inside the clip |
| 15 | 5x3 | the most complex clips only: transformations, multi-step UI flows |
State the choice and the reason in the clip plan. The user may override.

## 2. Key frame timing
Spread key frames evenly from 0 seconds to the clip's duration, unless the action needs a key frame at a specific moment. Number them KF1 to KFn, reading left to right, then top to bottom.

## 3. Write each clip card (in order)
Use `blueprints/clip-card-template.md`. Every card must show:
- Clip number out of total
- Frames covered
- Grid size
- Duration
- Locked voice
- Exact narration for that clip
- How the clip flows (start to end), what it continues from, what it hands to the next clip

## 4. Grid prompt rules
- One image prompt per clip describing the whole grid: "<cols>x<rows> grid of <N> numbered key frames, each cell <aspect ratio>, <style from the design>, same subject, colors, and typography in every cell, reading order left to right then top to bottom".
- Describe every cell (KF1..KFn) with concrete visuals using the design's exact hex values and component names.
- Repeat the same wording for any recurring object or character so it looks identical across cells and across clips.

## 5. Delivery
Deliver clip cards in order. Default: all cards in one pass. If the user prefers, deliver one at a time and wait. Save `clip-01.md`, `clip-02.md`, and so on. Finish with a short checklist: clip count, total duration, locked voice, and what to run first in Flow.
