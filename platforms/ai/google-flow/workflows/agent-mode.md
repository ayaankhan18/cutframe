# Workflow: Agent Mode (`workflows/agent-mode.md`)

Use when the user will work with Flow's built-in agent. The user receives **four files**.

| # | File | What it is |
|---|---|---|
| 1 | `01-script.md` | the approved script |
| 2 | `02-design.md` | the video style (design brief and AI prompt) |
| 3 | `03-storyboard.md` | the frames, with the exact voiceover for each |
| 4 | `04-google-flow/flow-agent-rules.md` | the rules Flow's agent follows (grid layout, same voice, clip plan) |

## Steps
1. **Check.** Run `python -B .agents/skills/skill-interact/engine/state_manager.py check --dir <project> --stage platform`. If it says blocked, finish the missing stage first.
2. **Check the voiceover.** Every frame in the storyboard must have a Narration line written as the exact words to be spoken. Flow generates the voice, so never say the voice cannot be generated, and never suggest a separate voice tool. If a line is missing, fix it in `cutframe-ai` (`03-storyboard.md`) before delivering.
3. **Ask** (max 3 quick choices, recommended first, skip anything already answered):
   - Narration voice: "You choose (recommended), female, or male?"
   - A reference, only if the storyboard shows a real product, a specific character, a real logo, or a real place. Ask for exactly that item.
   Do not ask about clip length. The agent checks the limit of its own model.
4. **Lock the voice.** Build the lock string (gender, tone, language and accent, pace) and save it with `python -B .agents/skills/skill-interact/engine/state_manager.py voice --dir <project> --set "<voice>"`.
5. **Write the rules file.** Fill [blueprints/flow-agent-rules-template.md](../blueprints/flow-agent-rules-template.md) and save `04-google-flow/flow-agent-rules.md`.
6. **Check it.** No placeholder left, the voice string matches the locked one exactly, and the aspect ratio matches the storyboard.
7. **Deliver the four files**, one line each. If `02-design.md` lists Reference Sheets, also deliver those contact sheet images and say: "Add these as reference images in Flow with the style prompt." Tell the user to give all four files to Flow's agent. Do not run the clip plan yourself: the agent makes it and the user approves it inside Flow.
