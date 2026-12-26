# Workflow: AI-Video Design, Storyboard & Platform Pack (`cutframe-ai/workflows/build-ai-pack.md`)

Enforce [../references/design-and-storyboard-rules.md](../references/design-and-storyboard-rules.md) and keep approval gates strict between every stage.

## Stage A — Visual Design Brief (`02-design.md`)
1. Confirm `01-script.md` is approved (or confirm user-supplied script in standalone mode).
2. Select a `supports: ai` or `supports: both` style from [../../../library/video-design-styles/README.md](../../../library/video-design-styles/README.md) (brand colors override defaults).
3. Draft `02-design.md` with semantic hex color roles, typography, component list, reference sheet paths from `library/video-design-sheets/<slug>/`, and a complete **Copy-Paste AI Style Prompt** with the approved script embedded verbatim.
4. **STOP for User Approval** before starting Stage B.

## Stage B — Frame-by-Frame Storyboard (`03-storyboard.md`)
1. List **Visual Elements to Establish First** (every recurring subject, palette hex, lighting, and prop).
2. Break the approved script into numbered **3–4 second frames** (1 visual idea + 1 narration chunk at ~2.5 words/sec).
3. Every frame MUST declare: `Context`, `Action`, `Camera Angle`, `Lighting`, `Narration`, `Duration`, and `Complexity` (`simple` or `complex` — complex frames never share a clip).
4. **STOP for User Approval** before starting Stage C.

## Stage C — AI Platform Pack (`04-<platform>/`)
1. Load the active AI platform adapter from [../../../platforms/ai/README.md](../../../platforms/ai/README.md) (default: [../../../platforms/ai/google-flow/PLATFORM.md](../../../platforms/ai/google-flow/PLATFORM.md)).
2. For Google Flow:
   - Check `platform_mode` (`agent` recommended vs `manual`) in `video-brief.json` / `project-state.json`.
   - **Agent Mode:** deliver 4 files (`01-script.md`, `02-design.md`, `03-storyboard.md`, `04-google-flow/flow-agent-rules.md`) + reference contact sheets.
   - **Manual Mode:** deliver the 3 core files + `04-google-flow/clip-plan.md`, paste-ready `clip-01.md..clip-NN.md` cards, and 3/6/9/12/15 keyframe grid prompts enforcing strict `voice-lock`.
3. Report post-generation handoff options: once AI MP4 clips are downloaded, run `cutframe-audit --engine ai` and `cutframe-polish stitch-clips / attach-outro / render-thumbnail`.
