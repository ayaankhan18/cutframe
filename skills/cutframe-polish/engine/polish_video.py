#!/usr/bin/env python3
"""
polish_video.py — Thumbnail Renderer, Brand Outro Attacher & 16:9->9:16 Reframe Planner (`cutframe-polish`)

Subcommands:
  render-thumbnail  Render crisp 1280x720 (16:9) or 1080x1920 (9:16) cover PNG/JPG via chrome-headless-shell.
  attach-outro      Append a rendered brand logo outro MP4 cleanly onto a main MP4 via FFmpeg.
  reframe-plan      Convert a 16:9 project_spec.json into a 9:16 vertical Shorts/Reels adaptation plan.
"""

import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def _find_headless_shell():
    env_p = os.environ.get("HYPERFRAMES_BROWSER_PATH", "").strip()
    if env_p and os.path.isfile(env_p):
        return env_p
    home = os.path.expanduser("~")
    roots = [
        os.path.join(home, ".cache", "hf-browser"),
        os.path.join(home, ".cache", "puppeteer"),
        os.path.join(home, ".cache", "ms-playwright"),
    ]
    local_app = os.environ.get("LOCALAPPDATA", "")
    if local_app:
        roots.extend([os.path.join(local_app, "hf-browser"), os.path.join(local_app, "ms-playwright")])
    for root in roots:
        if not os.path.isdir(root):
            continue
        for exe in ("chrome-headless-shell.exe", "chrome-headless-shell"):
            matches = glob.glob(os.path.join(root, "**", exe), recursive=True)
            for m in matches:
                if os.path.isfile(m):
                    return m
    return None


def _ffmpeg_bin():
    ff = shutil.which("ffmpeg")
    if ff:
        return ff
    try:
        import imageio_ffmpeg  # type: ignore

        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return None


def cmd_render_thumbnail(args):
    if not os.path.isfile(args.html):
        print(f"[FAIL] HTML cover template not found: {args.html}", file=sys.stderr)
        return 2
    browser = _find_headless_shell()
    if not browser:
        print("[FAIL] chrome-headless-shell not found. Run: python -B skills/cutframe-code/engine/env_doctor.py --ensure", file=sys.stderr)
        return 3

    dims = {"16:9": (1280, 720), "9:16": (1080, 1920), "1:1": (1080, 1080)}
    w, h = dims[args.format]
    out_abs = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_abs) or ".", exist_ok=True)

    url = "file:///" + os.path.abspath(args.html).replace("\\", "/")
    cmd = [
        browser,
        "--headless",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--window-size={w},{h}",
        "--force-device-scale-factor=1",
        f"--screenshot={out_abs}",
        url,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, shell=False)
    if proc.returncode != 0 or not os.path.isfile(out_abs):
        print(f"[FAIL] Thumbnail render failed: {proc.stderr.strip()}", file=sys.stderr)
        return 1

    payload = {"ok": True, "format": args.format, "width": w, "height": h, "output": out_abs}
    print(json.dumps(payload, indent=2) if args.json else f"[OK] Rendered {w}x{h} cover -> {out_abs}")
    return 0


def cmd_stitch_clips(args):
    ff = _ffmpeg_bin()
    if not ff:
        print("[FAIL] ffmpeg not found. Run: python -B skills/cutframe-code/engine/env_doctor.py --ensure", file=sys.stderr)
        return 3
    for ch in args.clips:
        if not os.path.isfile(ch):
            print(f"[FAIL] Clip file not found: {ch}", file=sys.stderr)
            return 2
    if args.voice and not os.path.isfile(args.voice):
        print(f"[FAIL] Voiceover file not found: {args.voice}", file=sys.stderr)
        return 2
    if args.music and not os.path.isfile(args.music):
        print(f"[FAIL] Music file not found: {args.music}", file=sys.stderr)
        return 2

    out_abs = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_abs) or ".", exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="cutframe_clips_") as tmpdir:
        lst = os.path.join(tmpdir, "clips.txt")
        with open(lst, "w", encoding="utf-8") as fh:
            for item in args.clips:
                safe = os.path.abspath(item).replace("\\", "/").replace("'", "'\\''")
                fh.write(f"file '{safe}'\n")
        cmd = [ff, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst]
        if args.voice and args.music:
            vol = max(0.05, min(0.25, args.music_volume))
            cmd.extend([
                "-i", os.path.abspath(args.voice),
                "-i", os.path.abspath(args.music),
                "-filter_complex",
                f"[1:a]volume=1.0[v];[2:a]volume={vol:.3f}[m];[v][m]amix=inputs=2:duration=first:dropout_transition=2,alimiter=limit=0.95[aout]",
                "-map", "0:v:0", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out_abs,
            ])
        elif args.voice:
            cmd.extend(["-i", os.path.abspath(args.voice), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out_abs])
        else:
            cmd.extend(["-c", "copy", "-movflags", "+faststart", out_abs])
        proc = subprocess.run(cmd, capture_output=True, text=True, shell=False)
        if proc.returncode != 0:
            print(f"[FAIL] Clip stitch failed: {proc.stderr.strip()}", file=sys.stderr)
            return 1

    payload = {"ok": True, "clips": len(args.clips), "external_audio": bool(args.voice), "output": out_abs}
    print(json.dumps(payload, indent=2) if args.json else f"[OK] Stitched {len(args.clips)} clip(s) -> {out_abs}")
    return 0


