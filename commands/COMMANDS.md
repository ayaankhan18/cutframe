# 🎛️ cutframe — Master Command Catalog (`commands/COMMANDS.md`)

| Command | Target Skill / Script | Action |
|---|---|---|
| `/plan-video` | [skills/cutframe-planner/SKILL.md](../skills/cutframe-planner/SKILL.md) | Align goals, check style readiness (`TRAINING-DASHBOARD.md`), pick `engine: code \| ai` & output `00-video-plan.md` + `video-brief.json` |
| `/script-video` | [skills/cutframe-script/SKILL.md](../skills/cutframe-script/SKILL.md) | Draft human emotion-rich script from `library/script-frameworks/` (`bitep` + 6 formats) |
| `/audio-video` | [skills/cutframe-audio/SKILL.md](../skills/cutframe-audio/SKILL.md) | Generate `1.0x` voiceover (`-14 LUFS`), limited BGM, micro-SFX & Whisper captions |
| `/code-video` | [skills/cutframe-code/SKILL.md](../skills/cutframe-code/SKILL.md) | Render deterministic HTML/CSS/SVG/GSAP videos via HyperFrames + `platforms/code/` |
| `/ai-video` | [skills/cutframe-ai/SKILL.md](../skills/cutframe-ai/SKILL.md) | Build AI design brief, storyboard & `platforms/ai/` packs (`google-flow` clip/grid cards) |
| `/audit-video` | [skills/cutframe-audit/SKILL.md](../skills/cutframe-audit/SKILL.md) | Run engine-aware 4-layer forensic lag/flash/audio scan + Pass 1 & Pass 2 visual QA |
| `/polish-video` | [skills/cutframe-polish/SKILL.md](../skills/cutframe-polish/SKILL.md) | Repair code chunks, stitch AI clips, attach brand outro, reframe `16:9->9:16` & render covers |
| `/train-style` | [.agents/skills/style-trainer/SKILL.md](../.agents/skills/style-trainer/SKILL.md) | Train video design styles, dual sheets & script frameworks into `library/` (`DEV` or `MEMORY`) |
| `/style-dashboard` | `.agents/skills/style-trainer/engine/style_store.py dashboard` | View live `0–100` style training scores, `Safe to Use?` flags, sheet counts & `Last Updated` dates |
| `/sync-dashboard` | `.agents/skills/style-trainer/engine/style_store.py sync-dashboard` | Recompute all style scores and regenerate `library/video-design-styles/TRAINING-DASHBOARD.md` |
| `/project-state` | `.agents/skills/skill-interact/engine/state_manager.py status` | Inspect or advance stage completion in `project-state.json` |
| `/doctor` | `skills/cutframe-code/engine/env_doctor.py --ensure` | Verify/bootstrap Node 22, HyperFrames, `chrome-headless-shell`, FFmpeg, Whisper & `edge-tts` |
| `/scan-refs` | `scripts/bridge_user_workspace.py scan` | *(Local Agents)* Scan `~/Downloads/Cutframe User/cutframe/reference/` and confirm before binding |
| `/release-check` | `scripts/dev_mode.py release-check` | Verify Two-Tier boundaries, `library/` + dashboard, DEV OFF, 10-skill `VERSION`, 11-way `LICENSE.md`, and AST |
