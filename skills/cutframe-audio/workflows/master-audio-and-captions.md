# Workflow: Master Voiceover, Music, SFX & Whisper Captions (`cutframe-audio/workflows/master-audio-and-captions.md`)

1. **Choose Voice Source (Script TTS vs. Voice-First Extraction):**
   - **Voice-First From User Video/Audio** (*"extract voice and design according to what I said"*):
     ```bash
     python -B engine/audio_master.py extract-voice --input <user_video_or_audio> --normalize --out voice_master.wav --json
     ```
     *(Skips TTS & separate normalize — preserves natural `1.0x` human speech while mastering cleanly to `-14 LUFS` / `-1.5 dBTP`.)*
   - **Script-First TTS:** Read `01-script.md` / `script.txt` verbatim, synthesize natural `1.0x` voiceover, and normalize:
     ```bash
     python -B engine/audio_master.py tts --script-file script.txt --voice en-IN-PrabhatNeural --out voice_raw.mp3 --json
     python -B engine/audio_master.py normalize --input voice_raw.mp3 --out voice_master.wav --json
     ```
   Capture exact `duration_s` from JSON output.
4. **Prepare Background Music Bed & Seamless Limited Mix (Optional / Recommended):**
   ```bash
   python -B engine/audio_master.py music --input bgm.mp3 --duration <duration_s> --fade-in 1.0 --fade-out 1.8 --out music_bed.wav --json
   python -B engine/audio_master.py mix --voice voice_master.wav --music music_bed.wav --music-volume 0.14 --out audio_master.wav --json
   ```
5. **Generate Clean Procedural UI Micro-SFX (Optional):**
   ```bash
   python -B engine/sfx_gen.py --kind pop --out sfx/pop.wav
   python -B engine/sfx_gen.py --kind whoosh --out sfx/whoosh.wav
   python -B engine/sfx_gen.py --kind click --out sfx/click.wav
   ```
6. **Sync Word-Level Phrase Captions & Spoken Beat Map (`captions.json` + `.srt` + `beats.json`):**
   ```bash
   python -B engine/caption_sync.py --audio voice_master.wav --script-file script.txt --format 9:16 --language <lang> --out captions.json --srt captions.srt --beats-out beats.json
   ```
   *(Omit `--script-file` when transcribing voice extracted directly from a user's video; pass `--format 16:9` for 5–7 word YouTube phrases; `--language hi` for Hinglish/Hindi. `beats.json` gives `cutframe-code` and `cutframe-ai` exact spoken visual beats and pacing energy.)*
7. **Hand Off:** Emit `voice_master.wav`, `music_bed.wav`, `audio_master.wav`, `sfx/`, `captions.json`, `captions.srt`, and `beats.json` to `cutframe-code` / `cutframe-ai`.
