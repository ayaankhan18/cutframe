# Workflow: Autonomous Style & Script Framework Training (`style-trainer/workflows/train-style.md`)

## Step 0 — DEV Mode Auto-Guard & Graceful Fallback
Run `python -B .agents/skills/style-trainer/engine/style_store.py ensure-dev --json` first:
- **`DEV` enabled** *(writable `cutframe` repo)*: writes built-in updates into shared `library/`. Always turn `DEV` mode OFF (`python -B scripts/dev_mode.py off`) and run verification before finishing.
- **`MEMORY` fallback** *(read-only repo or end-user plugin install)*: saves personal styles into `~/Downloads/Cutframe User/cutframe/memory/` (auto-suffixing `<slug>-mine` if upgrading a built-in item).
- **`CHAT_DOWNLOAD` fallback** *(sandbox without writable disk)*: returns the complete `.md` spec and dual contact sheets directly as downloadable chat artifacts.

## Step 1 — 3-Branch Autonomous Intake & Real-Industry Naming
1. **Branch A — User gave NO style name** (*"train yourself on a new design"*):
   - Ask via popup/question: *"Would you like to give me a design style name or reference video, OR should I scan for a trending video design style (or pick from the Untrained Queue) and train myself?"*
   - If the user picks trending discovery: run **at most 2 quick searches** to spot a genuine trending motion-design style (check `style_store.py check-collision --name <slug>` so we never duplicate an existing style), learn its **real industry name** (never invent a fake name!), share 2–3 reference examples, and ask: **"I found `<Real Industry Name>` (`<slug>`) trending right now — should I train myself on it?"**
2. **Branch B — User gave a style name and/or reference video/link:**
   - If only a reference video/link (or loose description) was given, research what the real motion-design industry calls that style — never invent a random name.
   - Run `style_store.py check-collision --name <slug> --json`. Confirm with the user before starting capture.
3. **Branch C — Style is ALREADY trained:**
   - Check `style_store.py dashboard --json` and ask: **"I'm already trained on `<slug>` (currently `<score>/100`). Should I update my training based on this new reference?"**

## Step 2 — Hard Anti-Loop Fast-Capture Protocol (Never Hang in Browser Loops!)
- **Option A — Local MP4 in `temp/` (Fastest):** Extract 16-frame overview + `0.15s` motion strip via `python -B skills/cutframe-audit/engine/frame_qa.py extract-ref --video <ref.mp4> --out-dir temp/scratch/<slug>`.
- **Option B — Live Browser Study (Strict Time & Turn Caps):**
  1. **Scout Cap:** Max **2 search queries** -> immediately lock onto **2–3 strong, non-talking-head motion-design videos** (NEVER scout 8–10 channels).
  2. **Batch Cap:** Capture **max 2–3 screenshots per browser script call** (packing 5+ waits into one script triggers 30s timeouts).
  3. **Clean Frame Sequence:** Seek to target timestamp -> **pause immediately** -> move cursor outside player -> wait **`4.2s`** for YouTube/player chrome fade -> capture screenshot.
  4. **Retry Cap & Immediate Escape Hatch:** Max **1 retry per shot**. If ads, login walls, or timeouts persist past the cap, **STOP looping immediately** and hand the user the 2–3 exact video URLs so they can download MP4s into `temp/` cleanly.

## Step 3 — Video-Derived Spec, Composition Profile & Dual Reference Sheets
1. Tag every visual rule `observed`, `inferred`, or `unknown` and classify `Supports: code | ai | both`, `Recommended: code | ai`, and `Last Updated: YYYY-MM-DD`.
2. **Never Hardcode Brand Identity or Rigid Rules:** Use CSS custom properties (`--brand-accent`, semantic tokens) and infer the style's own **Adaptive Composition & Richness Profile** (`Whitespace Intent`, `Active Stage Occupancy Band`, `Motion Cadence Ceiling`, `Style-Authentic Richness Drivers`) directly from the studied videos so downstream skills adapt naturally without ruining the style.
3. Build BOTH visual sheets without deleting existing ones:
   - `sheet_01.jpg` (`synthetic-blueprint`): Original 6-panel brand-swappable HTML/CSS/SVG blueprint rendered via `chrome-headless-shell` (`1600x960`) and visually inspected via `read_file`.
   - `sheet_02.jpg` (`real-video-study`): Uncropped 16:9 / 9:16 real video study sheet (player chrome cleanly removed; never copy logos/handles) visually inspected via `read_file`.

## Step 4 — Strict Non-Regression Quality Gate, Save & Full Verification
1. **Check Quality Diff First:**
   ```bash
   python -B .agents/skills/style-trainer/engine/style_store.py diff --name <slug> --file <draft.md> --json
   ```
   - If `verdict == "regression"`, **STOP and warn the user clearly**: explain exact metrics that would drop (score, tokens, archetypes, confidence, snippet). Only apply with `--force-downgrade --reason "<explicit user override>"` if the user explicitly insists, displaying the logged disclaimer.
2. **Save Once — Inherited Everywhere (`style_store.py`):**
   ```bash
   python -B .agents/skills/style-trainer/engine/style_store.py save --kind style --file <draft.md> --name <slug> --json
   python -B .agents/skills/style-trainer/engine/style_store.py add-sheet --name <slug> --sheet <sheet_01.jpg> --kind synthetic-blueprint --json
   python -B .agents/skills/style-trainer/engine/style_store.py add-sheet --name <slug> --sheet <sheet_02.jpg> --kind real-video-study --json
   ```
   *(If an upgrade looks worse on review, restore immediately via `style_store.py rollback --name <slug>`.)*
3. **Sync Dashboard, Docs & Turn DEV Mode OFF:**
   - Run `python -B .agents/skills/style-trainer/engine/style_store.py sync-dashboard`.
   - In `DEV` mode, update `library/video-design-styles/README.md`, root `README.md`, and `governance/cutframe/OPERATING-STATE.md`.
   - Turn `DEV` mode OFF (`python -B scripts/dev_mode.py off`) and verify `python -B scripts/self_heal.py` + `python -B scripts/dev_mode.py release-check` pass with `Exit Code 0`.
