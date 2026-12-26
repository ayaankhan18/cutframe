#!/usr/bin/env python3
"""
bridge_user_workspace.py — Local Coding Agent Plane 2 Dropzone & Memory Hub (`cutframe`)

Commands:
  init | sync  Create ~/Downloads/Cutframe User/cutframe/{reference,outputs,memory/...}
  status       Report readiness of Plane 2 hub
  scan         List every file in reference/ cleanly (NEVER auto-bind; always confirm with user)
  save-ref     Copy a user-supplied chat file safely into reference/<kind>/
"""

import argparse
import os
import shutil
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

HUB = os.path.expanduser("~/Downloads/Cutframe User")
WS = os.path.join(HUB, "cutframe")
SUBDIRS = (
    "reference",
    "outputs",
    os.path.join("memory", "video-design-styles"),
    os.path.join("memory", "video-design-sheets"),
    os.path.join("memory", "script-frameworks"),
)


def main():
    ap = argparse.ArgumentParser(description="Cutframe Plane 2 user workspace bridge (Local Coding Agents).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init", help="Initialize Plane 2 folders.")
    sub.add_parser("sync", help="Sync Plane 2 folders.")
    sub.add_parser("status", help="Check Plane 2 readiness.")
    sub.add_parser("scan", help="List files in reference/ (confirm with user before binding).")
    ps = sub.add_parser("save-ref", help="Save a file into reference/<kind>/.")
    ps.add_argument("--file", required=True)
    ps.add_argument("--kind", default="general")
    a = ap.parse_args()

    if a.cmd in ("init", "sync"):
        for rel in SUBDIRS:
            os.makedirs(os.path.join(WS, rel), exist_ok=True)
        print(f"[OK] Plane 2 synced at {WS}")
        return 0

    if a.cmd == "status":
        print(f"Plane 2: {WS} ({'READY' if os.path.isdir(WS) else 'NOT INITIALIZED'})")
        return 0

    if a.cmd == "scan":
        r = os.path.join(WS, "reference")
        files = sorted(
            os.path.relpath(os.path.join(dp, f), r).replace("\\", "/")
            for dp, _, fn in os.walk(r)
            for f in fn
        ) if os.path.isdir(r) else []
        if not files:
            print(f"Reference folder empty ({r}).")
            return 0
        print(f"Found {len(files)} file(s) in {r} — ALWAYS confirm with user before binding:")
        for item in files:
            print(f"  - {item}")
        return 0

    if a.cmd == "save-ref":
        if not os.path.isfile(a.file):
            print(f"[FAIL] Reference file not found: {a.file}", file=sys.stderr)
            return 2
        d = os.path.join(WS, "reference", a.kind)
        os.makedirs(d, exist_ok=True)
        dst = os.path.join(d, os.path.basename(a.file))
        shutil.copy2(a.file, dst)
        print(f"[OK] Saved -> {dst}")
        return 0

    return 2


if __name__ == "__main__":
    sys.exit(main())
