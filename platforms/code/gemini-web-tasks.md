# Platform Adapter: Gemini Web Tasks (`platforms/gemini-web-tasks.md`)

Load this adapter **alongside** [../../skills/cutframe-code/references/common-execution-rules.md](../../skills/cutframe-code/references/common-execution-rules.md) when executing inside **Gemini Web Tasks** (Linux code-executing sandbox).

## Capabilities & Sandbox Constraints
- **Filesystem:** Ephemeral Linux container — **skip Plane 2** (`~/Downloads/Cutframe User/`) completely. Accept scripts, logos, audio, and reference videos directly from chat attachments and deliver final `.mp4`, contact sheets, or trained style `.md` files as direct downloadable outputs.
- **Toolchain Paths:** Prepend sandbox Node 22 and local binaries before calling HyperFrames:
  ```bash
  export PATH="$HOME/.local/node22/bin:$HOME/.local/bin:$PATH"
  export HYPERFRAMES_BROWSER_PATH=$(find "$HOME/.cache/hf-browser" -type f -name "chrome-headless-shell" | head -n 1)
  ```
- **Bootstrap:** Run `python -B engine/env_doctor.py --ensure --json` once at task start. It automatically handles PEP 668 (`--break-system-packages`) and never reinstalls already-present binaries.

## Gemini-Specific Execution Guardrails
1. **Timeout-Safe Chunked Rendering:** Web task sandboxes enforce per-command execution ceilings. For any video longer than **90–120 seconds**, ALWAYS plan ~90s chunks via `engine/render_stitch.py plan --duration <sec> --chunk 90`, render each chunk independently, and stitch losslessly (`render_stitch.py stitch`) with one continuous voiceover + ducked music track (`-c:v copy`).
2. **Strict Anti-Repetition & Anti-Fatigue Enforcement:** On multi-scene tasks (8–16+ scenes), validate `project_spec.json` before coding HTML to confirm zero consecutive duplicate `layout_archetype` values and confirm final-third scenes contain rich custom SVG/UI metaphors (not stripped-down text boxes).
3. **Zero System-Chrome Fallback:** Never fall back to system `/usr/bin/chromium` or `/usr/bin/google-chrome` (fails on `127.0.0.1` with `ERR_BLOCKED_BY_ADMINISTRATOR`). Always lock `HYPERFRAMES_BROWSER_PATH` to `chrome-headless-shell`.
4. **Style Training Delivery (`MEMORY` Mode):** Because the sandbox resets after the task, always offer any newly trained style `.md` file as a chat download so the user can re-attach it in future tasks.
5. **Visual QA Inspection:** Always open and inspect both `qa_pass1.png` and `qa_pass2.png` directly before attaching the final MP4; if any scene fails Art-Director QA, re-render **only** the affected chunk, re-stitch, and re-verify.
