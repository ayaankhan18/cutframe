#!/usr/bin/env python3
"""
self_heal.py — cutframe Two-Tier, Shared Library & AST Health Verifier
"""

import ast
import json
import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TIER_A = ["cutframe-planner", "cutframe-script", "cutframe-audio", "cutframe-code", "cutframe-ai", "cutframe-audit", "cutframe-polish"]
TIER_B = ["skill-interact", "self-heal", "style-trainer"]
REQ_SHARED = [
    os.path.join("library", "video-design-styles", "README.md"),
    os.path.join("library", "video-design-styles", "TRAINING-DASHBOARD.md"),
    os.path.join("library", "script-frameworks", "README.md"),
    os.path.join("platforms", "README.md"),
    os.path.join("platforms", "code", "README.md"),
    os.path.join("platforms", "ai", "README.md"),
    os.path.join("platforms", "ai", "google-flow", "PLATFORM.md"),
]


def main():
    errors = []
    bridge = os.path.join(ROOT, ".agents", "skills.json")
    if not os.path.isfile(bridge):
        errors.append("Missing .agents/skills.json Two-Tier bridge.")
    else:
        try:
            entries = [e.get("path") for e in json.load(open(bridge, encoding="utf-8-sig")).get("entries", [])]
            if "skills" not in entries or ".agents/skills" not in entries:
                errors.append(".agents/skills.json must bridge both 'skills' and '.agents/skills'.")
        except Exception as exc:
            errors.append(f"Invalid .agents/skills.json: {exc}")

    for rel in REQ_SHARED:
        if not os.path.isfile(os.path.join(ROOT, rel)):
            errors.append(f"Missing shared base file: {rel}")

    skills_dir = os.path.join(ROOT, "skills")
    internal_dir = os.path.join(ROOT, ".agents", "skills")
    actual_a = sorted(d for d in os.listdir(skills_dir) if os.path.isdir(os.path.join(skills_dir, d))) if os.path.isdir(skills_dir) else []
    actual_b = sorted(d for d in os.listdir(internal_dir) if os.path.isdir(os.path.join(internal_dir, d))) if os.path.isdir(internal_dir) else []

    overlap = set(actual_a) & set(actual_b)
    if overlap:
        errors.append(f"Two-Tier boundary leak (cross-copied): {sorted(overlap)}")

    for s in TIER_A:
        sdir = os.path.join(skills_dir, s)
        for req in ("SKILL.md", "VERSION", "CHANGELOG.md", "LICENSE.md"):
            if not os.path.isfile(os.path.join(sdir, req)):
                errors.append(f"Missing Tier A file: skills/{s}/{req}")

    for s in TIER_B:
        sdir = os.path.join(internal_dir, s)
        for req in ("SKILL.md", "VERSION", "CHANGELOG.md", "LICENSE.md"):
            if not os.path.isfile(os.path.join(sdir, req)):
                errors.append(f"Missing Tier B file: .agents/skills/{s}/{req}")

    py_count = 0
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in (".git", "node_modules", "__pycache__", ".dev", "temp")]
        for f in fn:
            if f.endswith(".py"):
                p = os.path.join(dp, f)
                try:
                    ast.parse(open(p, encoding="utf-8-sig").read(), filename=p)
                    py_count += 1
                except SyntaxError as exc:
                    errors.append(f"Python syntax error in {os.path.relpath(p, ROOT)}: {exc}")

    if errors:
        for e in errors:
            print(f"[FAIL] {e}", file=sys.stderr)
        return 1

    print(f"[OK] self_heal: Two-Tier & library OK ({len(TIER_A)} Tier A + {len(TIER_B)} Tier B) | {py_count} Python scripts AST-verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
