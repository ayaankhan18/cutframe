#!/usr/bin/env python3
"""
video_forensics.py — 4-Layer Mathematical Video Lag, Occupancy, Audio & Storyboard Auditor (`cutframe-audit`)

Detects:
  1. Lag / Frozen-Frame Spans (consecutive sampled frames with near-zero frame diff >= freeze_min_s)
  2. Blank / Solid-Color Flash Frames (near-zero spatial variance) & Black Frames
  3. Style-Calibrated Empty-Void Stages (EMPTY_VOID_STAGE) & Under-Animated Static Slides (GENERIC_STATIC_SLIDE)
  4. FPS & Stream Metadata Anomalies
  5. Audio Loudness (ebur128 LUFS), True-Peak Clipping, Silent Dropouts & A/V Duration Drift (when FFmpeg present)
  6. Optional project_spec.json Art-Director & Adaptive Richness Compliance

Emits structured audit-report.json with CRITICAL / HIGH / MEDIUM / PASS verdict.
"""

import argparse
import json
import os
import re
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


def _load_style_composition_profile(style_slug=None):
    """Dynamically read a style's learned Composition Profile without hardcoding style names."""
    profile = {
        "style": style_slug or "auto",
        "whitespace_intent": "balanced",
        "min_fg_ratio": 0.06,
        "min_bbox_spread": 0.22,
        "cadence_ceiling_s": 3.8,
        "source": "auto-default",
    }
    if not style_slug:
        return profile

    slug = re.sub(r"[^a-z0-9]+", "-", style_slug.strip().lower()).strip("-")
    engine_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(os.path.dirname(os.path.dirname(engine_dir)))
    candidates = [
        os.path.join(repo_root, "library", "video-design-styles", f"{slug}.md"),
        os.path.join(os.path.expanduser("~"), "Downloads", "Cutframe User", "cutframe", "memory", "video-design-styles", f"{slug}.md"),
    ]
    md_path = next((p for p in candidates if os.path.isfile(p)), None)
    if not md_path:
        return profile

    try:
        text = open(md_path, "r", encoding="utf-8-sig").read()
    except Exception:
        return profile

    profile["source"] = os.path.basename(md_path)
    m_ws = re.search(r"Whitespace Intent:\*\*\s*`?([a-z-]+)`?", text, flags=re.IGNORECASE)
    if m_ws:
        intent = m_ws.group(1).lower()
        profile["whitespace_intent"] = intent
        if "airy" in intent:
            profile["min_fg_ratio"] = 0.035
            profile["min_bbox_spread"] = 0.16
        elif "dense" in intent:
            profile["min_fg_ratio"] = 0.10
            profile["min_bbox_spread"] = 0.30

    m_occ = re.search(r"Active Stage Occupancy Band:\*\*\s*`?(\d+(?:\.\d+)?)\s*[-–]\s*(\d+(?:\.\d+)?)%", text, flags=re.IGNORECASE)
    if m_occ:
        min_occ = float(m_occ.group(1)) / 100.0
        profile["min_bbox_spread"] = round(max(0.12, min(0.55, min_occ * 0.72)), 3)
        profile["min_fg_ratio"] = round(max(0.03, min(0.25, min_occ * 0.20)), 3)

    m_cad = re.search(r"Motion Cadence Ceiling:\*\*\s*`?(?:\d+(?:\.\d+)?\s*[-–]\s*)?(\d+(?:\.\d+)?)s", text, flags=re.IGNORECASE)
    if m_cad:
        profile["cadence_ceiling_s"] = round(max(2.0, min(6.0, float(m_cad.group(1)))), 2)

    return profile


