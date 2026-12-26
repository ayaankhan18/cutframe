#!/usr/bin/env python3
"""
style_store.py — Unified DEV vs MEMORY Persistence, Non-Regression Gate, Snapshot/Rollback & Dashboard (`style-trainer`)

DEV mode writes to shared root library/:
  - library/video-design-styles/<slug>.md
  - library/video-design-sheets/<slug>/sheet_XX.jpg + manifest.json
  - library/script-frameworks/<slug>.md

MEMORY mode (default) writes to ~/Downloads/Cutframe User/cutframe/memory/ without editing built-in files.

New Quality & Safety Gates:
  - ensure-dev       Enable DEV mode when inside a writable repo; else fall back cleanly to MEMORY or CHAT_DOWNLOAD.
  - check-collision  Detect slug/alias/token overlap against existing styles before adding a newly discovered style.
  - diff             Compare a candidate draft against an existing style across 6 objective quality metrics.
  - save             Enforces strict non-regression by default (Exit Code 4 on quality drop unless --force-downgrade --reason)
                     and automatically snapshots prior style + manifest into .backups/<slug>/<timestamp>/.
  - rollback         Restore the latest (or specified) pre-upgrade snapshot cleanly.
  - add-sheet        Verifies image resolution, aspect ratio, and non-blank variance via Pillow before deduplicated append.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ENGINE_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(ENGINE_DIR)
CONF_RANK = {"starting-point": 0, "low": 1, "medium": 2, "high": 3}


def _find_repo_root():
    cand = os.path.dirname(os.path.dirname(os.path.dirname(SKILL_DIR)))
    if os.path.isdir(os.path.join(cand, ".agents")) and os.path.isfile(os.path.join(cand, "ROUTING.md")):
        return cand
    return None


def _library_dir(sub):
    root = _find_repo_root()
    if root:
        p = os.path.join(root, "library", sub)
        if os.path.isdir(p):
            return p
    global_lib = os.path.join(os.path.expanduser("~"), ".cutframe", "library", sub)
    if os.path.isdir(global_lib):
        return global_lib
    return os.path.join(root or SKILL_DIR, "library", sub)


def _slugify(name):
    slug = re.sub(r"[^a-z0-9]+", "-", (name or "").strip().lower()).strip("-")
    if not slug:
        raise ValueError("Name must contain at least one letter or digit.")
    return slug


def _is_writable_dir(path):
    try:
        os.makedirs(path, exist_ok=True)
        probe = os.path.join(path, ".write_test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return True
    except Exception:
        return False


def get_mode():
    root = _find_repo_root()
    sdir = _library_dir("video-design-styles")
    if root and os.path.isfile(os.path.join(root, ".dev", "DEV_MODE")) and _is_writable_dir(sdir):
        return "DEV"
    return "MEMORY"


def _memory_candidates():
    cands = []
    env_dir = os.environ.get("CUTFRAME_MEMORY_DIR", "").strip()
    if env_dir:
        cands.append(env_dir)
    home = os.path.expanduser("~")
    cands.append(os.path.join(home, "Downloads", "Cutframe User", "cutframe", "memory"))
    cands.append(os.path.join(home, ".cutframe", "memory"))
    return cands


def _pick_writable_memory(sub="video-design-styles"):
    for base in _memory_candidates():
        if _is_writable_dir(os.path.join(base, sub)):
            return base
    return None


def _backup_root(mode):
    root = _find_repo_root()
    if mode == "DEV" and root and _is_writable_dir(os.path.join(root, ".backups")):
        return os.path.join(root, ".backups")
    mem_base = _pick_writable_memory(".backups")
    if mem_base:
        return os.path.join(mem_base, ".backups")
    return None


def _sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _list_builtin_styles():
    items = []
    bdir = _library_dir("video-design-styles")
    sroot = _library_dir("video-design-sheets")
    if not os.path.isdir(bdir):
        return items
    for fname in sorted(os.listdir(bdir)):
        if fname.endswith(".md") and fname not in ("README.md", "_new-style-template.md", "TRAINING-DASHBOARD.md"):
            slug = fname[:-3]
            sdir = os.path.join(sroot, slug)
            sheets = sorted(f for f in os.listdir(sdir) if f.lower().endswith((".jpg", ".jpeg", ".png"))) if os.path.isdir(sdir) else []
            items.append({"name": slug, "scope": "builtin", "path": os.path.join(bdir, fname), "sheets": len(sheets)})
    return items


def _parse_aliases(text):
    aliases = []
    m = re.search(r"^- \*\*Aliases:\*\*\s*(.+)$", text, flags=re.IGNORECASE | re.MULTILINE)
    if m:
        raw = m.group(1)
        for tok in re.split(r"[,/|]", raw):
            cleaned = re.sub(r"[`*]", "", tok).strip()
            if cleaned:
                aliases.append(cleaned)
    m2 = re.search(r"^aliases:\s*\[([^\]]+)\]", text, flags=re.IGNORECASE | re.MULTILINE)
    if m2:
        for tok in m2.group(1).split(","):
            cleaned = tok.strip().strip("'\"")
            if cleaned:
                aliases.append(cleaned)
    return sorted(set(aliases))


def _parse_style_meta(text):
    supports = "ai"
    m = re.search(r"(?:^- \*\*Supports:\*\*|^supports:)\s*`?([a-z]+)`?", text, flags=re.IGNORECASE | re.MULTILINE)
    if m:
        supports = m.group(1).lower()

    recommended = "code" if supports == "code" else "ai"
    m = re.search(r"(?:^- \*\*Recommended:\*\*|^recommended:)\s*`?([a-z]+)`?", text, flags=re.IGNORECASE | re.MULTILINE)
    if m:
        recommended = m.group(1).lower()

    source = "built-in"
    m = re.search(r"(?:^- \*\*Source:\*\*|^source:)\s*`?([a-z0-9_-]+)`?", text, flags=re.IGNORECASE | re.MULTILINE)
    if m:
        source = m.group(1).lower()

    confidence = "starting-point"
    m = re.search(r"(?:^- \*\*Confidence:\*\*|^confidence:)\s*`?([a-z0-9_-]+)`?", text, flags=re.IGNORECASE | re.MULTILINE)
    if m:
        confidence = m.group(1).lower()

    last_updated = ""
    m = re.search(r"(?:^- \*\*Last Updated:\*\*|^last_updated:)\s*`?(\d{4}-\d{2}-\d{2})`?", text, flags=re.IGNORECASE | re.MULTILINE)
    if m:
        last_updated = m.group(1)

    return {
        "supports": supports,
        "recommended": recommended,
        "source": source,
        "confidence": confidence,
        "last_updated": last_updated,
        "aliases": _parse_aliases(text),
    }


def _count_archetypes(text):
    m = re.search(r"^##\s+.*archetypes.*$", text, flags=re.IGNORECASE | re.MULTILINE)
    if not m:
        return 0
    rest = text[m.end():]
    nxt = re.search(r"^##\s+", rest, flags=re.MULTILINE)
    section = rest[:nxt.start()] if nxt else rest
    items = re.findall(r"^\s*(?:\d+\.|-)\s+\S+", section, flags=re.MULTILINE)
    return len(items)


def _extract_quality_metrics(slug, text, sheets_root):
    """Compute a 6-metric quality profile for objective upgrade vs regression checks."""
    ev = evaluate_style_text(slug, text, sheets_root)
    hex_tokens = sorted(set(h.upper() for h in re.findall(r"#[0-9A-Fa-f]{6}\b", text)))
    archetype_count = _count_archetypes(text)
    has_snippet = bool(re.search(r"```html\b", text, flags=re.IGNORECASE))
    has_comp_profile = bool(re.search(r"adaptive composition|active stage occupancy|whitespace intent", text, flags=re.IGNORECASE))
    conf_rank = CONF_RANK.get(ev["confidence"], 0)
    return {
        "score": ev["score"],
        "status": ev["status"],
        "hex_count": len(hex_tokens),
        "archetype_count": archetype_count,
        "has_snippet": has_snippet,
        "confidence": ev["confidence"],
        "confidence_rank": conf_rank,
        "real_sheets": ev["real_sheets"],
        "blueprint_sheets": ev["blueprint_sheets"],
        "total_sheets": ev["total_sheets"],
        "has_composition_profile": has_comp_profile,
        "line_count": len(text.splitlines()),
        "supports": ev["supports"],
    }


def compare_style_quality(slug, existing_text, candidate_text, sheets_root):
    before = _extract_quality_metrics(slug, existing_text, sheets_root)
    after = _extract_quality_metrics(slug, candidate_text, sheets_root)

    regressions = []
    improvements = []

    if after["score"] < before["score"]:
        regressions.append(f"Rubric score drops from {before['score']}/100 to {after['score']}/100")
    elif after["score"] > before["score"]:
        improvements.append(f"Rubric score improves from {before['score']}/100 to {after['score']}/100")

    if after["confidence_rank"] < before["confidence_rank"]:
        regressions.append(f"Confidence drops from '{before['confidence']}' to '{after['confidence']}'")
    elif after["confidence_rank"] > before["confidence_rank"]:
        improvements.append(f"Confidence rises from '{before['confidence']}' to '{after['confidence']}'")

    if before["has_snippet"] and not after["has_snippet"] and after["supports"] in ("code", "both"):
        regressions.append("Gold-Standard HTML/CSS/GSAP snippet removed")
    elif not before["has_snippet"] and after["has_snippet"]:
        improvements.append("Added Gold-Standard HTML/CSS/GSAP snippet")

    if before["hex_count"] >= 4 and after["hex_count"] < max(3, before["hex_count"] - 2):
        regressions.append(f"Concrete hex token coverage shrinks from {before['hex_count']} to {after['hex_count']}")
    elif after["hex_count"] > before["hex_count"]:
        improvements.append(f"Hex tokens expanded ({before['hex_count']} -> {after['hex_count']})")

    if before["archetype_count"] >= 3 and after["archetype_count"] < before["archetype_count"]:
        regressions.append(f"Component archetypes drop from {before['archetype_count']} to {after['archetype_count']}")
    elif after["archetype_count"] > before["archetype_count"]:
        improvements.append(f"Component archetypes expanded ({before['archetype_count']} -> {after['archetype_count']})")

    if before["has_composition_profile"] and not after["has_composition_profile"]:
        regressions.append("Adaptive Composition & Richness Profile removed")
    elif not before["has_composition_profile"] and after["has_composition_profile"]:
        improvements.append("Added video-derived Adaptive Composition & Richness Profile")

    if regressions:
        verdict = "regression"
    elif improvements:
        verdict = "upgrade"
    else:
        verdict = "parity"

    return {
        "slug": slug,
        "verdict": verdict,
        "before": before,
        "after": after,
        "regressions": regressions,
        "improvements": improvements,
    }


def _inspect_sheets(slug, sheets_root):
    sdir = os.path.join(sheets_root, slug)
    real_count = 0
    blueprint_count = 0
    other_count = 0
    latest_date = ""
    if not os.path.isdir(sdir):
        return {"real": 0, "blueprint": 0, "other": 0, "total": 0, "latest_date": ""}

    manifest_path = os.path.join(sdir, "manifest.json")
    seen_files = set()
    if os.path.isfile(manifest_path):
        try:
            with open(manifest_path, "r", encoding="utf-8-sig") as fh:
                data = json.load(fh)
            for entry in data.get("sheets", []):
                fname = entry.get("file", "")
                if not fname or not os.path.isfile(os.path.join(sdir, fname)):
                    continue
                seen_files.add(fname)
                kind = (entry.get("kind") or "reference").lower()
                if kind == "real-video-study":
                    real_count += 1
                elif kind == "synthetic-blueprint":
                    blueprint_count += 1
                else:
                    other_count += 1
                added = (entry.get("added_utc") or "")[:10]
                if added > latest_date:
                    latest_date = added
        except Exception:
            pass

    for fname in sorted(os.listdir(sdir)):
        if fname.lower().endswith((".jpg", ".jpeg", ".png")) and fname not in seen_files:
            other_count += 1

    return {
        "real": real_count,
        "blueprint": blueprint_count,
        "other": other_count,
        "total": real_count + blueprint_count + other_count,
        "latest_date": latest_date,
    }


def evaluate_style_text(slug, text, sheets_root, scope="builtin", file_mtime=None):
    meta = _parse_style_meta(text)
    sheets = _inspect_sheets(slug, sheets_root)
    supports = meta["supports"]
    recommended = meta["recommended"]
    source = meta["source"]
    confidence = meta["confidence"]
    line_count = len(text.splitlines())

    # 1. Core Design Spec & Tokens (20 pts)
    has_hex = bool(re.search(r"#[0-9A-Fa-f]{6}\b", text))
    has_type = bool(re.search(r"typography", text, flags=re.IGNORECASE))
    has_motion = bool(re.search(r"(pacing|motion|animation)", text, flags=re.IGNORECASE))
    has_avoid = bool(re.search(r"(^##\s+avoid|^\*\s+avoid:)", text, flags=re.IGNORECASE | re.MULTILINE))
    spec_pts = (8 if has_hex else 0) + (4 if has_type else 0) + (4 if has_motion else 0) + (4 if has_avoid else 0)

    # 2. Real Video Contact Sheet(s) (30 pts)
    real_pts = 30 if sheets["real"] >= 1 else (15 if sheets["other"] >= 1 else 0)

    # 3. Blueprint / Layout System (20 pts)
    missing = []
    if not has_hex:
        missing.append("Hex color tokens (+8)")
    if not has_type:
        missing.append("Typography rules (+4)")
    if not has_motion:
        missing.append("Pacing/motion rules (+4)")
    if not has_avoid:
        missing.append("Avoid guardrails (+4)")
    if sheets["real"] == 0:
        missing.append("Real video contact sheet (+30)")

    if supports in ("code", "both"):
        has_safe_zones = bool(re.search(r"(safe zones|component archetypes)", text, flags=re.IGNORECASE))
        bp_pts = (15 if sheets["blueprint"] >= 1 else 0) + (5 if has_safe_zones else 0)
        if sheets["blueprint"] == 0:
            missing.append("Synthetic visual blueprint (+15)")
        if not has_safe_zones:
            missing.append("Safe zones & component archetypes (+5)")
    else:
        multi_sheet_pts = 10 if sheets["total"] >= 2 else (5 if sheets["total"] == 1 else 0)
        has_prod_notes = source == "trained-from-video" and bool(re.search(r"(production notes|camera & transitions|optional:)", text, flags=re.IGNORECASE))
        bp_pts = multi_sheet_pts + (10 if has_prod_notes else 0)
        if sheets["total"] < 2:
            missing.append("2nd reference contact sheet (+5 to +10)")
        if not has_prod_notes:
            missing.append("Trained AI prompting/production notes (+10)")

    # 4. Implementation Reference (15 pts)
    if supports in ("code", "both"):
        has_code_snippet = bool(re.search(r"```html\b", text, flags=re.IGNORECASE))
        impl_pts = 15 if has_code_snippet else 0
        if not has_code_snippet:
            missing.append("Gold-Standard HTML/CSS/GSAP snippet (+15)")
    else:
        has_deep_ai_rules = source == "trained-from-video" and line_count >= 40
        impl_pts = 15 if has_deep_ai_rules else 0
        if not has_deep_ai_rules:
            missing.append("Detailed observed visual/motion rules (+15)")

    # 5. Evidence Log & Confidence (15 pts)
    has_evidence = bool(re.search(r"(^##\s+evidence|^evidence:)", text, flags=re.IGNORECASE | re.MULTILINE))
    if source == "trained-from-video" and has_evidence:
        if confidence == "high":
            ev_pts = 15
        elif confidence == "medium":
            ev_pts = 10
            missing.append("Raise confidence medium -> high (+5)")
        else:
            ev_pts = 5
            missing.append("Raise confidence low -> high (+10)")
    else:
        ev_pts = 0
        missing.append("Video Evidence Log + high confidence (+15)")

    score = spec_pts + real_pts + bp_pts + impl_pts + ev_pts
    if score >= 85 and (sheets["real"] >= 1 or sheets["other"] >= 1):
        status = "Trained"
        safe_to_use = "Safe to Use"
    elif score >= 50:
        status = "Partially Trained"
        safe_to_use = "Review Before Use"
    else:
        status = "Untrained"
        safe_to_use = "Needs Training"

    mtime_str = file_mtime or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    last_updated = meta["last_updated"] or sheets["latest_date"] or mtime_str
    last_trained = (sheets["latest_date"] or last_updated) if (source == "trained-from-video" and sheets["total"] > 0) else "Never"

    return {
        "slug": slug,
        "scope": scope,
        "supports": supports,
        "recommended": recommended,
        "score": score,
        "status": status,
        "safe_to_use": safe_to_use,
        "real_sheets": sheets["real"],
        "blueprint_sheets": sheets["blueprint"],
        "other_sheets": sheets["other"],
        "total_sheets": sheets["total"],
        "source": source,
        "confidence": confidence,
        "last_trained": last_trained,
        "last_updated": last_updated,
        "missing": missing,
        "breakdown": {
            "core_spec": spec_pts,
            "real_sheets": real_pts,
            "blueprint_layout": bp_pts,
            "implementation_ref": impl_pts,
            "evidence_confidence": ev_pts,
        },
    }


def evaluate_style(slug, md_path, sheets_root, scope="builtin"):
    with open(md_path, "r", encoding="utf-8-sig") as fh:
        text = fh.read()
    file_mtime = datetime.fromtimestamp(os.path.getmtime(md_path), timezone.utc).strftime("%Y-%m-%d")
    return evaluate_style_text(slug, text, sheets_root, scope=scope, file_mtime=file_mtime)


def build_dashboard_data():
    builtin_rows = []
    sroot = _library_dir("video-design-sheets")
    for item in _list_builtin_styles():
        builtin_rows.append(evaluate_style(item["name"], item["path"], sroot, scope="builtin"))

    memory_rows = []
    for base in _memory_candidates():
        sdir = os.path.join(base, "video-design-styles")
        m_sheets = os.path.join(base, "video-design-sheets")
        if not os.path.isdir(sdir):
            continue
        for fname in sorted(os.listdir(sdir)):
            if fname.endswith(".md") and fname not in ("README.md", "TRAINING-DASHBOARD.md"):
                slug = fname[:-3]
                if not any(r["slug"] == slug for r in memory_rows):
                    memory_rows.append(evaluate_style(slug, os.path.join(sdir, fname), m_sheets, scope="memory"))

    all_rows = sorted(builtin_rows, key=lambda r: (-r["score"], r["slug"]))
    trained = sum(1 for r in all_rows if r["status"] == "Trained")
    partial = sum(1 for r in all_rows if r["status"] == "Partially Trained")
    untrained = sum(1 for r in all_rows if r["status"] == "Untrained")
    avg_score = round(sum(r["score"] for r in all_rows) / len(all_rows), 1) if all_rows else 0.0

    return {
        "generated_date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "mode": get_mode(),
        "summary": {
            "total": len(all_rows),
            "trained": trained,
            "partially_trained": partial,
            "untrained": untrained,
            "average_score": avg_score,
        },
        "builtin_styles": all_rows,
        "memory_styles": sorted(memory_rows, key=lambda r: (-r["score"], r["slug"])),
    }


def _format_sheets_cell(row):
    parts = []
    if row["real_sheets"]:
        parts.append(f"{row['real_sheets']} real")
    if row["blueprint_sheets"]:
        parts.append(f"{row['blueprint_sheets']} blueprint")
    if row["other_sheets"]:
        parts.append(f"{row['other_sheets']} ref")
    return " + ".join(parts) if parts else "0"


def render_dashboard_markdown(data):
    s = data["summary"]
    lines = [
        "# cutframe — Video Design Training Dashboard (`TRAINING-DASHBOARD.md`)",
        "",
        "> **Auto-generated live tracker.** Run `python -B .agents/skills/style-trainer/engine/style_store.py dashboard` anytime to view live scores in terminal, or `sync-dashboard` after training any style to refresh this file.",
        "",
        "## Readiness Overview",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| **Total Built-In Styles** | `{s['total']}` |",
        f"| **Trained & Safe to Use (`85–100`)** | `{s['trained']}` |",
        f"| **Partially Trained (`50–84`)** | `{s['partially_trained']}` |",
        f"| **Untrained — Needs Training (`0–49`)** | `{s['untrained']}` |",
        f"| **Library Average Score** | `{s['average_score']} / 100` |",
        f"| **Dashboard Synced** | `{data['generated_date']}` |",
        "",
        "## How Scores Are Calculated (`100-Point Objective Rubric`)",
        "1. **Core Visual Spec (`20 pts`):** Concrete hex color tokens (`+8`), Typography (`+4`), Pacing/Motion (`+4`), Avoid rules (`+4`).",
        "2. **Real Video Contact Sheet (`30 pts`):** Verified real-video study contact sheet on disk in `library/video-design-sheets/<slug>/manifest.json`.",
        "3. **Blueprint / Layout System (`20 pts`):** For `code`/`both`: synthetic blueprint (`+15`) + dual-ratio Safe Zones & Component Archetypes (`+5`). For `ai`: 2+ contact sheets (`+10`) + trained AI prompting/production notes (`+10`).",
        "4. **Implementation Reference (`15 pts`):** For `code`/`both`: copy-paste Gold-Standard HTML/CSS/GSAP snippet (`+15`). For `ai`: detailed video-observed visual/motion playbook (`+15`).",
        "5. **Evidence Log & Confidence (`15 pts`):** `trained-from-video` with Evidence Log (`high` = `+15`, `medium` = `+10`, `low` = `+5`).",
        "",
        "## All Video Design Styles (Sorted by Training Score)",
        "",
        "| Style | Supports | Recommended | Status | Safe to Use? | Score | Contact Sheets | Last Trained | Last Updated | What Is Missing to Reach 100 |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in data["builtin_styles"]:
        missing_txt = "Complete" if not r["missing"] else "; ".join(r["missing"])
        lines.append(
            f"| [{r['slug']}]({r['slug']}.md) | `{r['supports']}` | `{r['recommended']}` | **{r['status']}** | {r['safe_to_use']} | **`{r['score']}/100`** | {_format_sheets_cell(r)} | `{r['last_trained']}` | `{r['last_updated']}` | {missing_txt} |"
        )

    untrained_code = [f"`{r['slug']}`" for r in data["builtin_styles"] if r["status"] != "Trained" and r["supports"] in ("code", "both")]
    untrained_ai = [f"`{r['slug']}`" for r in data["builtin_styles"] if r["status"] != "Trained" and r["supports"] == "ai"]
    polish_list = [f"`{r['slug']}` (`{r['score']}/100`)" for r in data["builtin_styles"] if r["status"] == "Trained" and r["score"] < 100]

    lines.extend([
        "",
        "## Recommended Next Training Queue",
        f"- **Untrained Code / Dual Styles ({len(untrained_code)}):** " + (", ".join(untrained_code) if untrained_code else "None — all trained!"),
        f"- **Untrained AI-Only Styles ({len(untrained_ai)}):** " + (", ".join(untrained_ai) if untrained_ai else "None — all trained!"),
        f"- **Trained Styles Under 100 ({len(polish_list)}):** " + (", ".join(polish_list) if polish_list else "None — all trained styles are at 100/100!"),
        "",
        "## How to Train & Refresh This Dashboard",
        "```bash",
        "# 1. Auto-enable DEV mode (or fall back gracefully to MEMORY/chat download if read-only)",
        "python -B .agents/skills/style-trainer/engine/style_store.py ensure-dev --json",
        "# 2. Check collisions or upgrade quality diff before saving",
        "python -B .agents/skills/style-trainer/engine/style_store.py diff --name <slug> --file <draft.md> --json",
        "# 3. Save updated style (strict non-regression gate + auto-snapshot) & dual sheets",
        "python -B .agents/skills/style-trainer/engine/style_store.py save --kind style --file <draft.md> --name <slug>",
        "python -B .agents/skills/style-trainer/engine/style_store.py add-sheet --name <slug> --sheet <sheet.jpg> --kind real-video-study",
        "# 4. Recompute all scores and refresh TRAINING-DASHBOARD.md",
        "python -B .agents/skills/style-trainer/engine/style_store.py sync-dashboard",
        "# 5. Turn DEV mode off and verify",
        "python -B scripts/dev_mode.py off",
        "```",
    ])
    return "\n".join(lines) + "\n"


def _list_builtin_frameworks():
    items = []
    fdir = _library_dir("script-frameworks")
    if not os.path.isdir(fdir):
        return items
    for fname in sorted(os.listdir(fdir)):
        if fname.endswith(".md") and fname not in ("README.md", "_new-framework-template.md"):
            items.append({"name": fname[:-3], "scope": "builtin", "path": os.path.join(fdir, fname)})
    return items


def _list_memory(sub):
    items = []
    seen = set()
    for base in _memory_candidates():
        sdir = os.path.join(base, sub)
        if not os.path.isdir(sdir):
            continue
        for fname in sorted(os.listdir(sdir)):
            if fname.endswith(".md"):
                slug = fname[:-3]
                if slug in seen:
                    continue
                seen.add(slug)
                items.append({"name": slug, "scope": "memory", "path": os.path.join(sdir, fname)})
    return items


def _create_backup(slug, mode, md_dest, sheets_dir, meta_extra=None):
    broot = _backup_root(mode)
    if not broot or not os.path.isfile(md_dest):
        return None
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    snap_dir = os.path.join(broot, slug, stamp)
    os.makedirs(snap_dir, exist_ok=True)
    shutil.copyfile(md_dest, os.path.join(snap_dir, f"{slug}.md"))
    manifest_src = os.path.join(sheets_dir, "manifest.json") if sheets_dir else ""
    if manifest_src and os.path.isfile(manifest_src):
        shutil.copyfile(manifest_src, os.path.join(snap_dir, "manifest.json"))
    meta = {
        "slug": slug,
        "mode": mode,
        "created_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "original_md": md_dest,
        "sheets_dir": sheets_dir,
    }
    if meta_extra:
        meta.update(meta_extra)
    with open(os.path.join(snap_dir, "meta.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2)
    return snap_dir


def _validate_sheet_image(path):
    """Run Pillow image hygiene checks (dimensions, aspect ratio, non-blank variance)."""
    try:
        from PIL import Image, ImageStat  # type: ignore
    except ImportError:
        return {"checked": False, "ok": True, "note": "Pillow unavailable; skipped visual hygiene check."}

    try:
        with Image.open(path) as im:
            w, h = im.size
            gray = im.convert("L")
            stat = ImageStat.Stat(gray)
            stddev = float(stat.stddev[0]) if stat.stddev else 0.0
    except Exception as exc:
        return {"checked": True, "ok": False, "error": f"Unreadable image file: {exc}"}

    ratio = w / max(1, h)
    issues = []
    if w < 800 or h < 450:
        issues.append(f"Image too small ({w}x{h}; minimum 800x450 for crisp study sheets).")
    if ratio < 0.4 or ratio > 3.0:
        issues.append(f"Extreme aspect ratio ({ratio:.2f}; expected between 0.4 and 3.0).")
    if stddev < 6.0:
        issues.append(f"Image appears blank or near-solid (grayscale stddev={stddev:.2f} < 6.0).")
    return {
        "checked": True,
        "ok": len(issues) == 0,
        "width": w,
        "height": h,
        "ratio": round(ratio, 3),
        "stddev": round(stddev, 2),
        "issues": issues,
    }


def cmd_mode(args):
    mode = get_mode()
    print(json.dumps({"mode": mode}) if args.json else mode)
    return 0


def cmd_ensure_dev(args):
    root = _find_repo_root()
    sdir = _library_dir("video-design-styles")
    if root and _is_writable_dir(sdir):
        dev_dir = os.path.join(root, ".dev")
        dev_flag = os.path.join(dev_dir, "DEV_MODE")
        try:
            os.makedirs(dev_dir, exist_ok=True)
            already = os.path.isfile(dev_flag)
            if not already:
                with open(dev_flag, "w", encoding="utf-8") as fh:
                    fh.write("DEV_MODE=1\n")
            payload = {
                "ok": True,
                "mode": "DEV",
                "toggled_on": not already,
                "fallback": None,
                "target": sdir,
                "reminder": "Run `python -B scripts/dev_mode.py off` after syncing dashboard and docs.",
            }
            print(json.dumps(payload, indent=2) if args.json else f"[OK] DEV mode ready (toggled_on={not already}) -> {sdir}")
            return 0
        except Exception as exc:
            err_note = str(exc)
    else:
        err_note = "Repository root not writable or running outside cutframe repo."

    mem_base = _pick_writable_memory("video-design-styles")
    if mem_base:
        payload = {
            "ok": True,
            "mode": "MEMORY",
            "toggled_on": False,
            "fallback": "MEMORY",
            "reason": err_note,
            "target": os.path.join(mem_base, "video-design-styles"),
        }
        print(json.dumps(payload, indent=2) if args.json else f"[FALLBACK] DEV unavailable ({err_note}); using MEMORY mode -> {payload['target']}")
        return 0

    payload = {
        "ok": True,
        "mode": "CHAT_DOWNLOAD",
        "toggled_on": False,
        "fallback": "CHAT_DOWNLOAD",
        "reason": err_note,
        "target": None,
    }
    print(json.dumps(payload, indent=2) if args.json else f"[FALLBACK] DEV & MEMORY unavailable ({err_note}); deliver trained .md + sheets as chat downloads.")
    return 0


def cmd_check_collision(args):
    slug = _slugify(args.name)
    cand_aliases = [_slugify(a) for a in (args.aliases or []) if a.strip()]
    cand_tokens = set(t for t in slug.split("-") if len(t) >= 3)

    pool = _list_builtin_styles() + _list_memory("video-design-styles")
    exact_matches = []
    alias_matches = []
    token_overlaps = []

    for item in pool:
        ex_slug = item["name"]
        try:
            text = open(item["path"], "r", encoding="utf-8-sig").read()
        except Exception:
            text = ""
        ex_aliases = [_slugify(a) for a in _parse_aliases(text) if re.search(r"[a-z0-9]", a, re.I)]
        if slug == ex_slug or slug == f"{ex_slug}-mine":
            exact_matches.append({"slug": ex_slug, "scope": item["scope"], "reason": "exact slug match"})
            continue
        shared_alias = set([slug] + cand_aliases) & set([ex_slug] + ex_aliases)
        if shared_alias:
            alias_matches.append({"slug": ex_slug, "scope": item["scope"], "matched_aliases": sorted(shared_alias)})
            continue
        ex_tokens = set(t for t in ex_slug.split("-") if len(t) >= 3)
        shared = cand_tokens & ex_tokens
        if len(shared) >= 2 and (len(shared) / max(1, min(len(cand_tokens), len(ex_tokens)))) >= 0.66:
            token_overlaps.append({"slug": ex_slug, "scope": item["scope"], "shared_tokens": sorted(shared)})

    collision = bool(exact_matches or alias_matches)
    payload = {
        "ok": True,
        "candidate": slug,
        "collision": collision,
        "exact_matches": exact_matches,
        "alias_matches": alias_matches,
        "token_overlaps": token_overlaps,
        "recommendation": "upgrade-existing" if collision else ("review-overlap" if token_overlaps else "safe-new-style"),
    }
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"[{payload['recommendation'].upper()}] {slug} | exact={len(exact_matches)} alias={len(alias_matches)} overlap={len(token_overlaps)}")
    return 0


def cmd_diff(args):
    if not os.path.isfile(args.file):
        print(f"[FAIL] Draft file not found: {args.file}", file=sys.stderr)
        return 2
    slug = _slugify(args.name)
    cand_text = open(args.file, "r", encoding="utf-8-sig").read()

    mode = get_mode()
    if mode == "DEV":
        existing_path = os.path.join(_library_dir("video-design-styles"), f"{slug}.md")
        sheets_root = _library_dir("video-design-sheets")
    else:
        mem_base = _pick_writable_memory("video-design-styles")
        existing_path = os.path.join(mem_base, "video-design-styles", f"{slug}.md") if mem_base else ""
        if not (existing_path and os.path.isfile(existing_path)):
            existing_path = os.path.join(_library_dir("video-design-styles"), f"{slug}.md")
            sheets_root = _library_dir("video-design-sheets")
        else:
            sheets_root = os.path.join(mem_base, "video-design-sheets")

    if not existing_path or not os.path.isfile(existing_path):
        after = _extract_quality_metrics(slug, cand_text, sheets_root)
        payload = {"slug": slug, "verdict": "new", "before": None, "after": after, "regressions": [], "improvements": ["New style"]}
    else:
        existing_text = open(existing_path, "r", encoding="utf-8-sig").read()
        payload = compare_style_quality(slug, existing_text, cand_text, sheets_root)

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"[{payload['verdict'].upper()}] diff {slug}: score {payload['before']['score'] if payload['before'] else 'N/A'} -> {payload['after']['score']}/100")
        for r in payload["regressions"]:
            print(f"  [REGRESSION] {r}")
        for imp in payload["improvements"]:
            print(f"  [IMPROVED]   {imp}")
    return 4 if payload["verdict"] == "regression" else 0


def cmd_dashboard(args):
    data = build_dashboard_data()
    if args.json:
        print(json.dumps(data, indent=2))
        return 0
    s = data["summary"]
    print(f"cutframe Style Training Dashboard ({s['trained']}/{s['total']} Trained | {s['partially_trained']} Partial | {s['untrained']} Untrained | Avg: {s['average_score']}/100)")
    print("-" * 118)
    print(f"{'STYLE':26s} {'SUP':5s} {'REC':5s} {'STATUS':17s} {'SAFE?':17s} {'SCORE':7s} {'SHEETS':21s} {'UPDATED':10s}")
    print("-" * 118)
    for r in data["builtin_styles"]:
        print(
            f"{r['slug']:26s} {r['supports']:5s} {r['recommended']:5s} {r['status']:17s} {r['safe_to_use']:17s} {r['score']:3d}/100 {_format_sheets_cell(r):21s} {r['last_updated']:10s}"
        )
    if data["memory_styles"]:
        print("-" * 118)
        print(f"Personal MEMORY Styles ({len(data['memory_styles'])}):")
        for r in data["memory_styles"]:
            print(
                f"{r['slug']:26s} {r['supports']:5s} {r['recommended']:5s} {r['status']:17s} {r['safe_to_use']:17s} {r['score']:3d}/100 {_format_sheets_cell(r):21s} {r['last_updated']:10s}"
            )
    return 0


def cmd_sync_dashboard(args):
    data = build_dashboard_data()
    md = render_dashboard_markdown(data)
    mode = get_mode()
    if mode == "DEV" or args.force:
        dest = os.path.join(_library_dir("video-design-styles"), "TRAINING-DASHBOARD.md")
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as fh:
            fh.write(md)
        out = {"ok": True, "mode": mode, "path": dest, "summary": data["summary"]}
        print(json.dumps(out, indent=2) if args.json else f"[OK] Synced TRAINING-DASHBOARD.md -> {dest} ({data['summary']['trained']}/{data['summary']['total']} trained)")
        return 0

    mem_base = _pick_writable_memory("video-design-styles")
    if not mem_base:
        print("[WARN] Read-only environment; use `dashboard` to inspect scores in stdout.", file=sys.stderr)
        return 3
    dest = os.path.join(mem_base, "TRAINING-DASHBOARD.md")
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(md)
    out = {"ok": True, "mode": "MEMORY", "path": dest, "summary": data["summary"]}
    print(json.dumps(out, indent=2) if args.json else f"[OK] Synced personal TRAINING-DASHBOARD.md (MEMORY) -> {dest}")
    return 0


def cmd_list(args):
    data = {
        "mode": get_mode(),
        "video_design_styles": _list_builtin_styles(),
        "script_frameworks": _list_builtin_frameworks(),
        "memory_styles": _list_memory("video-design-styles"),
        "memory_frameworks": _list_memory("script-frameworks"),
    }
    if args.json:
        print(json.dumps(data, indent=2))
        return 0
    print(f"Active Training Mode: {data['mode']}")
    print(f"Built-in Video Design Styles ({len(data['video_design_styles'])}):")
    for item in data["video_design_styles"]:
        print(f"  - {item['name']} ({item['sheets']} ref sheet(s))")
    print(f"Built-in Script Frameworks ({len(data['script_frameworks'])}):")
    for item in data["script_frameworks"]:
        print(f"  - {item['name']}")
    return 0


def cmd_read(args):
    slug = _slugify(args.name)
    if args.kind == "framework":
        pool = _list_memory("script-frameworks") + _list_builtin_frameworks()
    else:
        pool = _list_memory("video-design-styles") + _list_builtin_styles()
    for item in pool:
        if item["name"] in (slug, f"{slug}-mine"):
            with open(item["path"], "r", encoding="utf-8-sig") as fh:
                print(fh.read())
            return 0
    print(f"[FAIL] {args.kind} not found: {slug}", file=sys.stderr)
    return 2


def cmd_save(args):
    if not os.path.isfile(args.file):
        print(f"[FAIL] Draft file not found: {args.file}", file=sys.stderr)
        return 2
    slug = _slugify(args.name)
    sub = "script-frameworks" if args.kind == "framework" else "video-design-styles"
    mode = get_mode()

    if mode == "DEV":
        bdir = _library_dir(sub)
        os.makedirs(bdir, exist_ok=True)
        final_slug = slug
        dest = os.path.join(bdir, f"{final_slug}.md")
        sheets_root = _library_dir("video-design-sheets")
    else:
        existing_builtins = {i["name"] for i in (_list_builtin_frameworks() if args.kind == "framework" else _list_builtin_styles())}
        final_slug = f"{slug}-mine" if slug in existing_builtins and not slug.endswith("-mine") else slug
        mem_base = _pick_writable_memory(sub)
        if not mem_base:
            print("[WARN] Read-only sandbox; offer the draft .md file directly as a chat download.", file=sys.stderr)
            return 3
        dest = os.path.join(mem_base, sub, f"{final_slug}.md")
        sheets_root = os.path.join(mem_base, "video-design-sheets")

    diff_report = None
    backup_path = None
    disclaimer = None

    if args.kind == "style" and os.path.isfile(dest):
        existing_text = open(dest, "r", encoding="utf-8-sig").read()
        cand_text = open(args.file, "r", encoding="utf-8-sig").read()
        diff_report = compare_style_quality(final_slug, existing_text, cand_text, sheets_root)
        if diff_report["verdict"] == "regression" and not args.force_downgrade:
            payload = {
                "ok": False,
                "blocked": True,
                "code": "REGRESSION_BLOCKED",
                "mode": mode,
                "name": final_slug,
                "diff": diff_report,
                "message": "Upgrade blocked: candidate reduces style quality vs existing version. Warn user and only pass --force-downgrade --reason '...' if explicitly overridden.",
            }
            if args.json:
                print(json.dumps(payload, indent=2))
            else:
                print(f"[BLOCKED] Non-regression gate refused overwriting '{final_slug}':", file=sys.stderr)
                for r in diff_report["regressions"]:
                    print(f"  - {r}", file=sys.stderr)
                print("  Use --force-downgrade --reason \"<explicit user override>\" ONLY if user insists.", file=sys.stderr)
            return 4

        if diff_report["verdict"] == "regression" and args.force_downgrade:
            reason = (args.reason or "").strip() or "Explicit user override requested despite quality regression warning."
            disclaimer = f"DISCLAIMER: Forced downgrade applied by user override ({reason}). Previous version preserved in backup snapshot."

        backup_path = _create_backup(
            final_slug,
            mode,
            dest,
            os.path.join(sheets_root, final_slug),
            meta_extra={"diff": diff_report, "override_disclaimer": disclaimer},
        )

    shutil.copyfile(args.file, dest)
    payload = {
        "ok": True,
        "mode": mode,
        "kind": args.kind,
        "name": final_slug,
        "path": dest,
        "backup": backup_path,
        "verdict": diff_report["verdict"] if diff_report else "new",
        "override_disclaimer": disclaimer,
    }
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"[OK] Saved {args.kind} ({mode}) -> {dest}")
        if backup_path:
            print(f"[OK] Previous snapshot saved -> {backup_path}")
        if disclaimer:
            print(f"[WARN] {disclaimer}")
    return 0


def cmd_rollback(args):
    slug = _slugify(args.name)
    mode = get_mode()
    broot = _backup_root(mode)
    if not broot:
        print("[FAIL] No writable backup directory found.", file=sys.stderr)
        return 3
    sdir = os.path.join(broot, slug)
    if not os.path.isdir(sdir):
        print(f"[FAIL] No backup snapshots found for style: {slug}", file=sys.stderr)
        return 2

    snaps = sorted(d for d in os.listdir(sdir) if os.path.isdir(os.path.join(sdir, d)))
    if not snaps:
        print(f"[FAIL] No backup snapshots found for style: {slug}", file=sys.stderr)
        return 2

    chosen = args.snapshot if args.snapshot else snaps[-1]
    snap_path = os.path.join(sdir, chosen)
    meta_path = os.path.join(snap_path, "meta.json")
    md_bak = os.path.join(snap_path, f"{slug}.md")
    if not os.path.isfile(md_bak):
        print(f"[FAIL] Snapshot missing style markdown: {md_bak}", file=sys.stderr)
        return 2

    target_md = None
    target_sheets = None
    if os.path.isfile(meta_path):
        meta = json.load(open(meta_path, "r", encoding="utf-8-sig"))
        target_md = meta.get("original_md")
        target_sheets = meta.get("sheets_dir")
    if not target_md:
        target_md = os.path.join(_library_dir("video-design-styles"), f"{slug}.md") if mode == "DEV" else os.path.join(_pick_writable_memory("video-design-styles") or "", "video-design-styles", f"{slug}.md")

    os.makedirs(os.path.dirname(target_md), exist_ok=True)
    shutil.copyfile(md_bak, target_md)
    man_bak = os.path.join(snap_path, "manifest.json")
    if target_sheets and os.path.isfile(man_bak):
        os.makedirs(target_sheets, exist_ok=True)
        shutil.copyfile(man_bak, os.path.join(target_sheets, "manifest.json"))

    payload = {"ok": True, "slug": slug, "restored_snapshot": chosen, "path": target_md}
    print(json.dumps(payload, indent=2) if args.json else f"[OK] Rolled back '{slug}' to snapshot {chosen} -> {target_md}")
    return 0


def cmd_add_sheet(args):
    if not os.path.isfile(args.sheet):
        print(f"[FAIL] Sheet image not found: {args.sheet}", file=sys.stderr)
        return 2

    img_check = {"checked": False, "ok": True}
    if not args.skip_image_check:
        img_check = _validate_sheet_image(args.sheet)
        if not img_check.get("ok", True):
            payload = {"ok": False, "code": "IMAGE_HYGIENE_FAILED", "check": img_check}
            if args.json:
                print(json.dumps(payload, indent=2))
            else:
                print(f"[FAIL] Sheet image hygiene check failed for {args.sheet}:", file=sys.stderr)
                for iss in img_check.get("issues", [img_check.get("error", "invalid image")]):
                    print(f"  - {iss}", file=sys.stderr)
            return 2

    slug = _slugify(args.name)
    mode = get_mode()

    if mode == "DEV":
        target_dir = os.path.join(_library_dir("video-design-sheets"), slug)
    else:
        mem_base = _pick_writable_memory("video-design-sheets")
        if not mem_base:
            print("[WARN] Read-only environment; return the contact sheet to the user directly.", file=sys.stderr)
            return 3
        target_dir = os.path.join(mem_base, "video-design-sheets", slug)

    os.makedirs(target_dir, exist_ok=True)
    digest = _sha256_file(args.sheet)
    manifest_path = os.path.join(target_dir, "manifest.json")
    manifest = {"style": slug, "sheets": []}
    if os.path.isfile(manifest_path):
        try:
            with open(manifest_path, "r", encoding="utf-8-sig") as fh:
                manifest = json.load(fh)
        except Exception:
            manifest = {"style": slug, "sheets": []}

    for entry in manifest.get("sheets", []):
        if entry.get("sha256") == digest:
            msg = {"ok": True, "duplicate": True, "path": os.path.join(target_dir, entry["file"]), "total": len(manifest["sheets"])}
            print(json.dumps(msg, indent=2) if args.json else f"[OK] Duplicate sheet skipped ({entry['file']})")
            return 0

    next_num = len(manifest.get("sheets", [])) + 1
    ext = os.path.splitext(args.sheet)[1].lower()
    if ext not in (".jpg", ".jpeg", ".png"):
        ext = ".jpg"
    fname = f"sheet_{next_num:02d}{ext}"
    dest = os.path.join(target_dir, fname)
    shutil.copyfile(args.sheet, dest)

    manifest.setdefault("sheets", []).append({
        "file": fname,
        "kind": args.kind,
        "sha256": digest,
        "label": args.label or f"Reference Sheet {next_num:02d}",
        "note": "Study reference only — never copy third-party logos, handles, or artwork." if args.kind == "real-video-study" else "Original cutframe synthetic visual blueprint.",
        "added_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    })
    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)

    msg = {"ok": True, "duplicate": False, "mode": mode, "kind": args.kind, "path": dest, "total": len(manifest["sheets"]), "image_check": img_check}
    print(json.dumps(msg, indent=2) if args.json else f"[OK] Stored {args.kind} sheet #{next_num:02d} ({mode}) -> {dest}")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Cutframe DEV vs MEMORY persistence, non-regression guard, rollback, and training dashboard.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_mode = sub.add_parser("mode", help="Show active training save mode (DEV or MEMORY).")
    p_mode.add_argument("--json", action="store_true")

    p_edev = sub.add_parser("ensure-dev", help="Auto-enable DEV mode in writable repo or fall back cleanly to MEMORY/CHAT_DOWNLOAD.")
    p_edev.add_argument("--json", action="store_true")

    p_col = sub.add_parser("check-collision", help="Check whether a proposed new style collides with existing slugs/aliases.")
    p_col.add_argument("--name", required=True)
    p_col.add_argument("--aliases", nargs="*", default=[])
    p_col.add_argument("--json", action="store_true")

    p_diff = sub.add_parser("diff", help="Compare a candidate style draft against existing version across 6 objective quality metrics.")
    p_diff.add_argument("--name", required=True)
    p_diff.add_argument("--file", required=True)
    p_diff.add_argument("--kind", choices=["style", "framework"], default="style")
    p_diff.add_argument("--json", action="store_true")

    p_list = sub.add_parser("list", help="List built-in and memory video design styles & script frameworks.")
    p_list.add_argument("--json", action="store_true")

    p_read = sub.add_parser("read", help="Print a video design style or script framework by slug.")
    p_read.add_argument("--name", required=True)
    p_read.add_argument("--kind", choices=["style", "framework"], default="style")

    p_save = sub.add_parser("save", help="Save a trained video design style or script framework (with strict non-regression guard & snapshot).")
    p_save.add_argument("--file", required=True)
    p_save.add_argument("--name", required=True)
    p_save.add_argument("--kind", choices=["style", "framework"], default="style")
    p_save.add_argument("--force-downgrade", action="store_true", help="Override non-regression block ONLY when user explicitly insists.")
    p_save.add_argument("--reason", help="Explicit user override reason logged with downgrade disclaimer.")
    p_save.add_argument("--json", action="store_true")

    p_rb = sub.add_parser("rollback", help="Restore a style to its latest (or specified) pre-upgrade backup snapshot.")
    p_rb.add_argument("--name", required=True)
    p_rb.add_argument("--snapshot", help="Optional specific backup timestamp directory name.")
    p_rb.add_argument("--json", action="store_true")

    p_sheet = sub.add_parser("add-sheet", help="Store a validated, deduplicated synthetic or real-video reference contact sheet.")
    p_sheet.add_argument("--name", required=True)
    p_sheet.add_argument("--sheet", required=True)
    p_sheet.add_argument("--kind", choices=["synthetic-blueprint", "real-video-study", "reference"], default="reference")
    p_sheet.add_argument("--label")
    p_sheet.add_argument("--skip-image-check", action="store_true")
    p_sheet.add_argument("--json", action="store_true")

    p_dash = sub.add_parser("dashboard", help="Print the live video design training score and readiness dashboard.")
    p_dash.add_argument("--json", action="store_true")

    p_sync = sub.add_parser("sync-dashboard", help="Regenerate TRAINING-DASHBOARD.md with current scores, status, and dates.")
    p_sync.add_argument("--force", action="store_true", help="Write repo TRAINING-DASHBOARD.md even when DEV mode is off.")
    p_sync.add_argument("--json", action="store_true")

    args = ap.parse_args()
    handlers = {
        "mode": cmd_mode,
        "ensure-dev": cmd_ensure_dev,
        "check-collision": cmd_check_collision,
        "diff": cmd_diff,
        "list": cmd_list,
        "read": cmd_read,
        "save": cmd_save,
        "rollback": cmd_rollback,
        "add-sheet": cmd_add_sheet,
        "dashboard": cmd_dashboard,
        "sync-dashboard": cmd_sync_dashboard,
    }
    return handlers[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
