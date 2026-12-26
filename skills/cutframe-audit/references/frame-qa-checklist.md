# Reference: Mandatory 2-Pass Frame QA Checklist

Never deliver a rendered video without visually inspecting **both** Pass 1 and Pass 2 contact sheets via `read_file`. A spotless mid-hold frame (`Pass 1`) frequently hides a Z-buffer polygon slice or blank flash `0.20s` earlier during a scene transition.

## Pass 1 — Scene Overview Contact Sheet
Generate 1 mid-hold frame per scene:
```bash
python -B engine/frame_qa.py pass1 --video final_video.mp4 --scenes "1.5,5.2,9.8,14.4,19.0,24.5,30.1,36.2,42.0" --out qa_pass1.png
```
*(Or omit `--scenes` and pass `--count 9` for evenly spaced frames.)*

Inspect every tile in `qa_pass1.png` against these 5 gates:
- [ ] **Framing & Density:** Hero cards fill the upper two-thirds cleanly with no dead vertical voids.
- [ ] **Safe Zone Clearance:** Top kicker/headline sits below platform top chrome; bottom captions sit clearly inside the lower safe band (`bottom: 240px–380px` on `1080x1920`) without touching hero cards or platform UI overlays.
- [ ] **Typography & Contrast:** Headlines, pill text, and active-word yellow highlight (`#FFE047` + `#141815`) are crisp and legible at phone scale.
- [ ] **Color & Brand Accuracy:** Palette matches the active style preset or requested brand tokens consistently across all scenes.
- [ ] **Spelling & Caption Sync:** Visible caption words match the approved script spelling with zero clipped characters.

## Pass 2 — Rapid Motion & Transition Glitch Check
Generate consecutive frames every `0.10s–0.15s` (default `0.12s`) across scene transitions and peak 3D entrance/exit moments:
```bash
python -B engine/frame_qa.py pass2 --video final_video.mp4 --windows "3.6:4.4,7.8:8.6,12.0:12.8,26.2:27.0" --step 0.12 --out qa_pass2.png
```

Inspect every consecutive frame in `qa_pass2.png` against these 4 hard glitch gates:
- [ ] **Zero Z-Buffer Slicing:** No card is cut in half or intersecting its own shadow plane mid-rotation (fix: remove nested `transform-style: preserve-3d`).
- [ ] **Zero Clipped Rounded Corners:** Extruded clay bevels and `border-radius` corners stay smooth throughout entrance/exit swings.
- [ ] **Zero Blank Start / Transition Frames:** No empty background flash between scenes (fix: start first visible element at `sceneStart + 0.03s` and cross-overlap exit/enter beats tightly).
- [ ] **Zero Element Collisions:** Exploded isometric layers, checklist pills, and floating spheres never collide with headlines or caption text during motion.

## Pass / Fail Gate Action
- **PASS:** Every checkbox in Pass 1 AND Pass 2 is clean -> deliver final MP4.
- **FAIL:** Log exact failing timestamp(s), patch the HyperFrames HTML/CSS/JS, re-run `npx hyperframes lint && npx hyperframes render`, and re-verify the failing QA pass before delivery.
