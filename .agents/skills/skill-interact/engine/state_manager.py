#!/usr/bin/env python3
"""
state_manager.py — Engine-Aware Project State, Approval Gates & Stale-Stage Tracker (`skill-interact`)

Manages project-state.json cleanly across BOTH production engines:
  - engine='code': plan -> script -> audio -> code -> audit -> polish
  - engine='ai'  : plan -> script -> (audio if not voice_lock) -> design -> storyboard -> platform -> audit -> polish

Subcommands:
  init      Initialize project-state.json for a new video project.
  status    Show stage statuses and next recommended skill.
  check     Verify all upstream prerequisites are approved before starting --stage.
  approve   Mark --stage approved.
  change    Mark --stage draft and automatically mark all downstream stages stale.
  voice     Save or display the voice_lock descriptor.
  platform  Print engine, platform, platform_mode, and voice_lock metadata.
"""

import argparse
import json
import os
import sys
from datetime import datetime, timezone

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

CODE_STAGES = ["plan", "script", "audio", "code", "audit", "polish"]
AI_STAGES = ["plan", "script", "audio", "design", "storyboard", "platform", "audit", "polish"]


def _state_path(project_dir):
    return os.path.join(os.path.abspath(project_dir), "project-state.json")


def _load(project_dir):
    p = _state_path(project_dir)
    if not os.path.isfile(p):
        print(f"[FAIL] project-state.json not found in {project_dir}. Run: state_manager.py init --dir <dir> --engine code|ai", file=sys.stderr)
        return None
    try:
        with open(p, "r", encoding="utf-8-sig") as fh:
            return json.load(fh)
    except Exception as exc:
        print(f"[FAIL] Could not parse project-state.json: {exc}", file=sys.stderr)
        return None


