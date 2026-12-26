# Workflow: Engine-Aware 4-Layer Forensic Video Audit (`cutframe-audit/workflows/audit-video.md`)

Run all 4 layers before issuing a `PASS` verdict. Set `--engine code` for HyperFrames MP4s or `--engine ai` for downloaded Google Flow / Kling / Veo clips.

## Step 1 — Automated Lag, Flash, Audio & Spec Forensics (`video_forensics.py`)
```bash
# Code-video MP4 (includes project_spec.json Art-Director checks):
python -B engine/video_forensics.py --engine code --video draft_video.mp4 --spec project_spec.json --out audit-report.json --json

# Downloaded AI-video MP4 (skips code-only spec checks; checks lag/freeze/black-frame/audio):
python -B engine/video_forensics.py --engine ai --video ai_clips_combined.mp4 --out audit-report.json --json
```

## Step 2 — Mandatory 2-Pass Contact Sheet Generation (`frame_qa.py`)
1. **Pass 1 (Overview):** `python -B engine/frame_qa.py pass1 --video <file.mp4> --count 9 --out qa_pass1.png --json`
2. **Pass 2 (Rapid `0.10–0.15s` Transitions & Flagged Windows):** `python -B engine/frame_qa.py pass2 --video <file.mp4> --windows "<t1:t2,t3:t4>" --step 0.12 --out qa_pass2.png --json`

## Step 3 — Harsh Visual Art-Director Inspection (`read_file`)
Open **both** `qa_pass1.png` and `qa_pass2.png` via `read_file` and score against [../references/frame-qa-checklist.md](../references/frame-qa-checklist.md) and [../references/forensic-rubric.md](../references/forensic-rubric.md):
- **`code` mode:** Z-buffer slicing, clipped corners, blank transition flashes, dead whitespace, duplicate consecutive layouts, caption overlap.
- **`ai` mode:** Compare directly against `02-design.md` and `library/video-design-sheets/<style>/` to flag character/style drift, AI morph glitches, garbled text, or voice/audio jumps.

## Step 4 — Issue Verdict & Route Fix Orders
- **`PASS` (`0 CRITICAL`, `0 HIGH`):** Clear for final delivery or `cutframe-polish` outro/thumbnail export.
- **`FAIL` (`>= 1 CRITICAL` or `HIGH`):** Record exact failing scene/clip IDs and timestamps in `audit-report.json` and route to `cutframe-polish` (surgical chunk fix for `code`, or clip trim/regeneration prompt fix for `ai`).
