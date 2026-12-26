#!/usr/bin/env python3
"""
frame_qa.py — 2-Pass Frame QA & Reference-Video Style Frame Extractor (`cutframe`)

Supports FFmpeg/FFprobe (primary) with automatic OpenCV (cv2) + Pillow fallback.

Subcommands:
  pass1        Extract 1 mid-hold frame per scene into a timestamp-labeled QA contact sheet.
  pass2        Extract rapid consecutive frames (0.10-0.15s) across transitions/peak 3D motion.
  extract-ref  Extract 16-frame overview sheet, 0.15s motion strip, and telemetry/palette JSON
               from any reference video for style training.
"""

import argparse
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


def _ffmpeg_bin():
    ff = shutil.which("ffmpeg")
    if ff:
        return ff
    try:
        import imageio_ffmpeg  # type: ignore

        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return None


def _probe_video(video_path):
    fp = shutil.which("ffprobe")
    if fp:
        proc = subprocess.run(
            [
                fp,
                "-v",
                "error",
                "-show_entries",
                "format=duration:stream=codec_type,width,height,r_frame_rate",
                "-of",
                "json",
                video_path,
            ],
            capture_output=True,
            text=True,
            shell=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            try:
                data = json.loads(proc.stdout)
                vstreams = [s for s in data.get("streams", []) if s.get("codec_type") == "video"]
                dur = float(data.get("format", {}).get("duration", 0) or 0)
                if vstreams and dur > 0:
                    rate_raw = str(vstreams[0].get("r_frame_rate", "30/1"))
                    if "/" in rate_raw:
                        num, den = rate_raw.split("/", 1)
                        fps = float(num) / max(float(den), 1.0)
                    else:
                        fps = float(rate_raw)
                    return {
                        "width": int(vstreams[0].get("width", 0)),
                        "height": int(vstreams[0].get("height", 0)),
                        "fps": round(fps, 2),
                        "duration_s": round(dur, 3),
                        "has_audio": any(s.get("codec_type") == "audio" for s in data.get("streams", [])),
                        "probe_backend": "ffprobe",
                    }
            except Exception:
                pass

    try:
        import cv2  # type: ignore

        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            return None
        fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
        w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
        h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
        cap.release()
        if total <= 0 or w <= 0 or h <= 0:
            return None
        return {
            "width": w,
            "height": h,
            "fps": round(float(fps), 2),
            "duration_s": round(total / max(float(fps), 1.0), 3),
            "has_audio": None,
            "probe_backend": "opencv",
        }
    except Exception:
        return None


def _extract_pil_frames(video_path, timestamps):
    """Extract (timestamp, PIL.Image) pairs using FFmpeg primary or OpenCV fallback."""
    try:
        from PIL import Image  # type: ignore
    except ImportError:
        raise RuntimeError("Pillow (PIL) is required to build contact sheets. Run: pip install Pillow")

    ff = _ffmpeg_bin()
    frames = []
    if ff:
        with tempfile.TemporaryDirectory(prefix="cutframe_qa_") as tmpdir:
            for idx, ts in enumerate(timestamps):
                img_path = os.path.join(tmpdir, f"f_{idx:03d}.png")
                subprocess.run(
                    [ff, "-v", "error", "-y", "-ss", f"{ts:.3f}", "-i", video_path, "-frames:v", "1", img_path],
                    capture_output=True,
                    shell=False,
                )
                if os.path.isfile(img_path):
                    with Image.open(img_path) as im:
                        frames.append((ts, im.convert("RGB").copy()))
        if frames:
            return "ffmpeg", frames

    try:
        import cv2  # type: ignore
    except ImportError:
        raise RuntimeError(
            "Neither ffmpeg nor opencv-python (cv2) is available for frame extraction. "
            "Run: python -B engine/env_doctor.py --ensure"
        )

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise RuntimeError(f"Could not open video file: {video_path}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    for ts in timestamps:
        fno = min(max(0, int(round(ts * fps))), max(0, total - 1))
        cap.set(cv2.CAP_PROP_POS_FRAMES, fno)
        ok, bgr = cap.read()
        if ok:
            rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
            frames.append((ts, Image.fromarray(rgb)))
    cap.release()
    return "opencv", frames


def _build_contact_sheet(frames, out_path, cols=4, cell_width=270, quality=88):
    from PIL import Image, ImageDraw  # type: ignore

    if not frames:
        raise RuntimeError("No frames were extracted to build a contact sheet.")
    first = frames[0][1]
    cell_h = max(120, int(cell_width * (first.height / max(first.width, 1))))
    label_h = 24
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell_width, rows * (cell_h + label_h)), (18, 20, 24))
    draw = ImageDraw.Draw(sheet)

    for idx, (ts, im) in enumerate(frames):
        r, c = divmod(idx, cols)
        x = c * cell_width
        y = r * (cell_h + label_h)
        thumb = im.resize((cell_width, cell_h), Image.Resampling.LANCZOS)
        sheet.paste(thumb, (x, y + label_h))
        draw.text((x + 6, y + 5), f"#{idx + 1:02d}  t={ts:.2f}s", fill=(235, 240, 245))

    out_abs = os.path.abspath(out_path)
    os.makedirs(os.path.dirname(out_abs) or ".", exist_ok=True)
    if out_abs.lower().endswith((".jpg", ".jpeg")):
        sheet.save(out_abs, format="JPEG", quality=quality, optimize=True)
    else:
        sheet.save(out_abs)
    return out_abs


