# 💻 cutframe — Complete CLI Reference (`docs/cli_reference.md`)

## Contents
- [1. Audio, Voice Extraction, SFX, Captions and Spoken Beats](#1-audio-voice-extraction-sfx-captions-and-spoken-beats)
- [2. Bootstrap, Storyboard and Chunked Stitch](#2-bootstrap-storyboard-and-chunked-stitch)
- [3. Engine-Aware 4-Layer Forensics and 2-Pass QA](#3-engine-aware-4-layer-forensics-and-2-pass-qa)
- [4. Polish, Clip Stitch, Outro and Thumbnails](#4-polish-clip-stitch-outro-and-thumbnails)
- [5. Style Trainer, Training Dashboard, State and Root Maintenance](#5-style-trainer-training-dashboard-state-and-root-maintenance)

---

## 1. Audio, Voice Extraction, SFX, Captions and Spoken Beats
```bash
python -B skills/cutframe-audio/engine/audio_master.py extract-voice --input user_video.mp4 --normalize --out voice_master.wav --json
python -B skills/cutframe-audio/engine/audio_master.py tts --script-file script.txt --voice en-IN-PrabhatNeural --out voice_raw.mp3 --json
python -B skills/cutframe-audio/engine/audio_master.py normalize --input voice_raw.mp3 --out voice_master.wav --json
python -B skills/cutframe-audio/engine/audio_master.py music --input bgm.mp3 --duration 44.6 --fade-in 1.0 --fade-out 1.8 --out music_bed.wav --json
python -B skills/cutframe-audio/engine/audio_master.py mix --voice voice_master.wav --music music_bed.wav --music-volume 0.14 --out audio_master.wav --json
python -B skills/cutframe-audio/engine/sfx_gen.py --kind pop --out sfx/pop.wav --json
python -B skills/cutframe-audio/engine/caption_sync.py --audio voice_master.wav --script-file script.txt --format 16:9 --language en --out captions.json --srt captions.srt --beats-out beats.json
```

## 2. Bootstrap, Storyboard and Chunked Stitch
```bash
python -B skills/cutframe-code/engine/env_doctor.py --ensure --json
python -B skills/cutframe-code/engine/env_doctor.py --print-browser
python -B skills/cutframe-code/engine/render_stitch.py validate-spec --spec project_spec.json --json
python -B skills/cutframe-code/engine/render_stitch.py plan --spec project_spec.json --chunk 90 --json
python -B skills/cutframe-code/engine/render_stitch.py stitch --chunks chunk_01.mp4 chunk_02.mp4 --voice voice_master.wav --music music_bed.wav --music-volume 0.14 --out draft_video.mp4 --json
```

## 3. Engine-Aware 4-Layer Forensics and 2-Pass QA
```bash
python -B skills/cutframe-audit/engine/video_forensics.py --engine code --video draft_video.mp4 --spec project_spec.json --style notebook-doodle-sketch --out audit-report.json --json
python -B skills/cutframe-audit/engine/video_forensics.py --engine ai --video ai_clips.mp4 --style vox-editorial --out audit-report.json --json
python -B skills/cutframe-audit/engine/frame_qa.py pass1 --video draft_video.mp4 --count 9 --out qa_pass1.png --json
python -B skills/cutframe-audit/engine/frame_qa.py pass2 --video draft_video.mp4 --windows "3.6:4.4,7.8:8.6" --step 0.12 --out qa_pass2.png --json
python -B skills/cutframe-audit/engine/frame_qa.py extract-ref --video ref.mp4 --out-dir temp/scratch/ref --count 16 --motion-step 0.15 --json
```

## 4. Polish, Clip Stitch, Outro and Thumbnails
```bash
python -B skills/cutframe-polish/engine/polish_video.py stitch-clips --clips clip_01.mp4 clip_02.mp4 --out assembled.mp4 --json
python -B skills/cutframe-polish/engine/polish_video.py attach-outro --video assembled.mp4 --outro brand_outro.mp4 --out final_video.mp4 --json
python -B skills/cutframe-polish/engine/polish_video.py reframe-plan --spec project_spec_16x9.json --out project_spec_9x16.json --json
python -B skills/cutframe-polish/engine/polish_video.py render-thumbnail --html cover.html --format 16:9 --out thumbnail_1280x720.png --json
```

## 5. Style Trainer, Training Dashboard, State and Root Maintenance
```bash
# Style Trainer, Non-Regression Gate, Snapshot/Rollback & Live Dashboard
python -B .agents/skills/style-trainer/engine/style_store.py ensure-dev [--json]
python -B .agents/skills/style-trainer/engine/style_store.py check-collision --name <slug> [--aliases a b] [--json]
python -B .agents/skills/style-trainer/engine/style_store.py diff --name <slug> --file <draft.md> [--json]
python -B .agents/skills/style-trainer/engine/style_store.py mode|list|read|save|rollback|add-sheet
python -B .agents/skills/style-trainer/engine/style_store.py dashboard [--json]
python -B .agents/skills/style-trainer/engine/style_store.py sync-dashboard [--force] [--json]

# Project Stage State Manager (skill-interact)
python -B .agents/skills/skill-interact/engine/state_manager.py init --dir <project_dir> --brief <video-brief.json> --json
python -B .agents/skills/skill-interact/engine/state_manager.py advance --dir <project_dir> --stage <stage> --artifact <file> --json
python -B .agents/skills/skill-interact/engine/state_manager.py status --dir <project_dir> --json

# Root Workspace Bridge, Health & Release Checks
python -B scripts/bridge_user_workspace.py init|sync|status|scan|save-ref
python -B scripts/self_heal.py
python -B scripts/cleanup_workspace.py --git-ready
python -B scripts/dev_mode.py on|off|status|release-check
```
