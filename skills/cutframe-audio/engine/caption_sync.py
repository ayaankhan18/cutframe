#!/usr/bin/env python3
"""
caption_sync.py — Dual-Backend Whisper Transcription & Approved-Script Word Aligner (`cutframe`)

Features:
  - Auto-detects faster-whisper (preferred: word_timestamps=True, vad_filter=False,
    condition_on_previous_text=False) with automatic fallback to official openai-whisper.
  - Enforces faithful Hinglish/Hindi spelling by aligning exact approved script words
    sequentially onto Whisper's word-level timestamps.
  - Groups aligned words into tight 2-4 word active-highlight caption chunks for HyperFrames.
  - Includes --align-only <raw_words.json> for pure stdlib offline testing & re-alignment.
"""

import argparse
import difflib
import json
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def _norm_token(word):
    return re.sub(r"[^a-z0-9\u0900-\u097f]+", "", word.lower())


def tokenize_script(text):
    return [w for w in re.split(r"\s+", (text or "").strip()) if w]


def align_script_to_words(script_words, raw_words):
    """Align exact approved script words sequentially onto Whisper word timestamps."""
    if not raw_words:
        return []
    if not script_words:
        return [
            {
                "word": str(w.get("word", "")).strip(),
                "start": round(float(w.get("start", 0.0)), 3),
                "end": round(float(w.get("end", w.get("start", 0.0))), 3),
            }
            for w in raw_words
            if str(w.get("word", "")).strip()
        ]

    s_norm = [_norm_token(w) for w in script_words]
    r_norm = [_norm_token(str(w.get("word", ""))) for w in raw_words]
    matcher = difflib.SequenceMatcher(None, s_norm, r_norm, autojunk=False)

    aligned = [None] * len(script_words)

    def _span_times(r_start, r_end, prev_end, next_start):
        if r_end > r_start:
            t0 = float(raw_words[r_start]["start"])
            t1 = float(raw_words[r_end - 1]["end"])
        else:
            t0 = prev_end
            t1 = max(next_start, prev_end + 0.25)
        if t1 <= t0:
            t1 = t0 + 0.12
        return t0, t1

    total_start = float(raw_words[0]["start"])
    total_end = max(float(raw_words[-1]["end"]), total_start + 0.2)

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        count = i2 - i1
        if count <= 0:
            continue
        if tag == "equal":
            for k in range(count):
                rw = raw_words[j1 + k]
                aligned[i1 + k] = {
                    "word": script_words[i1 + k],
                    "start": float(rw["start"]),
                    "end": float(rw["end"]),
                }
        else:
            prev_end = float(raw_words[j1 - 1]["end"]) if j1 > 0 else total_start
            next_start = float(raw_words[j2]["start"]) if j2 < len(raw_words) else total_end
            t0, t1 = _span_times(j1, j2, prev_end, next_start)
            step = (t1 - t0) / count
            for k in range(count):
                ws = t0 + k * step
                we = t0 + (k + 1) * step
                aligned[i1 + k] = {
                    "word": script_words[i1 + k],
                    "start": ws,
                    "end": we,
                }

    # Guarantee strictly monotonic, clean 3-decimal timestamps
    cursor = total_start
    result = []
    for item in aligned:
        if item is None:
            continue
        st = max(cursor, item["start"])
        en = max(st + 0.04, item["end"])
        cursor = en
        result.append({
            "word": item["word"],
            "start": round(st, 3),
            "end": round(en, 3),
        })
    return result


def chunk_captions(words, min_words=2, max_words=4, pause_gap=0.35):
    """Group aligned words into natural spoken phrases (2-4w for 9:16; 5-7w for 16:9) without 1-word orphans."""
    chunks = []
    buf = []
    min_w = max(1, min_words)
    max_w = max(min_w, max_words)

    def _flush():
        if not buf:
            return
        chunks.append({
            "index": len(chunks) + 1,
            "start": buf[0]["start"],
            "end": buf[-1]["end"],
            "text": " ".join(w["word"] for w in buf),
            "words": list(buf),
        })
        buf.clear()

    for idx, w in enumerate(words):
        buf.append(w)
        ends_clause = bool(re.search(r"[.!?।,:;]$", w["word"]))
        next_gap = (words[idx + 1]["start"] - w["end"]) if (idx + 1 < len(words)) else 0.0
        natural_pause = next_gap >= pause_gap
        if len(buf) >= max_w or ((ends_clause or natural_pause) and len(buf) >= min_w):
            _flush()
    _flush()

    # Prevent awkward isolated single-word trailing fragments
    if len(chunks) >= 2 and len(chunks[-1]["words"]) == 1:
        orphan = chunks.pop()
        prev = chunks[-1]
        prev["words"].extend(orphan["words"])
        prev["end"] = prev["words"][-1]["end"]
        prev["text"] = " ".join(w["word"] for w in prev["words"])
    return chunks


