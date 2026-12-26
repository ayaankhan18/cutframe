# Cutframe — AI-Video Platform Adapters (`platforms/ai/README.md`)

Used exclusively by [cutframe-ai](../../skills/cutframe-ai/SKILL.md) when `engine: "ai"` is selected in `video-brief.json`.

| Platform | Status | Modes & Key Rules | Guide |
|---|---|---|---|
| **Google Flow** *(Default AI Platform)* | Battle-Tested (`v1.0.0`) | Agent Mode (4-file pack) & Manual Mode (3-file + clip cards + 3/6/9/12/15 keyframe grids + `voice-lock`) | [google-flow/PLATFORM.md](google-flow/PLATFORM.md) |
| **Add New AI Platform** *(Kling, Veo, Sora, Runway, etc.)* | Extensible Template | Verify real clip duration, reference-image, and native-audio limits before adding | [_new-ai-platform-template.md](_new-ai-platform-template.md) |
