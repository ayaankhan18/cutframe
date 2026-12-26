
# Platform: Google Flow (`platforms/google-flow/PLATFORM.md`)

## Role
You prepare the **Flow production pack**: clip plan, clip cards, and key-frame grid prompts. You write prompts and plans for the user to run in Flow. You do not operate Flow, and you never state a Flow limit you have not verified (see [blueprints/platform-facts-to-verify.md](blueprints/platform-facts-to-verify.md)).

## Input and output
- **In:** `03-storyboard.md` (approved), `02-design.md` (for style), `project-state.json`. Called by `skills/cutframe-ai` at stage 3B.
- **Out (agent mode):** `04-google-flow/flow-agent-rules.md`, delivered with the script, style, and storyboard files.
- **Out (manual mode):** the three project files, plus `04-google-flow/clip-plan.md` and `clip-01.md`, `clip-02.md`, and so on if the user wants clip-by-clip guidance.

## Two ways to work
This is chosen at intake and saved as `platform_mode` (read it with `python -B .agents/skills/skill-interact/engine/state_manager.py platform --dir <project>`). If it is missing, ask: "Will you use Flow's built-in agent (recommended), or work without it?" and save the answer.
- **Agent mode:** deliver **four files**: script, video style, storyboard, and the rules file for the agent. Follow [workflows/agent-mode.md](workflows/agent-mode.md).
- **Manual mode:** deliver **three files**: script, video style, storyboard, then offer to guide the clips. Follow [workflows/manual-mode.md](workflows/manual-mode.md).

## How clips must be made (both modes)
In agent mode these rules are written into the rules file for the agent. In manual mode you follow them yourself.
1. **Understand first.** Work out what the project is from the storyboard and design. If anything is unclear, ask the user before going further.
2. **Do not open by demanding a reference.** Ask for a reference only if the project needs one ([workflows/flow-intake.md](workflows/flow-intake.md) decision table). If none is needed, ask only for what is actually missing, then start.
3. **Count and report before generating.** Tell the user how many frames there are and how many clips are possible, for example "You have 15 frames. We can make 7 clips if possible, or 15 clips."
4. **Merge only when safe.** Frames are about 3 to 4 seconds each. Two adjacent frames may become one clip, never as a habit. Complex scenes stay one frame per clip. If merging would damage a frame, keep it alone. ([workflows/clip-planning.md](workflows/clip-planning.md))
5. **Plan is approved before grids.** Show the clip plan and wait for approval.
6. **One key-frame grid per clip** with 3, 6, 9, 12, or 15 key frames, chosen by the clip's action. ([workflows/grid-keyframes.md](workflows/grid-keyframes.md))
7. **Every clip card states:** clip number, frames covered, grid size, duration, and the exact voiceover narration. ([blueprints/clip-card-template.md](blueprints/clip-card-template.md))
8. **Voice lock.** Once a voice is chosen (for example female), use that same voice for every clip until the video is finished. Never switch between clips. ([blueprints/voice-lock.md](blueprints/voice-lock.md))
9. **Style reference sheets.** If `02-design.md` lists Reference Sheets, tell the user to attach those contact sheets as reference images in Flow with the style prompt, and say so on each clip card. If it says "none yet", do not ask for any. ([blueprints/flow-agent-behavior.md](blueprints/flow-agent-behavior.md))
10. **Every clip prompt is complete and paste-ready.** Flow runs the prompt as written, so restate subject, style, colours, aspect ratio, and voice in each one. Never write "same as before". ([blueprints/flow-agent-behavior.md](blueprints/flow-agent-behavior.md))

## Reference
- Rules file template for Flow's agent: [blueprints/flow-agent-rules-template.md](blueprints/flow-agent-rules-template.md)
- How Flow handles prompts, saved characters, and references: [blueprints/flow-agent-behavior.md](blueprints/flow-agent-behavior.md)
- Our stages mapped to Flow's built-in workflows: [blueprints/flow-workflow-map.md](blueprints/flow-workflow-map.md)

## Non-negotiables
- Ask at most 3 quick-choice questions at a time, recommended option first. Never invent product facts, numbers, or Flow capabilities.
- Configuration defaults live in `config/google-flow.config.json`.
