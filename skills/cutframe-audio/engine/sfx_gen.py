#!/usr/bin/env python3
"""
sfx_gen.py — Pure-Stdlib Procedural UI Micro-SFX Generator (`cutframe-audio`)

Generates clean, 100% royalty-free 48kHz 16-bit mono WAV micro-SFX cues for
deterministic HTML/CSS/GSAP motion beats (pop, click, whoosh, chime, tick).
Zero external dependencies and zero copyrighted third-party audio assets.
"""

import argparse
import json
import math
import os
import random
import struct
import sys
import wave

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

SR = 48000


def _synth_samples(kind, duration_s=None):
    rng = random.Random(42)
    samples = []
    if kind == "pop":
        dur = duration_s or 0.11
        n = int(SR * dur)
        phase = 0.0
        for i in range(n):
            t = i / SR
            frac = i / max(1, n - 1)
            freq = 280.0 + 520.0 * (1.0 - frac) ** 2
            env = math.sin(math.pi * min(1.0, frac * 6.0)) * math.exp(-t * 28.0)
            phase += 2.0 * math.pi * freq / SR
            samples.append(0.75 * env * math.sin(phase))
    elif kind == "click":
        dur = duration_s or 0.045
        n = int(SR * dur)
        for i in range(n):
            t = i / SR
            env = math.exp(-t * 95.0)
            tone = math.sin(2.0 * math.pi * 1650.0 * t) + 0.5 * math.sin(2.0 * math.pi * 3200.0 * t)
            noise = (rng.random() * 2.0 - 1.0) * 0.35
            samples.append(0.55 * env * (0.7 * tone + noise))
    elif kind == "whoosh":
        dur = duration_s or 0.28
        n = int(SR * dur)
        prev = 0.0
        for i in range(n):
            frac = i / max(1, n - 1)
            env = math.sin(math.pi * frac) ** 1.6
            alpha = 0.05 + 0.28 * math.sin(math.pi * frac)
            white = rng.random() * 2.0 - 1.0
            prev = prev + alpha * (white - prev)
            samples.append(0.65 * env * prev)
    elif kind == "chime":
        dur = duration_s or 0.38
        n = int(SR * dur)
        for i in range(n):
            t = i / SR
            attack = min(1.0, t / 0.008)
            env = attack * math.exp(-t * 7.5)
            val = (
                0.65 * math.sin(2.0 * math.pi * 880.0 * t)
                + 0.30 * math.sin(2.0 * math.pi * 1318.5 * t)
                + 0.15 * math.sin(2.0 * math.pi * 1760.0 * t)
            )
            samples.append(0.65 * env * val)
    elif kind == "tick":
        dur = duration_s or 0.03
        n = int(SR * dur)
        for i in range(n):
            t = i / SR
            env = math.exp(-t * 140.0)
            samples.append(0.60 * env * math.sin(2.0 * math.pi * 2400.0 * t))
    else:
        raise ValueError(f"Unsupported SFX kind: {kind}")
    return samples, round(len(samples) / SR, 3)


def write_wav(path, samples):
    out_abs = os.path.abspath(path)
    os.makedirs(os.path.dirname(out_abs) or ".", exist_ok=True)
    with wave.open(out_abs, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        frames = bytearray()
        for s in samples:
            clamped = max(-0.98, min(0.98, s))
            frames.extend(struct.pack("<h", int(clamped * 32767)))
        wf.writeframes(bytes(frames))
    return out_abs


def main():
    ap = argparse.ArgumentParser(description="Cutframe pure-stdlib procedural UI micro-SFX WAV generator.")
    ap.add_argument("--kind", choices=["pop", "click", "whoosh", "chime", "tick"], required=True, help="Micro-SFX preset.")
    ap.add_argument("--duration", type=float, help="Optional duration override in seconds (0.02-1.5).")
    ap.add_argument("--out", required=True, help="Output 48kHz WAV path.")
    ap.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = ap.parse_args()

    dur = args.duration
    if dur is not None and (dur < 0.02 or dur > 1.5):
        print("[FAIL] --duration must be between 0.02 and 1.5 seconds.", file=sys.stderr)
        return 2

    samples, actual_dur = _synth_samples(args.kind, dur)
    out = write_wav(args.out, samples)
    payload = {"ok": True, "kind": args.kind, "sample_rate": SR, "duration_s": actual_dur, "output": out}
    print(json.dumps(payload, indent=2) if args.json else f"[OK] Generated {args.kind} SFX ({actual_dur}s, 48kHz) -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
