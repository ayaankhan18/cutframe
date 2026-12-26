# Reference: Audio Mastering & Whisper Word-Synced Captions

## Contents
- [Voiceover Generation (Local-First Hybrid)](#voiceover-generation-local-first-hybrid)
- [Loudness Normalization & Music Bed Mixing](#loudness-normalization--music-bed-mixing)
- [Dual-Backend Whisper Transcription](#dual-backend-whisper-transcription)
- [Hinglish, Hindi & Multilingual Script Alignment](#hinglish-hindi--multilingual-script-alignment)

---

## Voiceover Generation (Local-First Hybrid)
Cutframe supports three voiceover sources in priority order:

1. **Default — Free Local-First Neural TTS (`edge-tts`):** Zero API keys required, natural English, Hindi, and Hinglish voices.
   ```bash
   python -B engine/audio_master.py tts --script-file script.txt --voice en-IN-PrabhatNeural --out voice_raw.mp3
   ```
   - Useful Indian/English voices: `en-IN-PrabhatNeural`, `en-IN-NeerjaNeural`, `hi-IN-MadhurNeural`, `hi-IN-SwaraNeural`, `en-US-AndrewMultilingualNeural`, `en-US-EmmaMultilingualNeural`.
2. **Bring-Your-Own (BYO) Voiceover:** Accept any user-supplied `.wav`, `.mp3`, or `.m4a` recording and skip straight to `normalize`.
3. **Optional Commercial API TTS:** If the user explicitly provides an ElevenLabs, OpenAI, or Gemini TTS key in `.env`, generate raw speech via their chosen provider, then pass the file into `audio_master.py normalize`.

**Strict Pacing Rule:** Always keep speech at natural **`1.0x`** speed with explicit short pauses at punchlines and scene changes. **Never** apply FFmpeg `atempo` speedup filters (like `atempo=1.08`), which crush pauses and make reels sound rushed.

## Loudness Normalization & Music Bed Mixing
Phone speakers expose uneven speech levels immediately. Master both tracks deterministically via `engine/audio_master.py`:

- **Voiceover Normalization (`-14 LUFS`, `-1.5 dBTP`):**
  ```bash
  python -B engine/audio_master.py normalize --input voice_raw.mp3 --out voice_master.wav --json
  ```
  Applies FFmpeg `loudnorm=I=-14:TP=-1.5:LRA=11` (mono/stereo `48kHz` PCM WAV) and reports exact `duration_s`.
- **Subtle Background Music Bed (`16%` + smooth fade-out):**
  ```bash
  python -B engine/audio_master.py music --input bgm.mp3 --duration 44.6 --fade-out 1.8 --out music_bed.wav
  ```
  Trims or loops the bed to exact duration, adds a smooth `1.5–2.0s` `afade=t=out` ending fade, and attaches in HyperFrames at `data-volume="0.16"`.

## Dual-Backend Whisper Transcription
`engine/caption_sync.py` automatically detects the best installed backend (`--backend auto`):

1. **`faster-whisper` (Preferred):** ~4x faster on CPU with lower memory usage; runs `small` or `medium` model with:
   - `word_timestamps=True`
   - `vad_filter=False` *(prevents Whisper from skipping short words or clipping sentence starts)*
   - `condition_on_previous_text=False` *(prevents hallucinated loops or merged segments)*
2. **`openai-whisper` (Automatic Fallback):** Wraps official `openai/whisper` with `word_timestamps=True` and `condition_on_previous_text=False` when `faster-whisper` is unavailable.

## Hinglish, Hindi & Multilingual Script Alignment
- **CRITICAL Gotcha:** Never transcribe Hindi or Hinglish audio with `language="en"`. English mode silently translates Hindi words into English and drops word-level timing accuracy.
- **Correct Hinglish / Hindi Workflow:**
  1. Pass `--language hi` (`task="transcribe"`) to `caption_sync.py`.
  2. Supply the exact approved Romanized Hinglish (or Devanagari/target-script) text via `--script-file script.txt`.
  3. `caption_sync.py` aligns every approved script word sequentially onto Whisper's word-level timestamps (using proportional interpolation when Whisper splits or merges a token) so on-screen spelling stays 100% faithful to the approved script.
  4. Output chunks are grouped into tight **2–4 word lines** with exact `start` and `end` times per word for active-word yellow pill highlighting.
