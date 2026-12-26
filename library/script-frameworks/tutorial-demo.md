---
name: tutorial-demo
label: Tutorial / demo
aliases: [how-to-script]
use_when: showing steps to reach a result
beats: HOOK, REQUIREMENTS, STEPS, RESULT, NEXT STEP
typical_length: 45 to 120s
signals: tutorial, how to, steps, walkthrough
source: built-in
confidence: starting-point
---
# Format: Tutorial / Demo (`formats/tutorial-demo.md`)

## Use when
Showing the viewer exactly how to reach a result, step by step.

## Beats and time share
| Beat | Share | Job |
|---|---|---|
| HOOK | 8% | Show the finished result first. |
| REQUIREMENTS | 10% | What the viewer needs (one line). |
| STEPS | 60% | Numbered steps, one action each. |
| RESULT | 12% | Repeat the finished result. |
| NEXT STEP | 10% | Where to learn more or what to try next. |

## Beat rules
- Number every step on screen and in CAPTION.
- Use exact names for buttons, files, and commands (monospace in design).
- Every step is a single action the viewer can repeat.

## Watch-outs
Skipped steps. Vague verbs. Steps that cannot be shown on screen.

## Ask first
Ask only what the brief does not already answer (max 3 at a time, choices first with the recommended one listed first, open questions one at a time). If the user says "default" or "you decide", take the recommended option or mark the gap `[NEEDED: ...]`.
1. [open] What result will the viewer have at the end?
2. [choice] Viewer level? Beginner | Some experience
3. [open] Roughly how many steps, and which tool or screen is shown?
