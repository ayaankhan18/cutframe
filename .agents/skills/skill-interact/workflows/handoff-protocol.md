# Workflow: Engine-Aware Inter-Skill Handoff Protocol (`skill-interact/workflows/handoff-protocol.md`)

| Stage | Skill | Applies To | Handoff Artifact(s) |
|---:|---|---|---|
| 0 | `cutframe-planner` | Both (`code` & `ai`) | `00-video-plan.md`, `video-brief.json`, `project-state.json` |
| 1 | `cutframe-script` | Both (`code` & `ai`) | `01-script.md`, `script.txt` |
| 2 | `cutframe-audio` | `code` + silent `ai` *(skip if `voice_lock: true`)* | `voice_master.wav`, `music_bed.wav`, `audio_master.wav`, `captions.json` |
| 3A | `cutframe-code` | `engine: code` ONLY | `project_spec.json`, `build/`, `draft_video.mp4` |
| 3B | `cutframe-ai` | `engine: ai` ONLY | `02-design.md`, `03-storyboard.md`, `04-<platform>/` |
| 4 | `cutframe-audit` | Both (`--engine code\|ai`) | `audit-report.json`, `qa_pass1.png`, `qa_pass2.png` |
| 5 | `cutframe-polish` | Both (`code` & `ai`) | `final_video.mp4`, `thumbnail.png` |

## Standalone Fallback Rule
When a Tier A skill is invoked without upstream handoffs, gather at most 2–3 missing essentials directly and produce a complete standalone deliverable without blocking.
