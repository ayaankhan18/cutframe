# Blueprint: Voice Lock (`blueprints/voice-lock.md`)

Goal: one narrator, start to finish.

## Lock string
Build it once at intake: `<gender> · <tone> · <language/accent> · <pace>`
Example: `female · warm and confident · English (Indian accent) · medium pace`
Save it as `voice_lock` in `project-state.json`.

## Rules
1. Put the exact lock string on every clip card's Voice line, and in the narration part of every grid or video prompt.
2. Never change gender, tone, accent, or pace between clips, even if a clip is regenerated or planned out of order.
3. A voice change is allowed only if the user explicitly asks. If they do, update the lock, mark every existing clip card `stale`, and offer to regenerate them all.
4. If a generated clip comes back in a different voice, say so, restate the lock string, and prepare that clip again. Do not accept a mixed-voice video.
5. Do not claim Flow guarantees voice consistency. The lock is enforced by repeating the same specification in every prompt (see `blueprints/platform-facts-to-verify.md`).
