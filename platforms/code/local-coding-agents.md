# Platform Adapter: Local Coding Agents (`platforms/local-coding-agents.md`)

Load this adapter **alongside** [../../skills/cutframe-code/references/common-execution-rules.md](../../skills/cutframe-code/references/common-execution-rules.md) when executing in local coding agents (**Antigravity**, **Claude Code**, **Cursor**, **Codex**, **Gemini CLI**, **GitHub Copilot**) on Windows, macOS, or Linux.

## Capabilities & Local Persistence (Plane 2)
- **Plane 2 User Hub:** `~/Downloads/Cutframe User/cutframe/`
  - `reference/` — user briefs, brand logos, voiceovers, music beds, and reference training videos.
  - `outputs/<project>/` — `project_spec.json`, normalized audio, `captions.json`, QA contact sheets (`qa_pass1.png`, `qa_pass2.png`), and final rendered `.mp4`.
  - `memory/styles/` — user-trained personal styles (`MEMORY` mode) + `memory/sheets/` contact sheets.
- **Scan-Then-Confirm Rule (Never Blindly Auto-Bind):** Run `python -B scripts/bridge_user_workspace.py scan` first. If files exist, list them and ask: *"I see these files in your reference folder — should I use them for this run, or would you like to provide different files?"* Save new chat uploads via `save-ref`.

## Local Agent Capabilities & Guardrails
1. **Cross-Platform Browser & UTF-8 Safety:**
   - Run `python -B skills/cutframe-code/engine/env_doctor.py --ensure --json` once per machine.
   - On Windows PowerShell, set `$env:HYPERFRAMES_BROWSER_PATH = (python -B skills/cutframe-code/engine/env_doctor.py --print-browser)` so HyperFrames uses cached `chrome-headless-shell.exe` instead of system Chrome.
   - All engine scripts handle Windows UTF-8 BOM (`utf-8-sig`) and `shell=False` subprocess calls cleanly.
2. **Interactive Preview Advantage:** Unlike web sandboxes, local agents can launch `npx hyperframes preview ./index.html` when the user wants to scrub scenes live in a browser before full MP4 export.
3. **Modular Single-Scene Re-Renders:** Store each project's `project_spec.json` + modular HTML/CSS/JS inside `outputs/<project>/build/` (or `temp/scratch/` during iteration) so editing one scene's copy or palette only re-renders that chunk via `engine/render_stitch.py`, then re-stitches losslessly (`-c:v copy`).
4. **DEV vs MEMORY Style Training:** Keep `.dev/DEV_MODE` OFF during normal production (saves personal styles to `~/Downloads/Cutframe User/cutframe/memory/video-design-styles/`). Only enable `python -B scripts/dev_mode.py on` when explicitly adding/upgrading built-in styles in `library/video-design-styles/`, and turn it OFF + run `dev_mode.py release-check` before pushing.
