# Reference: 4-Layer Forensic & Art-Director Severity Rubric (`cutframe-audit`)

Classify every technical and creative defect strictly by severity — never wave away lag frames, blank flashes, or repetitive layouts as "minor".

| Severity | Technical Forensics (`video_forensics.py`) | Visual & Art-Director Inspection (`Pass 1 + Pass 2`) | Gate Action |
|---|---|---|---|
| **CRITICAL** | Black frames, audio clipping (`> -0.8 dBTP`), severe A/V sync drift (`> 0.40s`), missing video/audio stream, broken MP4 | SwiftShader Z-buffer half-card slicing, clipped/unreadable captions, broken closing brand logo, garbled text | **HARD BLOCK** — must fix via `cutframe-polish` & re-audit |
| **HIGH** | Unintended frozen/lag spans (`>= 0.65s` stuck frame), blank solid-color transition flashes, FPS drop (`< 23.5fps`), severe `EMPTY_VOID_STAGE` (`>= 55%` of frames below calibrated style occupancy floor), consecutive duplicate `layout_archetype`, `< 60%` visual metaphors | Empty flash between scenes, overlapping UI/caption collision, 2+ consecutive lookalike layouts, dead final-third fatigue | **BLOCK** — repair affected scene/chunk & re-verify |
| **MEDIUM** | Loudness drift outside `-16..-12 LUFS`, moderate `EMPTY_VOID_STAGE` (`25–54%` empty frames), `GENERIC_STATIC_SLIDE` (under-animated hold beyond style cadence ceiling), `SPARSE_CHOREOGRAPHY` in `rich` mode, card copy `> 15 words`, long video (`> 2 min`) missing palette rotation | Slightly high dead whitespace (`35–45%`), minor margin imbalance, under-animated hold beat | **FIX RECOMMENDED** — polish weakest scenes |
| **LOW** | Slight pacing polish opportunity, optional extra SFX beat | Minor spacing or contrast tweak | **ADVISORY** — log cleanly without blocking |
