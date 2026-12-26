# Cutframe — Production Engine & Platform Adapters (`platforms/README.md`)

`cutframe` cleanly separates **deterministic code-rendered video platforms** (`platforms/code/`) from **generative AI video platforms** (`platforms/ai/`) so neither engine leaks rules or tokens into the other.

| Engine (`video-brief.json`) | Owning Tier A Skill | Platform Directory | Available Platforms |
|---|---|---|---|
| **`code`** *(HTML/CSS/SVG/GSAP + HyperFrames + FFmpeg + Whisper)* | [cutframe-code](../skills/cutframe-code/SKILL.md) | [platforms/code/README.md](code/README.md) | `gemini-web-tasks`, `claude-web`, `local-coding-agents` |
| **`ai`** *(AI Video Clip Cards, Keyframe Grids & Prompt Packs)* | [cutframe-ai](../skills/cutframe-ai/SKILL.md) | [platforms/ai/README.md](ai/README.md) | `google-flow` (Agent Mode & Manual Mode) + `_new-ai-platform-template.md` |
