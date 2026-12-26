#!/usr/bin/env python3
import argparse, os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument("--all", action="store_true")
ap.add_argument("--git-ready", action="store_true")
ap.add_argument("--dry-run", action="store_true")
args = ap.parse_args()
targets = [".dev", ".backups", "dist", ".work", "outputs"] if args.git_ready else ["dist", ".work", "outputs"]
for t in targets:
    p = os.path.join(ROOT, t)
    if os.path.exists(p) and not args.dry_run:
        shutil.rmtree(p, ignore_errors=True) if os.path.isdir(p) else os.remove(p)
for dp, dn, _ in os.walk(ROOT):
    if "__pycache__" in dn and not args.dry_run:
        shutil.rmtree(os.path.join(dp, "__pycache__"), ignore_errors=True)
print("[OK] cleanup complete" + (" (dry-run)" if args.dry_run else ""))
