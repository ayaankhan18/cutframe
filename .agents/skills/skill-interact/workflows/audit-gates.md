# Workflow: Engine-Aware Recurring Audit Gates (`skill-interact/workflows/audit-gates.md`)

1. **Checkpoint A — Pre-Production Gate:**
   - For `engine: code`: run `python -B skills/cutframe-code/engine/render_stitch.py validate-spec --spec project_spec.json --json` before coding HTML.
   - For `engine: ai`: confirm `02-design.md` and `03-storyboard.md` are both explicitly approved before generating `04-<platform>/` clip cards.
2. **Checkpoint B — Post-Render / Post-Download Forensic Gate:**
   - Route finished MP4 (`draft_video.mp4` or downloaded AI MP4) to `cutframe-audit` (`--engine code` or `--engine ai`).
   - Run `video_forensics.py` + inspect `qa_pass1.png` and `qa_pass2.png`.
   - On `CRITICAL`/`HIGH` findings -> pass `audit-report.json` to `cutframe-polish` and re-audit modified windows (max 2 auto-loops before escalating).
