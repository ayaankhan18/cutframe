# Blueprint: Platform Facts to Verify (`blueprints/platform-facts-to-verify.md`)

These are not assumed. Ask the user, or check official Flow documentation when browsing is available, and record the answer in `config/google-flow.config.json`.

| Fact | Why it matters | Until verified |
|---|---|---|
| Longest clip Flow allows | decides whether frames can merge | do not merge frames |
| Supported aspect ratios | grid cells and clip prompts must match | use the aspect ratio from the brief and tell the user to check |
| How key-frame grid images are used inside Flow | decides how cards tell the user to run them | describe the grid as a planning and generation image, and let the user say how they use it |
| How well Flow keeps one voice across clips | decides how firmly the voice lock can be promised | Flow generates the narration voice. Repeat the lock string in every prompt, and do not promise it will hold |
| Generation limits or credits | may affect how many clips to plan | mention the clip count and let the user decide |

Never present an unverified item as a fact.
