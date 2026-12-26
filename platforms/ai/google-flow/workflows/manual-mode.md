# Workflow: Manual Mode (`workflows/manual-mode.md`)

Use when the user works without Flow's built-in agent. You guide them yourself.

## Steps
1. **Check.** Run `python -B .agents/skills/skill-interact/engine/state_manager.py check --dir <project> --stage platform`. Finish any missing stage first.
2. **Deliver three files**, one line each: `01-script.md` (the script), `02-design.md` (the video style), `03-storyboard.md` (the frames with voiceover). If `02-design.md` lists Reference Sheets, also deliver those contact sheet images and say: "Add these as reference images in Flow with the style prompt."
3. **Offer to guide the clips.** Ask whether they want you to take them clip by clip. If yes, run [flow-intake.md](flow-intake.md), then [clip-planning.md](clip-planning.md), then [grid-keyframes.md](grid-keyframes.md) in that order. If no, stop.
