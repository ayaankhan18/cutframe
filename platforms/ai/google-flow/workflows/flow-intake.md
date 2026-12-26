# Workflow: Flow Intake (`workflows/flow-intake.md`)

## 1. Understand the project (silent, then one line)
Read the approved storyboard, design, and `project-state.json`. Then say in ONE line what you understood, for example:
"A 30s 9:16 dark-mode motion-graphics ad, 15 frames, no real-world footage."
If anything is unclear (missing aspect ratio, conflicting styles, frames without durations), ask about that first. Do not move on while confused.

## 2. Decide whether a reference is needed
| Needs a reference | Does not need a reference |
|---|---|
| A real product or physical object that must look accurate | Abstract motion graphics, text animation |
| A specific person or character who must look the same in every clip | UI cards, diagrams, icons built from the design system |
| A real logo, mascot, or packaging | Generic stylized scenes described fully by the design |
| A real location or interior | |
| Footage or art whose look must be matched | |

- **Needed:** ask for exactly the missing item ("a clear photo of the product from the front and side"). Check the reference folder first (local agents) and confirm before using found files.
- **Not needed:** do NOT ask for one. Ask only about what is genuinely missing, or start.

## 3. Voice
Ask once, recommended option first: "Narration voice: You choose (recommended), female, or male?" If "you choose", pick one that suits the script and tone and tell the user. Then lock it using `blueprints/voice-lock.md`.

## 4. Clip length limit
If `max_clip_seconds` is unknown in `config/google-flow.config.json`, ask: "What is the longest clip your Flow setup allows? 8 seconds / 5 seconds / not sure (recommended: I keep one clip per frame)". If "not sure", do not merge frames.

## 5. Ready to start
Max 3 questions in one message. As soon as the answers are in, move to `workflows/clip-planning.md`. Do not ask anything that the storyboard or design already answers.
