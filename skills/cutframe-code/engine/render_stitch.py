#!/usr/bin/env python3
"""
render_stitch.py — Storyboard Art-Director Validator, Chunk Planner & Lossless Stitcher (`cutframe`)

Subcommands:
  validate-spec  Validate project_spec.json against Cutframe's Art-Director rules:
                 - Zero consecutive duplicate layout_archetype values
                 - >= 60% visual metaphor coverage ("Show, Don't Box") & anti-generic metaphor guard
                 - <= 15 words per card copy line
                 - Monotonic start_s < end_s timestamps
                 - Choreography cadence & visual energy arc checks (when richness_level='rich' or beats supplied)
                 - Palette temperature rotation on videos > 120s
  plan           Plan ~90-95s render chunks for long videos (> 120s), snapping cleanly
                 to scene boundaries when --spec is provided.
  stitch         Losslessly concatenate chunk MP4s (-c:v copy) and mux one continuous
                 voiceover + ducked music mix (with audio limiter) so there are zero seams.
"""

import argparse
import json
import os
import re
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


GENERIC_METAPHOR_RE = re.compile(
    r"^\s*(?:text\s*box|plain\s*(?:card|text)|bullet\s*list|fade[\s-]*in\s*text|static\s*(?:slide|text|card)|simple\s*(?:card|text|box))\s*$",
    re.IGNORECASE,
)


