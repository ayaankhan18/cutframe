#!/usr/bin/env python3
"""
audio_master.py — Voice Extraction, Voiceover TTS, -14 LUFS Normalization & Background Music Prep (`cutframe`)

Subcommands:
  extract-voice  Extract clean 1.0x voiceover WAV from any user video/audio file (optional inline -14 LUFS loudnorm).
  tts            Generate natural 1.0x narration via edge-tts (never accelerates speech).
  normalize      Normalize any voiceover file (TTS or BYO) to -14 LUFS / -1.5 dBTP via FFmpeg loudnorm.
  music          Trim or loop a background music bed to exact duration with a smooth 1.5-2.0s fade-out.
  mix            Mix normalized voiceover + ducked BGM with audio limiter.
"""

import argparse
import asyncio
import json
import os
import shutil
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def _ffmpeg_bin():
    ff = shutil.which("ffmpeg")
    if ff:
        return ff
    try:
        import imageio_ffmpeg  # type: ignore

        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return None


def _probe_duration(media_path):
    fp = shutil.which("ffprobe")
    if fp and os.path.isfile(media_path):
        proc = subprocess.run(
            [
                fp,
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=noprint_wrappers=1:nokey=1",
                media_path,
            ],
            capture_output=True,
            text=True,
            shell=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            try:
                return round(float(proc.stdout.strip()), 3)
            except ValueError:
                pass
    return None


def cmd_extract_voice(args):
    if not os.path.isfile(args.input):
        print(f"[FAIL] Input media file not found: {args.input}", file=sys.stderr)
        return 2

    ff = _ffmpeg_bin()
    if not ff:
        print("[FAIL] ffmpeg not found. Run: python -B skills/cutframe-code/engine/env_doctor.py --ensure", file=sys.stderr)
        return 3

    out_path = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)

    cmd = [ff, "-y", "-v", "error", "-i", os.path.abspath(args.input), "-vn"]
    if args.normalize:
        cmd.extend(["-af", f"loudnorm=I={args.lufs}:TP={args.true_peak}:LRA=11"])
    cmd.extend(["-acodec", "pcm_s16le", "-ar", "48000", out_path])

    proc = subprocess.run(cmd, capture_output=True, text=True, shell=False)
    if proc.returncode != 0:
        print(f"[FAIL] FFmpeg extract-voice failed: {proc.stderr.strip()}", file=sys.stderr)
        return 1

    dur = _probe_duration(out_path)
    payload = {
        "ok": True,
        "mode": "extract-voice",
        "source": os.path.abspath(args.input),
        "normalized": bool(args.normalize),
        "target_lufs": args.lufs if args.normalize else None,
        "true_peak_dbtp": args.true_peak if args.normalize else None,
        "rate": "1.0x (original)",
        "output": out_path,
        "duration_s": dur,
    }
    print(
        json.dumps(payload, indent=2)
        if args.json
        else f"[OK] Extracted 1.0x voice track ({'normalized' if args.normalize else 'raw'}) -> {out_path} ({dur}s)"
    )
    return 0


def cmd_tts(args):
    text = args.text
    if args.script_file:
        if not os.path.isfile(args.script_file):
            print(f"[FAIL] Script file not found: {args.script_file}", file=sys.stderr)
            return 2
        with open(args.script_file, "r", encoding="utf-8-sig") as fh:
            text = fh.read().strip()

    if not text:
        print("[FAIL] Provide --text or --script-file with non-empty narration text.", file=sys.stderr)
        return 2

    try:
        import edge_tts  # type: ignore
    except ImportError:
        print(
            "[FAIL] edge-tts is not installed. Run: python -B engine/env_doctor.py --ensure "
            "or pip install edge-tts",
            file=sys.stderr,
        )
        return 3

    out_path = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)

    async def _synth():
        communicate = edge_tts.Communicate(text=text, voice=args.voice, rate="+0%")
        await communicate.save(out_path)

    try:
        asyncio.run(_synth())
    except Exception as exc:
        print(f"[FAIL] edge-tts synthesis failed: {exc}", file=sys.stderr)
        return 1

    dur = _probe_duration(out_path)
    payload = {
        "ok": True,
        "mode": "tts",
        "voice": args.voice,
        "rate": "1.0x (+0%)",
        "output": out_path,
        "duration_s": dur,
    }
    print(json.dumps(payload, indent=2) if args.json else f"[OK] Synthesized 1.0x voiceover -> {out_path} ({dur}s)")
    return 0