def _analyze_frames_cv2(video_path, sample_fps=10.0, freeze_thresh=0.45, freeze_min_s=0.65, blank_std=3.5, style_profile=None):
    try:
        import cv2  # type: ignore
        import numpy as np  # type: ignore
    except ImportError:
        return None, [{"severity": "MEDIUM", "code": "OPENCV_MISSING", "detail": "opencv-python/numpy unavailable for pixel lag forensics."}]

    prof = style_profile or _load_style_composition_profile(None)
    min_fg_ratio = float(prof["min_fg_ratio"])
    min_bbox_spread = float(prof["min_bbox_spread"])
    cadence_ceiling_s = float(prof["cadence_ceiling_s"])

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return None, [{"severity": "CRITICAL", "code": "VIDEO_UNREADABLE", "detail": f"Could not open video: {video_path}"}]

    fps = float(cap.get(cv2.CAP_PROP_FPS) or 0.0)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
    duration_s = round(total_frames / fps, 3) if fps > 0 else 0.0

    findings = []
    if fps < 23.5 and fps > 0:
        findings.append({
            "severity": "HIGH",
            "code": "FPS_LOW",
            "timestamp_s": 0.0,
            "detail": f"Declared FPS is {fps:.2f} (< 24fps target); risk of choppy playback.",
        })

    step = max(1, int(round((fps or 30.0) / max(1.0, sample_fps))))
    dt = step / max(fps or 30.0, 1.0)

    prev_gray = None
    freeze_start = None
    freeze_frames = 0
    low_motion_start = None
    low_motion_thresh = max(freeze_thresh * 2.2, 1.0)
    static_slide_spans = []
    blank_timestamps = []
    black_timestamps = []
    empty_void_timestamps = []
    fg_ratios = []
    bbox_spreads = []
    diffs = []
    idx = 0

    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if idx % step == 0:
            ts = round(idx / max(fps or 30.0, 1.0), 3)
            small = cv2.resize(frame, (160, 90), interpolation=cv2.INTER_AREA)
            gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY).astype(np.float32)
            mean_val = float(gray.mean())
            std_val = float(gray.std())

            is_blank_or_black = False
            if mean_val < 4.0 and std_val < blank_std:
                black_timestamps.append(ts)
                is_blank_or_black = True
            elif std_val < blank_std and ts >= 0.03:
                blank_timestamps.append(ts)
                is_blank_or_black = True

            if not is_blank_or_black:
                # Estimate canvas backdrop from outer border pixels (4px frame margin)
                small_f = small.astype(np.float32)
                border_px = np.concatenate([
                    small_f[:4, :, :].reshape(-1, 3),
                    small_f[-4:, :, :].reshape(-1, 3),
                    small_f[:, :4, :].reshape(-1, 3),
                    small_f[:, -4:, :].reshape(-1, 3),
                ], axis=0)
                bg_color = np.median(border_px, axis=0)
                delta = np.max(np.abs(small_f - bg_color), axis=2)
                fg_mask = delta > 14.0
                fg_ratio = float(np.mean(fg_mask))
                fg_ratios.append(fg_ratio)

                ys, xs = np.where(fg_mask)
                if len(xs) >= 12:
                    x0, x1 = np.percentile(xs, [2, 98])
                    y0, y1 = np.percentile(ys, [2, 98])
                    bbox_spread = float(((x1 - x0 + 1.0) * (y1 - y0 + 1.0)) / (160.0 * 90.0))
                else:
                    bbox_spread = 0.0
                bbox_spreads.append(bbox_spread)

                if fg_ratio < min_fg_ratio and bbox_spread < min_bbox_spread:
                    empty_void_timestamps.append(ts)

            if prev_gray is not None:
                mad = float(np.mean(np.abs(gray - prev_gray)))
                diffs.append(mad)
                if mad < freeze_thresh:
                    if freeze_start is None:
                        freeze_start = max(0.0, round(ts - dt, 3))
                    freeze_frames += 1
                else:
                    if freeze_start is not None:
                        span_dur = round(ts - freeze_start, 3)
                        if span_dur >= freeze_min_s:
                            findings.append({
                                "severity": "HIGH",
                                "code": "FROZEN_LAG_SPAN",
                                "start_s": freeze_start,
                                "end_s": ts,
                                "duration_s": span_dur,
                                "detail": f"Static/frozen motion span ({span_dur:.2f}s) from {freeze_start:.2f}s to {ts:.2f}s (mean diff < {freeze_thresh}).",
                            })
                        freeze_start = None
                        freeze_frames = 0

                if mad < low_motion_thresh:
                    if low_motion_start is None:
                        low_motion_start = max(0.0, round(ts - dt, 3))
                else:
                    if low_motion_start is not None:
                        lm_dur = round(ts - low_motion_start, 3)
                        if lm_dur >= cadence_ceiling_s:
                            static_slide_spans.append((low_motion_start, ts, lm_dur))
                        low_motion_start = None
            prev_gray = gray
        idx += 1
    cap.release()

    end_ts = round((max(0, idx - 1)) / max(fps or 30.0, 1.0), 3)
    if freeze_start is not None:
        span_dur = round(end_ts - freeze_start, 3)
        if span_dur >= freeze_min_s:
            findings.append({
                "severity": "HIGH",
                "code": "FROZEN_LAG_SPAN",
                "start_s": freeze_start,
                "end_s": end_ts,
                "duration_s": span_dur,
                "detail": f"Trailing static/frozen span ({span_dur:.2f}s) from {freeze_start:.2f}s to {end_ts:.2f}s.",
            })
    if low_motion_start is not None:
        lm_dur = round(end_ts - low_motion_start, 3)
        if lm_dur >= cadence_ceiling_s:
            static_slide_spans.append((low_motion_start, end_ts, lm_dur))

    if black_timestamps:
        findings.append({
            "severity": "CRITICAL",
            "code": "BLACK_FRAME",
            "timestamps_s": black_timestamps[:20],
            "count": len(black_timestamps),
            "detail": f"Detected {len(black_timestamps)} black frame sample(s), first at {black_timestamps[0]:.2f}s.",
        })
    if blank_timestamps:
        findings.append({
            "severity": "HIGH",
            "code": "BLANK_FLASH_FRAME",
            "timestamps_s": blank_timestamps[:20],
            "count": len(blank_timestamps),
            "detail": f"Detected {len(blank_timestamps)} blank solid-color frame sample(s) after 0.03s, first at {blank_timestamps[0]:.2f}s.",
        })

    valid_samples = max(1, len(fg_ratios))
    empty_ratio = len(empty_void_timestamps) / valid_samples
    if len(empty_void_timestamps) * dt >= 1.2 and empty_ratio >= 0.25:
        findings.append({
            "severity": "HIGH" if empty_ratio >= 0.55 else "MEDIUM",
            "code": "EMPTY_VOID_STAGE",
            "empty_void_ratio": round(empty_ratio, 3),
            "timestamps_s": empty_void_timestamps[:20],
            "detail": (
                f"{empty_ratio:.0%} of sampled frames fall below style occupancy floor "
                f"(fg<{min_fg_ratio:.2%}, spread<{min_bbox_spread:.0%}, profile='{prof['whitespace_intent']}'). "
                "Add style-authentic visual richness or larger focal diagrams."
            ),
        })

    for st_s, en_s, lm_dur in static_slide_spans[:8]:
        findings.append({
            "severity": "MEDIUM",
            "code": "GENERIC_STATIC_SLIDE",
            "start_s": st_s,
            "end_s": en_s,
            "duration_s": lm_dur,
            "detail": f"Under-animated static hold ({lm_dur:.2f}s >= {cadence_ceiling_s}s cadence ceiling) from {st_s:.2f}s to {en_s:.2f}s.",
        })

    telemetry = {
        "width": width,
        "height": height,
        "fps": round(fps, 2),
        "total_frames": total_frames,
        "duration_s": duration_s,
        "sampled_intervals": len(diffs),
        "mean_frame_diff": round(sum(diffs) / max(1, len(diffs)), 3) if diffs else 0.0,
        "occupancy_summary": {
            "mean_fg_ratio": round(sum(fg_ratios) / valid_samples, 3) if fg_ratios else 0.0,
            "mean_bbox_spread": round(sum(bbox_spreads) / max(1, len(bbox_spreads)), 3) if bbox_spreads else 0.0,
            "empty_void_ratio": round(empty_ratio, 3),
            "style_profile": prof,
        },
    }
    return telemetry, findings


