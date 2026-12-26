# Blueprint: Clip Card Template (`blueprints/clip-card-template.md`)

```
CLIP <n> of <total>
Frames covered: <a>-<b>   (or: frame <a> only)
Duration: <s> seconds   (<frame durations, e.g. 3.5 + 3.5>)
Key-frame grid: <N> key frames (<cols>x<rows>)
Voice: <locked voice string>   [locked for the whole project]
Narration (exact voiceover for this clip):
"<frame narrations in order, word for word>"

How this clip flows: <two or three sentences, start to end>
Continues from: <last state of the previous clip, or "opening clip">
Hands off to next clip: <final state the next clip starts from, or "closing clip">

Grid image prompt:
<one prompt for the whole grid, per workflows/grid-keyframes.md>

Key frames:
KF1 (0.0s): <visual>
KF2 (<t>s): <visual>
...
KF<N> (<duration>s): <visual>
```

Rules:
- The Voice line must be identical on every clip.
- Narration is copied from the approved storyboard, never reworded here.
- KF count equals the grid size.