def cmd_normalize(args):
    if not os.path.isfile(args.input):
        print(f"[FAIL] Input audio not found: {args.input}", file=sys.stderr)
        return 2

    ff = _ffmpeg_bin()
    if not ff:
        print("[FAIL] ffmpeg not found. Run: python -B engine/env_doctor.py --ensure", file=sys.stderr)
        return 3

    out_path = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)

    loudnorm = f"loudnorm=I={args.lufs}:TP={args.true_peak}:LRA=11"
    cmd = [
        ff,
        "-y",
        "-v",
        "error",
        "-i",
        os.path.abspath(args.input),
        "-af",
        loudnorm,
        "-ar",
        "48000",
        out_path,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, shell=False)
    if proc.returncode != 0:
        print(f"[FAIL] FFmpeg loudnorm failed: {proc.stderr.strip()}", file=sys.stderr)
        return 1

    dur = _probe_duration(out_path)
    payload = {
        "ok": True,
        "mode": "normalize",
        "target_lufs": args.lufs,
        "true_peak_dbtp": args.true_peak,
        "output": out_path,
        "duration_s": dur,
    }
    print(json.dumps(payload, indent=2) if args.json else f"[OK] Normalized ({args.lufs} LUFS) -> {out_path} ({dur}s)")
    return 0


def cmd_music(args):
    if not os.path.isfile(args.input):
        print(f"[FAIL] Input music file not found: {args.input}", file=sys.stderr)
        return 2
    if args.duration <= 0:
        print("[FAIL] --duration must be greater than 0.", file=sys.stderr)
        return 2

    ff = _ffmpeg_bin()
    if not ff:
        print("[FAIL] ffmpeg not found. Run: python -B engine/env_doctor.py --ensure", file=sys.stderr)
        return 3

    out_path = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)

    fade_in = max(0.0, min(args.fade_in, args.duration * 0.2))
    fade_out = max(0.5, min(args.fade_out, args.duration * 0.4))
    fade_start = max(0.0, round(args.duration - fade_out, 3))
    filters = []
    if fade_in > 0:
        filters.append(f"afade=t=in:st=0:d={round(fade_in, 3)}")
    filters.append(f"afade=t=out:st={fade_start}:d={round(fade_out, 3)}")
    af = ",".join(filters)
    cmd = [
        ff,
        "-y",
        "-v",
        "error",
        "-stream_loop",
        "-1",
        "-i",
        os.path.abspath(args.input),
        "-t",
        f"{args.duration:.3f}",
        "-af",
        af,
        "-ar",
        "48000",
        out_path,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, shell=False)
    if proc.returncode != 0:
        print(f"[FAIL] FFmpeg music prep failed: {proc.stderr.strip()}", file=sys.stderr)
        return 1

    payload = {
        "ok": True,
        "mode": "music",
        "duration_s": round(args.duration, 3),
        "fade_in_s": round(fade_in, 3),
        "fade_out_s": round(fade_out, 3),
        "recommended_hyperframes_volume": "0.14",
        "output": out_path,
    }
    print(json.dumps(payload, indent=2) if args.json else f"[OK] Prepared music bed ({args.duration:.2f}s, fade-in {fade_in:.1f}s / fade-out {fade_out:.1f}s) -> {out_path}")
    return 0


