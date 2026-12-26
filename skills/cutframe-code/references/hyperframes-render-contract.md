# Reference: HyperFrames Render Contract & Zero-Glitch Chromium Rules

## Contents
- [Core HTML Composition Contract](#core-html-composition-contract)
- [Environment Setup (Local Windows/macOS/Linux & Web Sandboxes)](#environment-setup-local-windowsmacoslinux--web-sandboxes)
- [Core HyperFrames CLI Commands](#core-hyperframes-cli-commands)
- [Zero-Glitch Headless Chromium (SwiftShader) 3D Rules](#zero-glitch-headless-chromium-swiftshader-3d-rules)
- [Common Gotchas](#common-gotchas)

---

## Core HTML Composition Contract
HyperFrames (`heygen-com/hyperframes`) renders standard HTML, CSS, JavaScript, and seekable animations frame-by-frame in headless Chromium and muxes the result with FFmpeg.

- **Root Composition Container:**
  ```html
  <div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-duration="44.60">
    <!-- Scene blocks and audio tracks -->
  </div>
  ```
  The root `data-duration` strictly defines total video length (match it to `voice_master.wav` duration + a clean `0.4–0.8s` ending tail).
- **Timed Scene & Clip Elements:**
  Use explicit `data-start` and `data-duration` attributes on scene containers and media elements so HyperFrames can seek deterministically to any frame `t`.
- **Independent Audio Tracks:**
  Attach narration and background music as explicit `<audio>` tracks with `data-start="0"` and explicit `data-volume` (`1.0` for normalized voiceover, `0.16` for ducked background music).

## Environment Setup (Local Windows/macOS/Linux & Web Sandboxes)
Run `python -B engine/env_doctor.py --ensure --json` first to verify or automatically load all missing prerequisites before making any video. Official core repositories for agent reference & manual fallback:
- **HyperFrames:** https://github.com/heygen-com/hyperframes (`npx --yes hyperframes@latest check`)
- **FFmpeg:** https://github.com/FFmpeg/FFmpeg (or https://github.com/imageio/imageio-ffmpeg)
- **Whisper:** https://github.com/SYSTRAN/faster-whisper (preferred) · https://github.com/openai/whisper (fallback)

- **Linux / Code-Executing Web Sandboxes (Claude.ai, Gemini Web Tasks):**
  ```bash
  export PATH="$HOME/.local/node22/bin:$HOME/.local/bin:$PATH"
  export HYPERFRAMES_BROWSER_PATH=$(find "$HOME/.cache/hf-browser" -type f -name "chrome-headless-shell" | head -n 1)
  ```
- **Windows (PowerShell):**
  ```powershell
  $env:HYPERFRAMES_BROWSER_PATH = (python -B skills/cutframe-code/engine/env_doctor.py --print-browser)
  ```
- **Always use `chrome-headless-shell`:** System Chrome / Chromium frequently fails against `127.0.0.1` with `ERR_BLOCKED_BY_ADMINISTRATOR` or policy locks.

## Core HyperFrames CLI Commands
```bash
# Lint structure, durations, and assets (must reach 0 errors before rendering)
npx hyperframes lint

# Browser-backed layout/contrast/runtime check
npx hyperframes check

# Live interactive preview (local coding agents)
npx hyperframes preview ./index.html

# Deterministic render (default 1080x1920 @ 30fps MP4)
npx hyperframes render --output final_video.mp4
```

## Zero-Glitch Headless Chromium (SwiftShader) 3D Rules
Headless Chromium renders CSS 3D using software WebGL/GL (`SwiftShader`). Standard browser 3D habits trigger Z-buffer polygon slicing and subpixel border shimmer during deterministic frame stepping. Always obey these 6 rules:

1. **Never Nest `transform-style: preserve-3d`:** Nesting `preserve-3d` across a rotating parent and rotating children causes cards to slice cleanly in half mid-rotation and clips `border-radius`.
2. **One 3D Rig Per Stage:** Set `perspective: 1400px` on `.stage-box`, apply 3D entrance/exit tilts (`rotationX`, `rotationY`, `scale`) on a **single** `.rig-3d` wrapper with `backface-visibility: hidden`, and animate child cards/pills on flat non-intersecting planes (`y`, `scale`, `opacity`).
3. **Prevent Subpixel Shadow Shimmer:** Never animate slow fractional `rotationX`/`rotationY` sweeps across multi-shadow rounded cards during a scene hold. Settle into a crisp hero tilt (`restX: 3` to `5`, `restY: -5` to `5`) and use pure vertical drift (`y: 0 -> -10 -> 0`) during holds.
4. **Bake Physical Thickness with Stepped Box-Shadows:** Build 3D card depth using stacked `box-shadow` extruded lips (`4px`, `8px`, `12px` darker bottom rims + top inner specular highlight + soft ambient drop shadow) instead of fragile CSS 3D side-face polygons.
5. **Isolate Exploded Isometric Stacks:** Give each layer in an exploded stack its own isolated `transformPerspective: 900, rotationX: 50, rotationZ: -22` in strict paint order (`z-index: 1..N`) with non-overlapping `x`/`y` offsets, isolated from sibling checklist rows.
6. **Eliminate Blank Transition Frames:** Trigger the first visible element of every scene at **`sceneStart + 0.03s`** (never waiting `0.3s+` on an empty canvas).

## Common Gotchas
- **Orphaned browser processes:** If a render cancels mid-flight, re-run `npx hyperframes check` or `env_doctor.py` before re-rendering.
- **Font loading determinism:** Bundle or self-host local fonts (or wait on `document.fonts.ready`) so headless Chromium never swaps system fallback fonts mid-render.
- **Skipping Pass 2 QA:** A spotless mid-hold frame (`Pass 1`) can still hide a sliced 3D card `0.2s` earlier during transition. Always inspect both passes.