def _save(project_dir, data):
    data["updated_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    p = _state_path(project_dir)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2)
    return p


def _stage_order(state):
    return AI_STAGES if state.get("engine") == "ai" else CODE_STAGES


def cmd_init(args):
    stages = AI_STAGES if args.engine == "ai" else CODE_STAGES
    vlock = args.voice_lock == "true"
    st_map = {s: "pending" for s in stages}
    if args.engine == "ai" and vlock:
        st_map["audio"] = "skipped"
    data = {
        "schema_version": "1.0.0",
        "engine": args.engine,
        "platform": args.platform,
        "platform_mode": args.platform_mode or ("agent" if args.platform == "google-flow" else "default"),
        "voice_lock": vlock,
        "voice_lock_descriptor": "",
        "stages": st_map,
    }
    p = _save(args.dir, data)
    print(json.dumps(data, indent=2) if args.json else f"[OK] Initialized {args.engine} project state ({args.platform}) -> {p}")
    return 0


def cmd_status(args):
    st = _load(args.dir)
    if not st:
        return 2
    order = _stage_order(st)
    next_stage = next((s for s in order if st["stages"].get(s) not in ("approved", "skipped")), None)
    payload = {**st, "next_stage": next_stage}
    if args.json:
        print(json.dumps(payload, indent=2))
        return 0
    print(f"Engine: {st['engine']} | Platform: {st['platform']} ({st.get('platform_mode')}) | Voice Lock: {st.get('voice_lock')}")
    for s in order:
        print(f"  - {s:11s}: {st['stages'].get(s, 'pending')}")
    print(f"Next stage: {next_stage or 'COMPLETE'}")
    return 0


def cmd_check(args):
    st = _load(args.dir)
    if not st:
        return 2
    order = _stage_order(st)
    if args.stage not in order:
        print(f"[FAIL] Stage '{args.stage}' is not valid for engine '{st['engine']}' (valid: {', '.join(order)}).", file=sys.stderr)
        return 2
    idx = order.index(args.stage)
    missing = [s for s in order[:idx] if st["stages"].get(s) not in ("approved", "skipped")]
    ok = len(missing) == 0
    res = {"ok": ok, "stage": args.stage, "engine": st["engine"], "blocked_by": missing}
    if args.json:
        print(json.dumps(res, indent=2))
    elif ok:
        print(f"[PASS] Stage '{args.stage}' cleared to start.")
    else:
        print(f"[BLOCKED] Stage '{args.stage}' requires upstream approval of: {', '.join(missing)}", file=sys.stderr)
    return 0 if ok else 1


def cmd_approve(args):
    st = _load(args.dir)
    if not st:
        return 2
    order = _stage_order(st)
    if args.stage not in order:
        print(f"[FAIL] Unknown stage '{args.stage}' for engine '{st['engine']}'.", file=sys.stderr)
        return 2
    st["stages"][args.stage] = "approved"
    _save(args.dir, st)
    print(json.dumps({"ok": True, "approved": args.stage}, indent=2) if args.json else f"[OK] Approved stage '{args.stage}'.")
    return 0


def cmd_change(args):
    st = _load(args.dir)
    if not st:
        return 2
    order = _stage_order(st)
    if args.stage not in order:
        print(f"[FAIL] Unknown stage '{args.stage}' for engine '{st['engine']}'.", file=sys.stderr)
        return 2
    idx = order.index(args.stage)
    st["stages"][args.stage] = "draft"
    staled = []
    for ds in order[idx + 1:]:
        if st["stages"].get(ds) not in ("pending", "skipped"):
            st["stages"][ds] = "stale"
            staled.append(ds)
    _save(args.dir, st)
    res = {"ok": True, "edited": args.stage, "marked_stale": staled}
    print(json.dumps(res, indent=2) if args.json else f"[OK] Edited '{args.stage}'; marked downstream stale: {staled or 'none'}")
    return 0


def cmd_voice(args):
    st = _load(args.dir)
    if not st:
        return 2
    if args.set:
        st["voice_lock"] = True
        st["voice_lock_descriptor"] = args.set.strip()
        if st.get("engine") == "ai" and st["stages"].get("audio") == "pending":
            st["stages"]["audio"] = "skipped"
        _save(args.dir, st)
    res = {"voice_lock": st.get("voice_lock"), "voice_lock_descriptor": st.get("voice_lock_descriptor", "")}
    print(json.dumps(res, indent=2) if args.json else f"[OK] Voice lock={res['voice_lock']} ({res['voice_lock_descriptor'] or 'unset'})")
    return 0


def cmd_platform(args):
    st = _load(args.dir)
    if not st:
        return 2
    res = {
        "engine": st.get("engine"),
        "platform": st.get("platform"),
        "platform_mode": st.get("platform_mode"),
        "voice_lock": st.get("voice_lock"),
    }
    print(json.dumps(res, indent=2))
    return 0


def main():
    ap = argparse.ArgumentParser(description="Cutframe skill-interact project-state.json manager.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    pi = sub.add_parser("init", help="Initialize project-state.json.")
    pi.add_argument("--dir", required=True)
    pi.add_argument("--engine", choices=["code", "ai"], required=True)
    pi.add_argument("--platform", required=True)
    pi.add_argument("--platform-mode")
    pi.add_argument("--voice-lock", choices=["true", "false"], default="false")
    pi.add_argument("--json", action="store_true")

    ps = sub.add_parser("status", help="Show stage statuses.")
    ps.add_argument("--dir", required=True)
    ps.add_argument("--json", action="store_true")

    pc = sub.add_parser("check", help="Check upstream approvals before starting a stage.")
    pc.add_argument("--dir", required=True)
    pc.add_argument("--stage", required=True)
    pc.add_argument("--json", action="store_true")

    pa = sub.add_parser("approve", help="Mark a stage approved.")
    pa.add_argument("--dir", required=True)
    pa.add_argument("--stage", required=True)
    pa.add_argument("--json", action="store_true")

    pch = sub.add_parser("change", help="Mark a stage draft and mark downstream stages stale.")
    pch.add_argument("--dir", required=True)
    pch.add_argument("--stage", required=True)
    pch.add_argument("--json", action="store_true")

    pv = sub.add_parser("voice", help="Set or inspect voice_lock descriptor.")
    pv.add_argument("--dir", required=True)
    pv.add_argument("--set", help="Locked voice descriptor string.")
    pv.add_argument("--json", action="store_true")

    pp = sub.add_parser("platform", help="Print engine, platform, platform_mode, and voice_lock.")
    pp.add_argument("--dir", required=True)

    args = ap.parse_args()
    handlers = {
        "init": cmd_init,
        "status": cmd_status,
        "check": cmd_check,
        "approve": cmd_approve,
        "change": cmd_change,
        "voice": cmd_voice,
        "platform": cmd_platform,
    }
    return handlers[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