def _sample_palette(frames, top=8):
    from PIL import Image  # type: ignore

    counts = {}
    sample_indices = [i for i in range(0, len(frames), max(1, len(frames) // 6))]
    for idx in sample_indices:
        im = frames[idx][1].copy()
        im.thumbnail((140, 140))
        q = im.quantize(colors=6, method=Image.Quantize.MEDIANCUT)
        pal = q.getpalette()
        total = max(1, im.size[0] * im.size[1])
        for n, cidx in q.getcolors() or []:
            rgb = (pal[cidx * 3], pal[cidx * 3 + 1], pal[cidx * 3 + 2])
            bucket = tuple((c // 16) * 16 + 8 for c in rgb)
            counts[bucket] = counts.get(bucket, 0.0) + (n / total)
    tot = sum(counts.values()) or 1.0
    return [
        {"hex": f"#{k[0]:02X}{k[1]:02X}{k[2]:02X}", "share_percent": round(100.0 * v / tot, 1)}
        for k, v in sorted(counts.items(), key=lambda kv: -kv[1])[:top]
    ]


def cmd_pass1(args):
    if not os.path.isfile(args.video):
        print(f"[FAIL] Video not found: {args.video}", file=sys.stderr)
        return 2
    info = _probe_video(args.video)
    if not info:
        print(f"[FAIL] Could not read video metadata: {args.video}", file=sys.stderr)
        return 2

    dur = info["duration_s"]
    if args.scenes:
        try:
            timestamps = [max(0.0, min(dur - 0.05, float(x.strip()))) for x in args.scenes.split(",") if x.strip()]
        except ValueError:
            print("[FAIL] --scenes must be a comma-separated list of seconds (e.g. '1.5,5.2,9.8').", file=sys.stderr)
            return 2
    else:
        n = max(1, min(36, args.count))
        timestamps = [round(dur * (i + 0.5) / n, 3) for i in range(n)]

    try:
        backend, frames = _extract_pil_frames(args.video, timestamps)
        out = _build_contact_sheet(frames, args.out, cols=args.cols, cell_width=args.cell_width)
    except Exception as exc:
        print(f"[FAIL] Pass 1 QA failed: {exc}", file=sys.stderr)
        return 3

    payload = {"ok": True, "pass": 1, "backend": backend, "frames": len(frames), "timestamps": timestamps, "sheet": out}
    print(json.dumps(payload, indent=2) if args.json else f"[OK] Pass 1 overview ({len(frames)} frames, {backend}) -> {out}")
    return 0


def cmd_pass2(args):
    if not os.path.isfile(args.video):
        print(f"[FAIL] Video not found: {args.video}", file=sys.stderr)
        return 2
    info = _probe_video(args.video)
    if not info:
        print(f"[FAIL] Could not read video metadata: {args.video}", file=sys.stderr)
        return 2

    dur = info["duration_s"]
    step = max(0.05, min(0.5, args.step))
    timestamps = []
    if args.windows:
        for chunk in args.windows.split(","):
            if ":" not in chunk:
                print("[FAIL] --windows must use start:end pairs (e.g. '3.6:4.4,7.8:8.6').", file=sys.stderr)
                return 2
            a_str, b_str = chunk.split(":", 1)
            try:
                t = max(0.0, float(a_str.strip()))
                end = min(dur - 0.03, float(b_str.strip()))
            except ValueError:
                print(f"[FAIL] Invalid window range: {chunk}", file=sys.stderr)
                return 2
            while t <= end and len(timestamps) < 48:
                timestamps.append(round(t, 3))
                t += step
    else:
        # Default rapid check around first transition & mid-point
        center = min(max(0.5, dur * 0.25), max(0.5, dur - 1.5))
        t = max(0.0, center - 0.4)
        while t <= min(dur - 0.03, center + 1.0) and len(timestamps) < 16:
            timestamps.append(round(t, 3))
            t += step

    try:
        backend, frames = _extract_pil_frames(args.video, timestamps)
        out = _build_contact_sheet(frames, args.out, cols=args.cols, cell_width=args.cell_width)
    except Exception as exc:
        print(f"[FAIL] Pass 2 QA failed: {exc}", file=sys.stderr)
        return 3

    payload = {"ok": True, "pass": 2, "backend": backend, "step_s": step, "frames": len(frames), "sheet": out}
    print(json.dumps(payload, indent=2) if args.json else f"[OK] Pass 2 motion QA ({len(frames)} frames @ {step}s, {backend}) -> {out}")
    return 0


def cmd_extract_ref(args):
    if not os.path.isfile(args.video):
        print(f"[FAIL] Reference video not found: {args.video}", file=sys.stderr)
        return 2
    info = _probe_video(args.video)
    if not info:
        print(f"[FAIL] Could not read video metadata: {args.video}", file=sys.stderr)
        return 2

    out_dir = os.path.abspath(args.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    dur = info["duration_s"]
    n = max(4, min(32, args.count))
    overview_ts = [round(dur * (0.02 + 0.96 * i / max(n - 1, 1)), 3) for i in range(n)]

    # 12 rapid consecutive frames around 25% into the video to observe transitions & 3D easing
    m_step = max(0.08, min(0.35, args.motion_step))
    m_start = max(0.1, min(dur * 0.22, max(0.1, dur - (12 * m_step))))
    motion_ts = [round(min(dur - 0.03, m_start + i * m_step), 3) for i in range(12)]

    try:
        backend, ov_frames = _extract_pil_frames(args.video, overview_ts)
        ov_path = _build_contact_sheet(ov_frames, os.path.join(out_dir, "overview_sheet.jpg"), cols=4, cell_width=270)
        _, mo_frames = _extract_pil_frames(args.video, motion_ts)
        mo_path = _build_contact_sheet(mo_frames, os.path.join(out_dir, "motion_strip.jpg"), cols=4, cell_width=270)
        palette = _sample_palette(ov_frames)
    except Exception as exc:
        print(f"[FAIL] Reference extraction failed: {exc}", file=sys.stderr)
        return 3

    w, h = info["width"], info["height"]
    ratio = "9:16" if h > w else ("16:9" if w > h else "1:1")
    telemetry = {
        "video": os.path.basename(args.video),
        **info,
        "aspect_class": ratio,
        "extract_backend": backend,
        "overview_sheet": ov_path,
        "motion_strip": mo_path,
        "overview_timestamps": overview_ts,
        "motion_timestamps": motion_ts,
        "palette_approx": palette,
        "note": "Palette hex values are sampled from compressed frames and are approximate. Audio is not analyzed.",
    }
    tel_path = os.path.join(out_dir, "telemetry.json")
    with open(tel_path, "w", encoding="utf-8") as fh:
        json.dump(telemetry, fh, indent=2)

    if args.json:
        print(json.dumps(telemetry, indent=2))
    else:
        print(f"[OK] Extracted ref pack ({w}x{h}, {dur}s, {backend}) -> {out_dir}")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Cutframe 2-pass frame QA and reference-video style extractor.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("pass1", help="QA Pass 1: 1 mid-hold frame per scene contact sheet.")
    p1.add_argument("--video", required=True, help="Rendered video file.")
    p1.add_argument("--scenes", help="Comma-separated mid-hold timestamps in seconds.")
    p1.add_argument("--count", type=int, default=9, help="Fallback frame count when --scenes is omitted.")
    p1.add_argument("--cols", type=int, default=3, help="Grid columns (default 3).")
    p1.add_argument("--cell-width", type=int, default=300, help="Tile width in px (default 300).")
    p1.add_argument("--out", required=True, help="Output contact sheet path (.png or .jpg).")
    p1.add_argument("--json", action="store_true", help="Emit JSON summary.")

    p2 = sub.add_parser("pass2", help="QA Pass 2: rapid consecutive frames across transitions and 3D motion.")
    p2.add_argument("--video", required=True, help="Rendered video file.")
    p2.add_argument("--windows", help="Comma-separated start:end windows in seconds (e.g. '3.6:4.4,7.8:8.6').")
    p2.add_argument("--step", type=float, default=0.12, help="Interval in seconds between frames (default 0.12).")
    p2.add_argument("--cols", type=int, default=4, help="Grid columns (default 4).")
    p2.add_argument("--cell-width", type=int, default=270, help="Tile width in px (default 270).")
    p2.add_argument("--out", required=True, help="Output motion contact sheet path (.png or .jpg).")
    p2.add_argument("--json", action="store_true", help="Emit JSON summary.")

    pr = sub.add_parser("extract-ref", help="Extract overview sheet, motion strip & telemetry from a reference video.")
    pr.add_argument("--video", required=True, help="Reference video path (.mp4/.mov/.webm).")
    pr.add_argument("--out-dir", required=True, help="Directory for overview_sheet.jpg, motion_strip.jpg, telemetry.json.")
    pr.add_argument("--count", type=int, default=16, help="Overview frame count (default 16).")
    pr.add_argument("--motion-step", type=float, default=0.15, help="Motion strip step in seconds (default 0.15).")
    pr.add_argument("--json", action="store_true", help="Emit JSON telemetry.")

    args = ap.parse_args()
    if args.cmd == "pass1":
        return cmd_pass1(args)
    if args.cmd == "pass2":
        return cmd_pass2(args)
    if args.cmd == "extract-ref":
        return cmd_extract_ref(args)
    return 2


if __name__ == "__main__":
    sys.exit(main())
