# Workflow: Cross-Format Repurposing & Thumbnail Covers (`cutframe-polish/workflows/repurpose-and-thumbnail.md`)

## 1. Adapt `16:9` YouTube Explainer -> `9:16` Vertical Shorts/Reels Plan
```bash
python -B engine/polish_video.py reframe-plan --spec project_spec_16x9.json --out project_spec_9x16_plan.json --json
```
Automatically updates dimensions to `1080x1920` (`30fps`), switches caption budgets from `5–7` words to `2–4` words, applies `9:16` safe-zone padding (`188px 72px 490px`), and highlights candidate 30–60s vertical hook windows for `cutframe-video`.

## 2. Render Crisp HTML/CSS Thumbnail or Reel Cover (`chrome-headless-shell`)
Author a clean HTML/CSS/SVG cover matching the active Cutframe style (bold `<= 4` word hook headline, high contrast, zero tiny text), then render losslessly:
```bash
python -B engine/polish_video.py render-thumbnail --html cover.html --format 16:9 --out thumbnail_1280x720.png --json
python -B engine/polish_video.py render-thumbnail --html cover_reel.html --format 9:16 --out cover_1080x1920.png --json
```
Visually inspect the rendered PNG via `read_file` before delivering.
