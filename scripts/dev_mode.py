#!/usr/bin/env python3
"""
dev_mode.py — Maintainer Dev Mode & Pre-Push Release Gate (`cutframe`)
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

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEV_DIR = os.path.join(ROOT, ".dev")
DEV_FLAG = os.path.join(DEV_DIR, "DEV_MODE")
ALL_SKILL_DIRS = [
    os.path.join("skills", "cutframe-planner"),
    os.path.join("skills", "cutframe-script"),
    os.path.join("skills", "cutframe-audio"),
    os.path.join("skills", "cutframe-code"),
    os.path.join("skills", "cutframe-ai"),
    os.path.join("skills", "cutframe-audit"),
    os.path.join("skills", "cutframe-polish"),
    os.path.join(".agents", "skills", "skill-interact"),
    os.path.join(".agents", "skills", "self-heal"),
    os.path.join(".agents", "skills", "style-trainer"),
]


def main():
    ap = argparse.ArgumentParser(description="cutframe maintainer dev-mode and release-check utility.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("on", help="Enable maintainer DEV mode.")
    sub.add_parser("off", help="Disable maintainer DEV mode.")
    sub.add_parser("status", help="Show DEV mode status.")
    sub.add_parser("release-check", help="Run pre-push release gates across all 10 skills.")
    sub.add_parser("clean", help="Remove .dev/ directory.")
    args = ap.parse_args()

    if args.cmd == "on":
        os.makedirs(DEV_DIR, exist_ok=True)
        with open(DEV_FLAG, "w", encoding="utf-8") as fh:
            fh.write("DEV_MODE=1\n")
        print("[OK] DEV mode ENABLED (.dev/DEV_MODE created). Turn off before releasing.")
        return 0

    if args.cmd in ("off", "clean"):
        if os.path.isdir(DEV_DIR):
            shutil.rmtree(DEV_DIR, ignore_errors=True)
        print("[OK] DEV mode DISABLED (.dev/ removed).")
        return 0

    if args.cmd == "status":
        state = "ON (DEV)" if os.path.isfile(DEV_FLAG) else "OFF (MEMORY/RELEASE)"
        print(f"[OK] dev_mode status: {state}")
        return 0

    if args.cmd == "release-check":
        dev_off = not os.path.isfile(DEV_FLAG)
        versions = []
        for rel in ALL_SKILL_DIRS:
            vp = os.path.join(ROOT, rel, "VERSION")
            versions.append(open(vp, encoding="utf-8-sig").read().strip() if os.path.isfile(vp) else None)
        readme_text = open(os.path.join(ROOT, "README.md"), encoding="utf-8-sig").read()
        v_rm = re.search(r"img\.shields\.io/badge/version-([0-9.]+)-", readme_text)
        versions.append(v_rm.group(1) if v_rm else None)
        plug_p = os.path.join(ROOT, ".claude-plugin", "plugin.json")
        if os.path.exists(plug_p):
            versions.append(json.load(open(plug_p, encoding="utf-8-sig")).get("version"))
        aligned = len(set(versions)) == 1 and None not in versions
        ver = versions[0] or "?"

        root_lic = open(os.path.join(ROOT, "LICENSE.md"), "rb").read()
        lic_ok = True
        for rel in ALL_SKILL_DIRS:
            lp = os.path.join(ROOT, rel, "LICENSE.md")
            if not os.path.isfile(lp) or open(lp, "rb").read() != root_lic:
                lic_ok = False
                break

        sh = subprocess.run([sys.executable, "-B", os.path.join(ROOT, "scripts", "self_heal.py")], shell=False).returncode == 0
        print(
            f"DEV mode off: {'PASS' if dev_off else 'FAIL'} | "
            f"Version alignment ({len(ALL_SKILL_DIRS)} skills): {'PASS' if aligned else 'FAIL'} (v{ver}) | "
            f"11-way LICENSE: {'PASS' if lic_ok else 'FAIL'} | "
            f"self_heal: {'PASS' if sh else 'FAIL'}"
        )
        return 0 if (dev_off and aligned and lic_ok and sh) else 1

    return 2


if __name__ == "__main__":
    sys.exit(main())
