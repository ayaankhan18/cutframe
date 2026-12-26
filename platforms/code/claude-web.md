# Platform Adapter: Claude.ai Code Execution (`platforms/claude-web.md`)

Load this adapter **alongside** [../../skills/cutframe-code/references/common-execution-rules.md](../../skills/cutframe-code/references/common-execution-rules.md) when executing from a portable `cutframe` upload inside **Claude.ai** (or other Linux code-executing web chatbots).

## Capabilities & Sandbox Constraints
- **Filesystem:** Read-only skill mount + ephemeral scratch directory (e.g., `/home/claude/work/`). **Skip Plane 2** (`~/Downloads/Cutframe User/`) completely — never reference or ask the user to edit local Windows/macOS paths.
- **Portable Self-Containment:** Resolve all scripts, styles, schemas, and reference sheets relative to the `cutframe` skill directory (`engine/`, `styles/`, `references/`, `schemas/`).
- **Bootstrap:** Run `python -B engine/env_doctor.py --ensure --json` once at session start. If outbound network access is restricted inside the sandbox (preventing `edge-tts` or package downloads), report honestly which binary/package is blocked and switch cleanly to user-attached audio or deliver the validated `project_spec.json` + HyperFrames HTML/CSS/JS bundle + exact local render commands.

## Claude.ai-Specific Execution Guardrails
1. **Timeout-Safe Chunking:** For videos over 2 minutes, use `engine/render_stitch.py plan` (~90s chunks) and lossless `render_stitch.py stitch` with one continuous audio track so long renders never hit container execution timeouts.
2. **Inline Artifact & Download Delivery:** Write final MP4s, QA sheets, and trained style `.md` files into the sandbox output folder and surface them directly as downloadable chat files.
3. **Style Training (`MEMORY` Mode Only):** `style_store.py mode` returns `MEMORY` on read-only mounts (and exits code `3` if no persistent home dir is writable). Never attempt to write into the mounted skill folder — present the drafted `<slug>.md` as a downloadable file and tell the user: *"Attach this `.md` file in future chats to reuse this exact style."*
4. **Honest Visual Inspection:** Always view `qa_pass1.png` and `qa_pass2.png` before declaring a render complete. Never claim to have inspected frames if image viewing was unavailable.
