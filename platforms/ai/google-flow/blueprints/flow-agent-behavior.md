# Blueprint: How Flow Handles Prompts and References (`blueprints/flow-agent-behavior.md`)

## 1. The prompt is used as written
- Flow does not shorten, reword, or restructure a prompt it is given.
- So the text we write is the text Flow runs.
- Every clip prompt must be complete and paste-ready: restate the subject, style, colours, aspect ratio, and voice line each time. Never write "same as clip 1" or "as before", and never leave a placeholder.

## 2. Saved characters and references
- Flow lets the user save a character and reuse it, and attach reference images or earlier results to a new generation.
- If the project has a recurring character or a real product, ask the user to save it as a character or attach the reference inside Flow, and say so in the clip card.
- Never invent character names or IDs. The user picks them inside Flow.

## 3. Style reference sheets
- The design stage can list contact sheets for the chosen style (`library/video-design-sheets/<style-name>/`). Ask the user to attach them as reference images in Flow along with the style prompt. Do not state how many images Flow accepts unless it is verified (see platform-facts-to-verify.md).
- The sheets show the look. They are not characters: a recurring character is still saved as a character in Flow.
