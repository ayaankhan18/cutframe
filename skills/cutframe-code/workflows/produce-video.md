# Workflow: Code-Rendered Video Production (`cutframe-code/workflows/produce-video.md`)

Enforce [../references/common-execution-rules.md](../references/common-execution-rules.md) and load 1 code runtime adapter from [../../../platforms/code/README.md](../../../platforms/code/README.md).

## Stage 1 — Bootstrap & Dual Reference Study
1. Run `python -B engine/env_doctor.py --ensure --json` and export `HYPERFRAMES_BROWSER_PATH` pointing strictly to `chrome-headless-shell`.
2. Pick a `supports: code` or `supports: both` style from [../../../library/video-design-styles/README.md](../../../library/video-design-styles/README.md) (or `.agents/skills/style-trainer/engine/style_store.py read --name <slug>`).
3. Visually inspect **both** the synthetic HTML/CSS/SVG blueprint AND real-footage study sheet inside `library/video-design-sheets/<slug>/` via `read_file`, then copy the style's 25–40 line Gold-Standard HTML/CSS/GSAP snippet.

## Stage 2 — Build & Validate `project_spec.json`
1. Anchor EVERY scene `start_s`, `end_s`, and mid-scene reveal programmatically to exact word timestamps from `cutframe-audio`'s `captions.json` and spoken semantic beats from `beats.json` (when present).
2. Conform to [../schemas/project_spec.schema.json](../schemas/project_spec.schema.json): zero consecutive duplicate `layout_archetype`s, `>= 60%` concrete visual metaphors (zero generic `"text box"` / `"bullet list"` placeholders), `<= 12–15` words/card, timed `choreography_beats[]` + varied `energy_level` when `richness_level: "rich"`, final-third parity with Scene 1, and chapter palette rotation on videos `> 2 min`.
3. Validate programmatically:
   ```bash
   python -B engine/render_stitch.py validate-spec --spec project_spec.json --json
   ```

## Stage 3 — Generate Modular HTML/CSS/SVG/GSAP & Render
1. Generate modular `index.html`, `scenes.html`, and `captions.html` adhering to [../references/hyperframes-render-contract.md](../references/hyperframes-render-contract.md) (one `.rig-3d` per stage, no nested `preserve-3d`, first element at `sceneStart + 0.03s`).
2. Run `npx hyperframes lint` to zero errors and plan chunking:
   ```bash
   python -B engine/render_stitch.py plan --spec project_spec.json --chunk 90 --json
   ```
3. Render `single-pass` (`<= 120s`) or ~90s chunks (`> 120s`) and stitch losslessly (`-c:v copy`) over one continuous audio master:
   ```bash
   python -B engine/render_stitch.py stitch --chunks chunk_01.mp4 chunk_02.mp4 --voice voice_master.wav --music music_bed.wav --music-volume 0.14 --out draft_video.mp4
   ```
4. Hand off `draft_video.mp4` + `project_spec.json` to `cutframe-audit` (`--engine code`).
