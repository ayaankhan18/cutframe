# Workflow: Surgical Repair, Clip Stitch & Final Polish (`cutframe-polish/workflows/polish-and-finish.md`)

1. **Read `audit-report.json` (or Direct User Notes):** Identify failing timestamps and whether the project used `engine: code` or `engine: ai`.
2. **Apply Engine-Matched Repairs:**
   - **Code-Video (`engine: code`):** Patch only the failing scene(s) in `project_spec.json` / HTML (fix lag freeze with hover drift, fix blank flash with `sceneStart + 0.03s`, replace duplicate consecutive layout), re-render only the affected ~90s chunk, and re-stitch via `skills/cutframe-code/engine/render_stitch.py stitch`.
   - **AI-Video (`engine: ai`):** Stitch clean downloaded AI clips losslessly (optionally muxing external voiceover + `12–16%` BGM if clips were silent):
     ```bash
     python -B engine/polish_video.py stitch-clips --clips clip_01.mp4 clip_02.mp4 --out assembled.mp4 --json
     ```
     If any clip failed style-drift or morph QA in `cutframe-audit`, rewrite only that clip's prompt card cleanly and re-stitch once regenerated.
3. **Attach Clean Brand Logo Outro (If Provided):**
   ```bash
   python -B engine/polish_video.py attach-outro --video assembled.mp4 --outro brand_outro.mp4 --out final_video.mp4 --json
   ```
   *(Never add unrequested "next video" teaser cards unless explicitly asked.)*
4. **Re-Verify:** Run `cutframe-audit` on the modified timestamps to confirm `0 CRITICAL`, `0 HIGH` before delivery.