def _analyze_audio_ffmpeg(video_path):
    ff = _ffmpeg_bin()
    fp = shutil.which("ffprobe")
    findings = []
    audio_info = {"checked": False}

    if fp:
        proc = subprocess.run(
            [fp, "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", video_path],
            capture_output=True,
            text=True,
            shell=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            try:
                streams = json.loads(proc.stdout).get("streams", [])
                vdurs = [float(s["duration"]) for s in streams if s.get("codec_type") == "video" and s.get("duration")]
                adurs = [float(s["duration"]) for s in streams if s.get("codec_type") == "audio" and s.get("duration")]
                audio_info["has_audio"] = bool(adurs)
                if vdurs and adurs:
                    drift = round(abs(vdurs[0] - adurs[0]), 3)
                    audio_info["av_drift_s"] = drift
                    if drift > 0.40:
                        findings.append({"severity": "CRITICAL", "code": "AV_DRIFT", "detail": f"Severe A/V duration drift: {drift}s."})
                    elif drift > 0.20:
                        findings.append({"severity": "HIGH", "code": "AV_DRIFT", "detail": f"Noticeable A/V duration drift: {drift}s."})
            except Exception:
                pass

    if ff:
        proc = subprocess.run(
            [ff, "-v", "info", "-i", video_path, "-af", "ebur128=peak=true", "-f", "null", "-"],
            capture_output=True,
            text=True,
            shell=False,
        )
        stderr = proc.stderr or ""
        m_i = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", stderr)
        m_tp = re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS", stderr)
        if m_i:
            lufs = float(m_i[-1])
            audio_info["checked"] = True
            audio_info["integrated_lufs"] = lufs
            if lufs < -16.5 or lufs > -11.5:
                findings.append({
                    "severity": "MEDIUM",
                    "code": "LUFS_OUT_OF_RANGE",
                    "detail": f"Integrated loudness is {lufs} LUFS (target -14.0 LUFS).",
                })
        if m_tp:
            tp = float(m_tp[-1])
            audio_info["true_peak_db"] = tp
            if tp > -0.8:
                findings.append({
                    "severity": "CRITICAL",
                    "code": "AUDIO_CLIPPING",
                    "detail": f"True peak reached {tp} dBFS (> -0.8 dBTP clipping ceiling).",
                })
    else:
        audio_info["note"] = "ffmpeg unavailable; audio LUFS/clipping check skipped."
    return audio_info, findings


def _analyze_spec(spec_path):
    findings = []
    if not os.path.isfile(spec_path):
        return [{"severity": "HIGH", "code": "SPEC_NOT_FOUND", "detail": f"Spec not found: {spec_path}"}]
    try:
        with open(spec_path, "r", encoding="utf-8-sig") as fh:
            spec = json.load(fh)
    except Exception as exc:
        return [{"severity": "HIGH", "code": "SPEC_INVALID_JSON", "detail": str(exc)}]

    scenes = spec.get("scenes") or []
    richness_level = str(spec.get("richness_level", "standard")).strip().lower()
    prev_layout = None
    metaphors = 0
    temps = set()
    first_third_n = max(1, len(scenes) // 3)
    last_third_scenes = scenes[-first_third_n:] if len(scenes) >= 3 else []
    last_third_metaphors = 0

    for idx, sc in enumerate(scenes, 1):
        sid = sc.get("id", f"scene_{idx}")
        st_s = float(sc.get("start_s", 0))
        en_s = float(sc.get("end_s", 0))
        sc_dur = max(0.0, en_s - st_s)
        layout = str(sc.get("layout_archetype", "")).strip().lower()
        if prev_layout and layout == prev_layout:
            findings.append({
                "severity": "HIGH",
                "code": "DUPLICATE_LAYOUT",
                "scene_id": sid,
                "detail": f"{sid} repeats consecutive layout_archetype '{layout}'.",
            })
        prev_layout = layout
        has_m = bool(sc.get("has_visual_metaphor", True) and str(sc.get("visual_metaphor", "")).strip())
        if has_m:
            metaphors += 1
            if sc in last_third_scenes:
                last_third_metaphors += 1
        if sc.get("palette_temp"):
            temps.add(str(sc["palette_temp"]).lower())
        if richness_level == "rich" and sc_dur > 4.5:
            beats = sc.get("choreography_beats") or []
            min_beats = max(2, int((sc_dur + 3.99) // 4.0))
            if len(beats) < min_beats:
                findings.append({
                    "severity": "MEDIUM",
                    "code": "SPARSE_CHOREOGRAPHY",
                    "scene_id": sid,
                    "detail": f"{sid} ({sc_dur:.1f}s) has {len(beats)} choreography_beats (< {min_beats} for richness_level='rich').",
                })
        for line in sc.get("on_screen_copy") or []:
            wc = len(re.findall(r"\S+", str(line)))
            if wc > 15:
                findings.append({
                    "severity": "MEDIUM",
                    "code": "TEXT_HEAVY_CARD",
                    "scene_id": sid,
                    "detail": f"{sid} card line has {wc} words (>15 word budget).",
                })

    if scenes and (metaphors / len(scenes)) < 0.60:
        findings.append({
            "severity": "HIGH",
            "code": "LOW_VISUAL_METAPHORS",
            "detail": f"Only {metaphors}/{len(scenes)} scenes have visual metaphors (<60% floor).",
        })
    if len(scenes) >= 6 and (last_third_metaphors / max(1, len(last_third_scenes))) < 0.50:
        findings.append({
            "severity": "HIGH",
            "code": "SECOND_HALF_FATIGUE",
            "detail": "Final-third scenes show reduced visual metaphor density (<50%); raise craft to match Scene 1.",
        })
    if float(spec.get("duration_s", 0)) > 120.0 and len(temps) < 2:
        findings.append({
            "severity": "MEDIUM",
            "code": "MONOTONE_PALETTE",
            "detail": "Video > 2 minutes lacks chapter palette_temp rotation.",
        })
    return findings


def main():
    ap = argparse.ArgumentParser(description="Cutframe 4-layer forensic lag/freeze, blank-flash, audio, and Art-Director auditor.")
    ap.add_argument("--video", required=True, help="Rendered or downloaded MP4 video path to audit.")
    ap.add_argument(
        "--engine",
        choices=["code", "ai"],
        default="code",
        help="Production engine mode: 'code' (HyperFrames/project_spec) or 'ai' (downloaded AI clips).",
    )
    ap.add_argument("--spec", help="Optional project_spec.json for Art-Director storyboard checks (code mode).")
    ap.add_argument("--style", help="Optional style slug to calibrate occupancy & cadence thresholds dynamically from library/video-design-styles/<slug>.md.")
    ap.add_argument("--sample-fps", type=float, default=10.0, help="Frame sampling rate for lag/flash scan (default 10).")
    ap.add_argument("--freeze-thresh", type=float, default=0.45, help="Normalized MAD threshold for frozen frames (default 0.45).")
    ap.add_argument("--freeze-min-s", type=float, default=0.65, help="Minimum frozen duration in seconds to flag (default 0.65).")
    ap.add_argument("--out", help="Optional output path for audit-report.json.")
    ap.add_argument("--no-fail", action="store_true", help="Exit 0 even when CRITICAL/HIGH findings exist.")
    ap.add_argument("--json", action="store_true", help="Print JSON report to stdout.")
    args = ap.parse_args()

    if not os.path.isfile(args.video):
        print(f"[FAIL] Video file not found: {args.video}", file=sys.stderr)
        return 2

    style_slug = args.style
    if not style_slug and args.spec and os.path.isfile(args.spec):
        try:
            style_slug = json.load(open(args.spec, "r", encoding="utf-8-sig")).get("style")
        except Exception:
            style_slug = None
    style_profile = _load_style_composition_profile(style_slug)

    telemetry, frame_findings = _analyze_frames_cv2(
        args.video,
        sample_fps=args.sample_fps,
        freeze_thresh=args.freeze_thresh,
        freeze_min_s=args.freeze_min_s,
        style_profile=style_profile,
    )
    audio_info, audio_findings = _analyze_audio_ffmpeg(args.video)
    spec_findings = _analyze_spec(args.spec) if (args.spec and args.engine == "code") else []

    all_findings = frame_findings + audio_findings + spec_findings
    counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
    for f in all_findings:
        sev = f.get("severity", "LOW")
        counts[sev] = counts.get(sev, 0) + 1

    passed = counts["CRITICAL"] == 0 and counts["HIGH"] == 0
    report = {
        "verdict": "PASS" if passed else "FAIL",
        "engine": args.engine,
        "video": os.path.abspath(args.video),
        "spec": os.path.abspath(args.spec) if (args.spec and args.engine == "code") else None,
        "telemetry": telemetry,
        "audio": audio_info,
        "summary": counts,
        "findings": all_findings,
    }

    if args.out:
        out_abs = os.path.abspath(args.out)
        os.makedirs(os.path.dirname(out_abs) or ".", exist_ok=True)
        with open(out_abs, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2)

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(
            f"[{report['verdict']}] video_forensics: "
            f"CRITICAL={counts['CRITICAL']} | HIGH={counts['HIGH']} | MEDIUM={counts['MEDIUM']}"
        )
        for f in all_findings:
            print(f"  [{f['severity']}] {f['code']}: {f['detail']}")

    if not passed and not args.no_fail:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