def build_spoken_beats(words, pause_gap=0.45, max_beat_s=5.5):
    """Group aligned spoken words into visual choreography beats for voice-first scene design."""
    if not words:
        return []
    beats = []
    buf = []

    def _suggest_energy(text, wps, idx, is_last, pause_after):
        if idx == 0:
            return "peak"
        if is_last:
            return "peak"
        if "?" in text or "!" in text or wps >= 3.2:
            return "peak"
        if pause_after >= 0.70:
            return "reset"
        if wps <= 2.1:
            return "calm"
        return "build"

    def _flush(pause_after=0.0, is_last=False):
        if not buf:
            return
        st = buf[0]["start"]
        en = buf[-1]["end"]
        dur = max(0.2, round(en - st, 3))
        txt = " ".join(w["word"] for w in buf)
        wps = round(len(buf) / dur, 2)
        idx = len(beats)
        beats.append({
            "beat_id": f"beat_{idx + 1:02d}",
            "start_s": round(st, 3),
            "end_s": round(en, 3),
            "duration_s": dur,
            "word_count": len(buf),
            "words_per_sec": wps,
            "pause_after_s": round(max(0.0, pause_after), 3),
            "suggested_energy": _suggest_energy(txt, wps, idx, is_last, pause_after),
            "text": txt,
        })
        buf.clear()

    for idx, w in enumerate(words):
        buf.append(w)
        st = buf[0]["start"]
        cur_dur = w["end"] - st
        ends_sentence = bool(re.search(r"[.!?।]$", w["word"]))
        ends_clause = bool(re.search(r"[,;:—]$", w["word"]))
        next_gap = (words[idx + 1]["start"] - w["end"]) if (idx + 1 < len(words)) else 0.0
        is_last = idx == len(words) - 1

        should_cut = (
            is_last
            or (ends_sentence and len(buf) >= 3)
            or (next_gap >= pause_gap and len(buf) >= 4)
            or (cur_dur >= max_beat_s and (ends_clause or len(buf) >= 6))
            or cur_dur >= (max_beat_s + 1.5)
        )
        if should_cut:
            _flush(pause_after=next_gap, is_last=is_last)

    _flush(pause_after=0.0, is_last=True)
    return beats


def _fmt_srt_time(seconds):
    ms_total = max(0, int(round(seconds * 1000)))
    hrs, rem = divmod(ms_total, 3600000)
    mins, rem = divmod(rem, 60000)
    secs, ms = divmod(rem, 1000)
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{ms:03d}"


def write_srt(chunks, path):
    lines = []
    for ch in chunks:
        lines.append(str(ch["index"]))
        lines.append(f"{_fmt_srt_time(ch['start'])} --> {_fmt_srt_time(ch['end'])}")
        lines.append(ch["text"])
        lines.append("")
    os.makedirs(os.path.dirname(os.path.abspath(path)) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))


def transcribe_audio(audio_path, language, model_size, backend):
    use_backend = backend
    if use_backend == "auto":
        try:
            import faster_whisper  # noqa: F401  # type: ignore

            use_backend = "faster-whisper"
        except ImportError:
            try:
                import whisper  # noqa: F401  # type: ignore

                use_backend = "openai-whisper"
            except ImportError:
                raise RuntimeError(
                    "Neither faster-whisper nor openai-whisper is installed. "
                    "Run: python -B engine/env_doctor.py --ensure"
                )

    raw_words = []
    if use_backend == "faster-whisper":
        from faster_whisper import WhisperModel  # type: ignore

        model = WhisperModel(model_size, device="auto", compute_type="int8")
        segments, _info = model.transcribe(
            audio_path,
            language=language or None,
            task="transcribe",
            word_timestamps=True,
            vad_filter=False,
            condition_on_previous_text=False,
        )
        for seg in segments:
            for w in getattr(seg, "words", None) or []:
                token = (w.word or "").strip()
                if token:
                    raw_words.append({"word": token, "start": float(w.start), "end": float(w.end)})
    elif use_backend == "openai-whisper":
        import whisper  # type: ignore

        model = whisper.load_model(model_size)
        res = model.transcribe(
            audio_path,
            language=language or None,
            task="transcribe",
            word_timestamps=True,
            condition_on_previous_text=False,
        )
        for seg in res.get("segments", []):
            for w in seg.get("words", []):
                token = str(w.get("word", "")).strip()
                if token:
                    raw_words.append({"word": token, "start": float(w["start"]), "end": float(w["end"])})
    else:
        raise RuntimeError(f"Unsupported backend: {use_backend}")

    return use_backend, raw_words