def cmd_attach_outro(args):
    for p in (args.video, args.outro):
        if not os.path.isfile(p):
            print(f"[FAIL] File not found: {p}", file=sys.stderr)
            return 2
    ff = _ffmpeg_bin()
    if not ff:
        print("[FAIL] ffmpeg not found. Run: python -B skills/cutframe-code/engine/env_doctor.py --ensure", file=sys.stderr)
        return 3

    out_abs = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_abs) or ".", exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="cutframe_outro_") as tmpdir:
        lst = os.path.join(tmpdir, "concat.txt")
        with open(lst, "w", encoding="utf-8") as fh:
            for item in (args.video, args.outro):
                safe = os.path.abspath(item).replace("\\", "/").replace("'", "'\\''")
                fh.write(f"file '{safe}'\n")
        cmd = [ff, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", out_abs]
        proc = subprocess.run(cmd, capture_output=True, text=True, shell=False)
        if proc.returncode != 0:
            print(f"[FAIL] Outro concat failed (ensure matching resolution/codec/fps): {proc.stderr.strip()}", file=sys.stderr)
            return 1

    payload = {"ok": True, "output": out_abs}
    print(json.dumps(payload, indent=2) if args.json else f"[OK] Attached brand outro -> {out_abs}")
    return 0


def cmd_reframe_plan(args):
    if not os.path.isfile(args.spec):
        print(f"[FAIL] Spec file not found: {args.spec}", file=sys.stderr)
        return 2
    try:
        with open(args.spec, "r", encoding="utf-8-sig") as fh:
            spec = json.load(fh)
    except Exception as exc:
        print(f"[FAIL] Invalid JSON in {args.spec}: {exc}", file=sys.stderr)
        return 2

    scenes = spec.get("scenes") or []
    adapted = dict(spec)
    adapted["project_id"] = f"{spec.get('project_id', 'video')}-shorts-9x16"
    adapted["format"] = "9:16"
    adapted["width"] = 1080
    adapted["height"] = 1920
    adapted["fps"] = 30
    adapted["caption_budget"] = {"min_words": 2, "max_words": 4, "safe_bottom_px": "240-380"}
    adapted["safe_zone_padding"] = "188px 72px 490px"

    # Build 30-60s candidate vertical cut windows from existing scenes
    clips = []
    cur_scenes = []
    cur_start = None
    for sc in scenes:
        st = float(sc.get("start_s", 0))
        en = float(sc.get("end_s", st))
        if cur_start is None:
            cur_start = st
        cur_scenes.append(sc.get("id", "scene"))
        if (en - cur_start) >= 35.0:
            clips.append({
                "clip_index": len(clips) + 1,
                "start_s": round(cur_start, 2),
                "end_s": round(en, 2),
                "duration_s": round(en - cur_start, 2),
                "scene_ids": list(cur_scenes),
            })
            cur_scenes.clear()
            cur_start = None
    if cur_scenes and cur_start is not None:
        end_last = float(scenes[-1].get("end_s", cur_start))
        clips.append({
            "clip_index": len(clips) + 1,
            "start_s": round(cur_start, 2),
            "end_s": round(end_last, 2),
            "duration_s": round(end_last - cur_start, 2),
            "scene_ids": list(cur_scenes),
        })
    adapted["recommended_vertical_clips"] = clips

    out_abs = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_abs) or ".", exist_ok=True)
    with open(out_abs, "w", encoding="utf-8") as fh:
        json.dump(adapted, fh, indent=2)

    payload = {"ok": True, "clips": len(clips), "output": out_abs}
    print(json.dumps(payload, indent=2) if args.json else f"[OK] Generated 9:16 reframe plan ({len(clips)} clip window(s)) -> {out_abs}")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Cutframe polisher: thumbnail covers, brand outro attachment, and 16:9->9:16 reframe plans.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    pt = sub.add_parser("render-thumbnail", help="Render 1280x720 or 1080x1920 cover PNG via chrome-headless-shell.")
    pt.add_argument("--html", required=True, help="HTML cover template file.")
    pt.add_argument("--format", choices=["16:9", "9:16", "1:1"], default="16:9")
    pt.add_argument("--out", required=True, help="Output PNG/JPG path.")
    pt.add_argument("--json", action="store_true")

    po = sub.add_parser("attach-outro", help="Append a rendered brand outro MP4 cleanly via FFmpeg.")
    po.add_argument("--video", required=True)
    po.add_argument("--outro", required=True)
    po.add_argument("--out", required=True)
    po.add_argument("--json", action="store_true")

    ps = sub.add_parser("stitch-clips", help="Losslessly stitch ordered AI or coded MP4 clips with optional external voiceover/BGM.")
    ps.add_argument("--clips", nargs="+", required=True, help="Ordered MP4 clip paths.")
    ps.add_argument("--voice", help="Optional normalized voiceover track (for silent AI clips).")
    ps.add_argument("--music", help="Optional faded background music bed.")
    ps.add_argument("--music-volume", type=float, default=0.14, help="BGM volume 0.12-0.16 (default 0.14).")
    ps.add_argument("--out", required=True)
    ps.add_argument("--json", action="store_true")

    pr = sub.add_parser("reframe-plan", help="Convert a 16:9 project_spec.json into a 9:16 Shorts adaptation plan.")
    pr.add_argument("--spec", required=True)
    pr.add_argument("--out", required=True)
    pr.add_argument("--json", action="store_true")

    args = ap.parse_args()
    if args.cmd == "render-thumbnail":
        return cmd_render_thumbnail(args)
    if args.cmd == "attach-outro":
        return cmd_attach_outro(args)
    if args.cmd == "stitch-clips":
        return cmd_stitch_clips(args)
    if args.cmd == "reframe-plan":
        return cmd_reframe_plan(args)
    return 2


if __name__ == "__main__":
    sys.exit(main())