def cmd_mix(args):
    if not os.path.isfile(args.voice):
        print(f"[FAIL] Voiceover file not found: {args.voice}", file=sys.stderr)
        return 2
    if not os.path.isfile(args.music):
        print(f"[FAIL] Music file not found: {args.music}", file=sys.stderr)
        return 2
    ff = _ffmpeg_bin()
    if not ff:
        print("[FAIL] ffmpeg not found. Run: python -B engine/env_doctor.py --ensure", file=sys.stderr)
        return 3
    out_path = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    vol = max(0.05, min(0.25, args.music_volume))
    cmd = [
        ff,
        "-y",
        "-v",
        "error",
        "-i",
        os.path.abspath(args.voice),
        "-i",
        os.path.abspath(args.music),
        "-filter_complex",
        f"[0:a]volume=1.0[v];[1:a]volume={vol:.3f}[m];[v][m]amix=inputs=2:duration=first:dropout_transition=2,alimiter=limit=0.95[out]",
        "-map",
        "[out]",
        "-ar",
        "48000",
        out_path,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, shell=False)
    if proc.returncode != 0:
        print(f"[FAIL] FFmpeg audio mix failed: {proc.stderr.strip()}", file=sys.stderr)
        return 1
    dur = _probe_duration(out_path)
    payload = {
        "ok": True,
        "mode": "mix",
        "music_volume": round(vol, 3),
        "limiter": "alimiter=limit=0.95",
        "duration_s": dur,
        "output": out_path,
    }
    print(json.dumps(payload, indent=2) if args.json else f"[OK] Mixed voiceover + music ({vol:.0%}, limited) -> {out_path} ({dur}s)")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Cutframe audio mastering: natural 1.0x TTS, -14 LUFS loudnorm, and music bed prep.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_ext = sub.add_parser("extract-voice", help="Extract clean 1.0x voiceover WAV from any video or audio file.")
    p_ext.add_argument("--input", required=True, help="Input video or audio file (.mp4/.mov/.mkv/.m4a/.mp3/.wav).")
    p_ext.add_argument("--out", required=True, help="Output WAV voiceover path (e.g. voice_master.wav).")
    p_ext.add_argument("--normalize", action="store_true", help="Also apply -14 LUFS / -1.5 dBTP loudnorm inline.")
    p_ext.add_argument("--lufs", type=float, default=-14.0, help="Target integrated loudness when --normalize is set (default -14.0).")
    p_ext.add_argument("--true-peak", type=float, default=-1.5, help="Target true peak dBTP when --normalize is set (default -1.5).")
    p_ext.add_argument("--json", action="store_true", help="Emit JSON output.")

    p_tts = sub.add_parser("tts", help="Generate natural 1.0x voiceover using edge-tts.")
    p_tts.add_argument("--text", help="Inline narration text.")
    p_tts.add_argument("--script-file", help="Path to plain-text approved script file.")
    p_tts.add_argument("--voice", default="en-IN-PrabhatNeural", help="edge-tts neural voice name.")
    p_tts.add_argument("--out", required=True, help="Output audio path (e.g. voice_raw.mp3).")
    p_tts.add_argument("--json", action="store_true", help="Emit JSON output.")

    p_norm = sub.add_parser("normalize", help="Normalize voiceover to -14 LUFS / -1.5 dBTP via FFmpeg.")
    p_norm.add_argument("--input", required=True, help="Input voiceover file.")
    p_norm.add_argument("--out", required=True, help="Normalized output audio path.")
    p_norm.add_argument("--lufs", type=float, default=-14.0, help="Target integrated loudness (default -14.0).")
    p_norm.add_argument("--true-peak", type=float, default=-1.5, help="Target true peak dBTP (default -1.5).")
    p_norm.add_argument("--json", action="store_true", help="Emit JSON output.")

    p_mus = sub.add_parser("music", help="Trim/loop music bed to target duration with smooth fade-in and fade-out.")
    p_mus.add_argument("--input", required=True, help="Input royalty-free music file.")
    p_mus.add_argument("--duration", type=float, required=True, help="Target composition duration in seconds.")
    p_mus.add_argument("--fade-in", type=float, default=1.0, help="Opening fade-in seconds (default 1.0).")
    p_mus.add_argument("--fade-out", type=float, default=1.8, help="Final fade-out seconds (default 1.8).")
    p_mus.add_argument("--out", required=True, help="Output mastered music bed path.")
    p_mus.add_argument("--json", action="store_true", help="Emit JSON output.")

    p_mix = sub.add_parser("mix", help="Mix normalized voiceover + quiet ducked music bed (0.12-0.16) with audio limiter.")
    p_mix.add_argument("--voice", required=True, help="Normalized voiceover audio path.")
    p_mix.add_argument("--music", required=True, help="Prepared music bed audio path.")
    p_mix.add_argument("--music-volume", type=float, default=0.14, help="Music ducking ratio 0.12-0.16 (default 0.14).")
    p_mix.add_argument("--out", required=True, help="Output seamless mixed master audio path.")
    p_mix.add_argument("--json", action="store_true", help="Emit JSON output.")

    args = ap.parse_args()
    if args.cmd == "extract-voice":
        return cmd_extract_voice(args)
    if args.cmd == "tts":
        return cmd_tts(args)
    if args.cmd == "normalize":
        return cmd_normalize(args)
    if args.cmd == "music":
        return cmd_music(args)
    if args.cmd == "mix":
        return cmd_mix(args)
    return 2


if __name__ == "__main__":
    sys.exit(main())
