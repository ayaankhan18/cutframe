# Workflow: Clip Planning (`workflows/clip-planning.md`)

## 1. Read the frames
List each frame with its Duration and Complexity from the storyboard. Compute the total seconds.

## 2. Decide merges (walk the frames in order)
Frame N may share a clip with frame N+1 ONLY if ALL are true:
1. Both frames are `simple`.
2. Frames in the clip do not exceed `max_frames_per_clip` (default 2).
3. Combined duration does not exceed the user's verified `max_clip_seconds`. Unknown limit means no merging.
4. The two frames are one continuous scene (same setting and subject, or one continuous motion), so the clip can play through without a hard cut.
5. Merging would not squeeze or lose any action, text, or narration from either frame.
Otherwise the frame stays alone. A `complex` frame is always alone. If merging two frames would hurt the video, keep the first as its own clip and continue.

## 3. Report to the user BEFORE generating
Use this shape:
```
You have <N> frames (about <T> seconds).
Option A (recommended): <M> clips
  Clip 1: frames 1-2 (7s) · grid 6
  Clip 2: frame 3 (4s, complex) · grid 12
  ...
Option B: <N> clips, one per frame.
Why these merges: <one line>. Frames kept alone: <list and reason>.
```
If no merges are possible, say so plainly and offer only the one-per-frame plan.

## 4. Approve
Wait for the user to approve, edit, or choose Option B. The user can force any merge or split. Save `04-google-flow/clip-plan.md` and set `approvals.clip_plan = true`.

## 5. Per-clip numbers
- Clip duration = sum of its frames' durations.
- Clip narration = the frames' Narration lines in order, word for word (no rewriting).
- Check narration fits: words at or under duration times `narration_words_per_second`. If not, flag the clip and ask before changing any words.