def cmd_validate_spec(args):
    if not os.path.isfile(args.spec):
        print(f"[FAIL] Spec file not found: {args.spec}", file=sys.stderr)
        return 2
    try:
        with open(args.spec, "r", encoding="utf-8-sig") as fh:
            spec = json.load(fh)
    except Exception as exc:
        print(f"[FAIL] Invalid JSON in {args.spec}: {exc}", file=sys.stderr)
        return 2

    errors = []
    warnings = []
    scenes = spec.get("scenes") or []
    richness_level = str(spec.get("richness_level", "standard")).strip().lower()
    if not scenes:
        errors.append("scenes[] is empty.")

    prev_layout = None
    prev_end = -1.0
    metaphor_count = 0
    palette_temps = set()
    energy_levels = set()
    total_choreography_beats = 0

    for idx, sc in enumerate(scenes, 1):
        sid = sc.get("id", f"scene_{idx}")
        st = float(sc.get("start_s", -1))
        en = float(sc.get("end_s", -1))
        scene_dur = max(0.0, en - st)
        if st < 0 or en <= st:
            errors.append(f"{sid}: invalid timing start_s={st}, end_s={en}.")
        if prev_end >= 0 and st < prev_end - 0.05:
            errors.append(f"{sid}: overlaps previous scene end ({st}s < {prev_end}s).")
        prev_end = en

        layout = str(sc.get("layout_archetype", "")).strip().lower()
        if not layout:
            errors.append(f"{sid}: missing layout_archetype.")
        elif prev_layout and layout == prev_layout:
            errors.append(f"{sid}: consecutive duplicate layout_archetype '{layout}' violates Art-Director Rule #1.")
        prev_layout = layout

        metaphor_txt = str(sc.get("visual_metaphor", "")).strip()
        if sc.get("has_visual_metaphor", True) and metaphor_txt:
            if GENERIC_METAPHOR_RE.match(metaphor_txt):
                msg = f"{sid}: generic placeholder visual_metaphor '{metaphor_txt}' — replace with a concrete style-authentic visual action."
                if richness_level == "rich":
                    errors.append(msg)
                else:
                    warnings.append(msg)
            else:
                metaphor_count += 1

        pt = str(sc.get("palette_temp", "")).strip().lower()
        if pt:
            palette_temps.add(pt)

        el = str(sc.get("energy_level", "")).strip().lower()
        if el:
            energy_levels.add(el)

        beats = sc.get("choreography_beats")
        if beats is not None:
            total_choreography_beats += len(beats)
            for b_idx, beat in enumerate(beats, 1):
                at_s = float(beat.get("at_s", -1))
                if at_s < st - 0.05 or at_s > en + 0.05:
                    errors.append(f"{sid}: choreography_beats[{b_idx}] at_s={at_s} falls outside [{st}, {en}].")
            if scene_dur > 4.5:
                min_beats = max(2, int((scene_dur + 3.99) // 4.0))
                if len(beats) < min_beats:
                    msg = f"{sid}: {scene_dur:.1f}s scene has only {len(beats)} choreography_beats (need >= {min_beats} to prevent static slides)."
                    if richness_level == "rich":
                        errors.append(msg)
                    else:
                        warnings.append(msg)
        elif richness_level == "rich" and scene_dur > 4.5:
            errors.append(f"{sid}: richness_level='rich' requires choreography_beats[] on scenes > 4.5s ({scene_dur:.1f}s).")

        for line in sc.get("on_screen_copy") or []:
            wcount = len(re.findall(r"\S+", str(line)))
            if wcount > 15:
                warnings.append(f"{sid}: copy line has {wcount} words (>15 word card budget): '{str(line)[:50]}...'")

    total = max(1, len(scenes))
    metaphor_ratio = metaphor_count / total
    if scenes and metaphor_ratio < 0.60:
        errors.append(
            f"Visual metaphor ratio is {metaphor_ratio:.0%} ({metaphor_count}/{total}), "
            "below the >=60% 'Show, Don't Box' floor."
        )

    if len(scenes) >= 4 and (richness_level == "rich" or energy_levels) and len(energy_levels) < 2:
        warnings.append("Multi-scene video has flat energy_level variety (<2 levels); vary calm/build/peak/reset for natural pacing.")

    dur = float(spec.get("duration_s", prev_end if prev_end > 0 else 0))
    if dur > 120.0 and len(palette_temps) < 2:
        warnings.append("Video > 2 minutes has fewer than 2 palette_temp values; rotate temperatures across chapters.")

    result = {
        "ok": len(errors) == 0,
        "scenes": len(scenes),
        "duration_s": round(dur, 2),
        "richness_level": richness_level,
        "visual_metaphor_ratio": round(metaphor_ratio, 2),
        "choreography_beats_total": total_choreography_beats,
        "energy_levels": sorted(energy_levels),
        "palette_temps": sorted(palette_temps),
        "errors": errors,
        "warnings": warnings,
    }
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        status = "PASS" if result["ok"] else "FAIL"
        print(
            f"[{status}] validate-spec: {len(scenes)} scenes | richness={richness_level} | "
            f"metaphor={metaphor_ratio:.0%} | beats={total_choreography_beats} | errors={len(errors)} | warnings={len(warnings)}"
        )
        for e in errors:
            print(f"  [ERROR] {e}")
        for w in warnings:
            print(f"  [WARN]  {w}")
    return 0 if result["ok"] else 1


def cmd_plan(args):
    dur = args.duration
    scene_ends = []
    if args.spec:
        if not os.path.isfile(args.spec):
            print(f"[FAIL] Spec file not found: {args.spec}", file=sys.stderr)
            return 2
        with open(args.spec, "r", encoding="utf-8-sig") as fh:
            spec = json.load(fh)
        scenes = spec.get("scenes") or []
        scene_ends = sorted(float(s["end_s"]) for s in scenes if "end_s" in s)
        if dur is None:
            dur = float(spec.get("duration_s") or (scene_ends[-1] if scene_ends else 0))

    if dur is None or dur <= 0:
        print("[FAIL] Provide --duration > 0 or a valid --spec with duration_s.", file=sys.stderr)
        return 2

    target_chunk = max(30.0, min(120.0, args.chunk))
    if dur <= 120.0 and not args.force_chunks:
        chunks = [{"index": 1, "start_s": 0.0, "end_s": round(dur, 3), "duration_s": round(dur, 3)}]
        mode = "single-pass"
    else:
        chunks = []
        cursor = 0.0
        idx = 1
        while cursor < dur - 0.05:
            ideal_end = min(dur, cursor + target_chunk)
            chosen_end = ideal_end
            if scene_ends and ideal_end < dur:
                # Snap to nearest scene boundary within [cursor + 45s, cursor + target_chunk + 15s]
                cands = [t for t in scene_ends if (cursor + 45.0) <= t <= min(dur, cursor + target_chunk + 15.0)]
                if cands:
                    chosen_end = min(cands, key=lambda t: abs(t - ideal_end))
            chunks.append({
                "index": idx,
                "start_s": round(cursor, 3),
                "end_s": round(chosen_end, 3),
                "duration_s": round(chosen_end - cursor, 3),
            })
            cursor = chosen_end
            idx += 1
        mode = "chunked"

    payload = {"ok": True, "mode": mode, "duration_s": round(dur, 3), "chunk_count": len(chunks), "chunks": chunks}
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"[OK] Render plan ({mode}, {len(chunks)} chunk(s), total {dur:.2f}s):")
        for ch in chunks:
            print(f"  - chunk_{ch['index']:02d}: {ch['start_s']:.2f}s -> {ch['end_s']:.2f}s ({ch['duration_s']:.2f}s)")
    return 0


def cmd_stitch(args):
    ff = _ffmpeg_bin()
    if not ff:
        print("[FAIL] ffmpeg not found. Run: python -B engine/env_doctor.py --ensure", file=sys.stderr)
        return 3
    for ch in args.chunks:
        if not os.path.isfile(ch):
            print(f"[FAIL] Chunk file not found: {ch}", file=sys.stderr)
            return 2
    if args.voice and not os.path.isfile(args.voice):
        print(f"[FAIL] Voiceover audio not found: {args.voice}", file=sys.stderr)
        return 2
    if args.music and not os.path.isfile(args.music):
        print(f"[FAIL] Music audio not found: {args.music}", file=sys.stderr)
        return 2

    out_path = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="cutframe_stitch_") as tmpdir:
        concat_txt = os.path.join(tmpdir, "chunks.txt")
        with open(concat_txt, "w", encoding="utf-8") as fh:
            for ch in args.chunks:
                safe = os.path.abspath(ch).replace("\\", "/").replace("'", "'\\''")
                fh.write(f"file '{safe}'\n")

        cmd = [ff, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", concat_txt]
        if args.voice and args.music:
            vol = max(0.05, min(0.25, args.music_volume))
            cmd.extend([
                "-i", os.path.abspath(args.voice),
                "-i", os.path.abspath(args.music),
                "-filter_complex",
                f"[1:a]volume=1.0[v];[2:a]volume={vol:.3f}[m];[v][m]amix=inputs=2:duration=first:dropout_transition=2,alimiter=limit=0.95[aout]",
                "-map", "0:v:0",
                "-map", "[aout]",
                "-c:v", "copy",
                "-c:a", "aac",
                "-b:a", "192k",
                "-movflags", "+faststart",
                out_path,
            ])
        elif args.voice:
            cmd.extend([
                "-i", os.path.abspath(args.voice),
                "-map", "0:v:0",
                "-map", "1:a:0",
                "-c:v", "copy",
                "-c:a", "aac",
                "-b:a", "192k",
                "-movflags", "+faststart",
                out_path,
            ])
        else:
            cmd.extend(["-c", "copy", "-movflags", "+faststart", out_path])

        proc = subprocess.run(cmd, capture_output=True, text=True, shell=False)
        if proc.returncode != 0:
            print(f"[FAIL] FFmpeg stitch failed: {proc.stderr.strip()}", file=sys.stderr)
            return 1

    payload = {"ok": True, "chunks": len(args.chunks), "seamless_audio": bool(args.voice), "output": out_path}
    print(json.dumps(payload, indent=2) if args.json else f"[OK] Losslessly stitched {len(args.chunks)} chunk(s) -> {out_path}")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Cutframe Art-Director spec validator, chunk planner, and lossless stitcher.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    pv = sub.add_parser("validate-spec", help="Validate project_spec.json against Cutframe Art-Director rules.")
    pv.add_argument("--spec", required=True, help="Path to project_spec.json.")
    pv.add_argument("--json", action="store_true")

    pp = sub.add_parser("plan", help="Plan ~90-95s chunks for long renders (>2 min).")
    pp.add_argument("--duration", type=float, help="Total video duration in seconds.")
    pp.add_argument("--spec", help="Optional project_spec.json for scene-boundary snapping.")
    pp.add_argument("--chunk", type=float, default=90.0, help="Target seconds per chunk (default 90).")
    pp.add_argument("--force-chunks", action="store_true", help="Force chunking even under 120s.")
    pp.add_argument("--json", action="store_true")

    ps = sub.add_parser("stitch", help="Losslessly concat video chunks (-c:v copy) and mux seamless audio.")
    ps.add_argument("--chunks", nargs="+", required=True, help="Ordered chunk MP4 files.")
    ps.add_argument("--voice", help="Single continuous normalized voiceover track.")
    ps.add_argument("--music", help="Optional continuous faded background music bed.")
    ps.add_argument("--music-volume", type=float, default=0.14, help="BGM volume 0.12-0.16 (default 0.14).")
    ps.add_argument("--out", required=True, help="Final stitched MP4 output path.")
    ps.add_argument("--json", action="store_true")

    args = ap.parse_args()
    if args.cmd == "validate-spec":
        return cmd_validate_spec(args)
    if args.cmd == "plan":
        return cmd_plan(args)
    if args.cmd == "stitch":
        return cmd_stitch(args)
    return 2


if __name__ == "__main__":
    sys.exit(main())