def main():
    ap = argparse.ArgumentParser(description="Cutframe dual-backend Whisper word-synced caption generator.")
    ap.add_argument("--audio", help="Normalized voiceover audio path (WAV/MP3).")
    ap.add_argument("--align-only", help="Skip Whisper and align directly from a raw word-timestamp JSON file.")
    ap.add_argument("--script-file", help="Approved script file whose exact spelling will be aligned onto timestamps.")
    ap.add_argument("--language", default="en", help="Spoken language code (use 'hi' for Hindi/Hinglish).")
    ap.add_argument("--model", default="small", help="Whisper model size: small or medium (default small).")
    ap.add_argument(
        "--backend",
        choices=["auto", "faster-whisper", "openai-whisper"],
        default="auto",
        help="Whisper backend (default auto: prefers faster-whisper, falls back to openai-whisper).",
    )
    ap.add_argument(
        "--format",
        choices=["9:16", "16:9", "1:1"],
        default="9:16",
        help="Format phrase preset: 9:16 (2-4 words), 16:9 (5-7 words), 1:1 (3-5 words).",
    )
    ap.add_argument("--min-words", type=int, help="Override minimum words per caption chunk.")
    ap.add_argument("--max-words", type=int, help="Override maximum words per caption chunk.")
    ap.add_argument("--out", required=True, help="Output HyperFrames captions JSON path.")
    ap.add_argument("--srt", help="Optional SRT subtitle output path.")
    ap.add_argument("--beats-out", help="Optional voice-first spoken beat-map JSON path (beats.json) for scene choreography.")
    args = ap.parse_args()

    presets = {"9:16": (2, 4), "16:9": (5, 7), "1:1": (3, 5)}
    p_min, p_max = presets[args.format]
    min_words = args.min_words if args.min_words is not None else p_min
    max_words = args.max_words if args.max_words is not None else p_max

    script_words = []
    if args.script_file:
        if not os.path.isfile(args.script_file):
            print(f"[FAIL] Script file not found: {args.script_file}", file=sys.stderr)
            return 2
        with open(args.script_file, "r", encoding="utf-8-sig") as fh:
            script_words = tokenize_script(fh.read())

    if args.align_only:
        if not os.path.isfile(args.align_only):
            print(f"[FAIL] Raw word JSON not found: {args.align_only}", file=sys.stderr)
            return 2
        try:
            with open(args.align_only, "r", encoding="utf-8-sig") as fh:
                loaded = json.load(fh)
            raw_words = loaded["words"] if isinstance(loaded, dict) and "words" in loaded else loaded
            backend_used = "align-only"
        except Exception as exc:
            print(f"[FAIL] Could not parse --align-only JSON: {exc}", file=sys.stderr)
            return 2
    else:
        if not args.audio or not os.path.isfile(args.audio):
            print(f"[FAIL] Audio file not found: {args.audio}", file=sys.stderr)
            return 2
        try:
            backend_used, raw_words = transcribe_audio(args.audio, args.language, args.model, args.backend)
        except Exception as exc:
            print(f"[FAIL] Whisper transcription failed: {exc}", file=sys.stderr)
            return 3

    aligned = align_script_to_words(script_words, raw_words)
    chunks = chunk_captions(aligned, min_words=min_words, max_words=max_words)

    out_path = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    payload = {
        "backend": backend_used,
        "format": args.format,
        "language": args.language,
        "script_aligned": bool(script_words),
        "word_count": len(aligned),
        "chunk_count": len(chunks),
        "chunks": chunks,
        "words": aligned,
    }
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)

    if args.srt:
        write_srt(chunks, args.srt)

    if args.beats_out:
        beats = build_spoken_beats(aligned)
        beats_abs = os.path.abspath(args.beats_out)
        os.makedirs(os.path.dirname(beats_abs) or ".", exist_ok=True)
        beats_payload = {
            "source_captions": out_path,
            "format": args.format,
            "language": args.language,
            "beat_count": len(beats),
            "duration_s": aligned[-1]["end"] if aligned else 0.0,
            "beats": beats,
        }
        with open(beats_abs, "w", encoding="utf-8") as fh:
            json.dump(beats_payload, fh, indent=2, ensure_ascii=False)

    print(f"[OK] Synced {len(aligned)} words into {len(chunks)} chunks ({backend_used}) -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
