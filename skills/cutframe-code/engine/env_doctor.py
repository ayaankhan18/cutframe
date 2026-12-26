#!/usr/bin/env python3
"""
env_doctor.py — Cross-Platform Prerequisite Checker & Auto-Bootstrap (`cutframe`)

Checks (and optionally idempotently installs with --ensure) all Cutframe runtime tools:
  - Node.js >= 22 + npx + hyperframes CLI
  - chrome-headless-shell (HYPERFRAMES_BROWSER_PATH; warns against system Chrome)
  - FFmpeg & FFprobe
  - Whisper backend (faster-whisper preferred, openai-whisper fallback)
  - edge-tts (local-first default voiceover)
  - Pillow / OpenCV (frame contact sheet & palette fallback)
"""

import argparse
import glob
import importlib.util
import json
import os
import platform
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


CORE_DEPENDENCY_REPOS = {
    "hyperframes": "https://github.com/heygen-com/hyperframes",
    "ffmpeg": "https://github.com/FFmpeg/FFmpeg",
    "imageio_ffmpeg": "https://github.com/imageio/imageio-ffmpeg",
    "faster_whisper": "https://github.com/SYSTRAN/faster-whisper",
    "openai_whisper": "https://github.com/openai/whisper",
}


def _run(cmd, timeout=30):
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            shell=False,
        )
        return proc.returncode, (proc.stdout or "").strip(), (proc.stderr or "").strip()
    except FileNotFoundError:
        return 127, "", "not found"
    except subprocess.TimeoutExpired:
        return 124, "", "timeout"
    except Exception as exc:
        return 1, "", str(exc)


def _find_node():
    candidates = []
    which_node = shutil.which("node")
    if which_node:
        candidates.append(which_node)
    home = os.path.expanduser("~")
    for extra in (
        os.path.join(home, ".local", "node22", "bin", "node"),
        os.path.join(home, ".nvm", "current", "bin", "node"),
        r"C:\Program Files\nodejs\node.exe",
    ):
        if os.path.isfile(extra) and extra not in candidates:
            candidates.append(extra)
    for path in candidates:
        rc, out, _ = _run([path, "--version"], timeout=10)
        if rc == 0 and out:
            m = re.search(r"v?(\d+)\.(\d+)\.(\d+)", out)
            major = int(m.group(1)) if m else 0
            return {
                "installed": True,
                "path": path,
                "version": out,
                "major": major,
                "ok": major >= 22,
            }
    return {"installed": False, "path": None, "version": None, "major": 0, "ok": False}


def _find_headless_shell():
    env_path = os.environ.get("HYPERFRAMES_BROWSER_PATH", "").strip()
    warning = None
    if env_path and os.path.isfile(env_path):
        base = os.path.basename(env_path).lower()
        if "headless-shell" not in base:
            warning = (
                "HYPERFRAMES_BROWSER_PATH points to a non-headless-shell binary; "
                "system Chrome can fail on 127.0.0.1 with ERR_BLOCKED_BY_ADMINISTRATOR."
            )
        return {"installed": True, "path": env_path, "source": "env", "warning": warning}

    home = os.path.expanduser("~")
    exe_names = ["chrome-headless-shell.exe", "chrome-headless-shell"]
    search_roots = [
        os.path.join(home, ".cache", "hf-browser"),
        os.path.join(home, ".cache", "puppeteer"),
        os.path.join(home, ".cache", "ms-playwright"),
    ]
    local_app = os.environ.get("LOCALAPPDATA", "")
    if local_app:
        search_roots.extend([
            os.path.join(local_app, "hf-browser"),
            os.path.join(local_app, "ms-playwright"),
        ])

    for root in search_roots:
        if not os.path.isdir(root):
            continue
        for exe in exe_names:
            matches = glob.glob(os.path.join(root, "**", exe), recursive=True)
            for match in matches:
                if os.path.isfile(match):
                    return {"installed": True, "path": match, "source": "cache", "warning": None}

    return {"installed": False, "path": None, "source": None, "warning": None}


def _find_ffmpeg():
    ff = shutil.which("ffmpeg")
    fp = shutil.which("ffprobe")
    source = "system" if ff else None
    if not ff:
        try:
            import imageio_ffmpeg  # type: ignore

            ff = imageio_ffmpeg.get_ffmpeg_exe()
            source = "imageio-ffmpeg"
        except Exception:
            ff = None
    return {
        "ffmpeg_installed": bool(ff),
        "ffmpeg_path": ff,
        "ffprobe_installed": bool(fp),
        "ffprobe_path": fp,
        "source": source,
    }


def _has_module(name):
    return importlib.util.find_spec(name) is not None


def _check_hyperframes(node_info):
    npx = shutil.which("npx")
    if not npx and node_info.get("path"):
        cand = os.path.join(os.path.dirname(node_info["path"]), "npx.cmd" if os.name == "nt" else "npx")
        if os.path.isfile(cand):
            npx = cand
    hf_bin = shutil.which("hyperframes")
    return {
        "npx_path": npx,
        "global_cli": hf_bin,
        "ready": bool(npx and node_info.get("ok")),
    }


def inspect_environment():
    node_info = _find_node()
    hf_info = _check_hyperframes(node_info)
    browser_info = _find_headless_shell()
    ff_info = _find_ffmpeg()
    faster_w = _has_module("faster_whisper")
    openai_w = _has_module("whisper")
    edge_tts_ok = _has_module("edge_tts")
    pil_ok = _has_module("PIL")
    cv2_ok = _has_module("cv2")

    missing = []
    hints = []
    sys_os = platform.system().lower()

    if not node_info["ok"]:
        missing.append("node>=22")
        if sys_os == "windows":
            hints.append("winget install OpenJS.NodeJS.LTS")
        elif sys_os == "darwin":
            hints.append("brew install node@22")
        else:
            hints.append("Install Node 22+ into $HOME/.local/node22/bin and add to PATH")

    if not browser_info["installed"]:
        missing.append("chrome-headless-shell")
        hints.append("npx --yes hyperframes@latest check  (downloads chrome-headless-shell into ~/.cache/hf-browser)")

    if not ff_info["ffmpeg_installed"]:
        missing.append("ffmpeg")
        if sys_os == "windows":
            hints.append("winget install Gyan.FFmpeg  (or: pip install imageio-ffmpeg)")
        elif sys_os == "darwin":
            hints.append("brew install ffmpeg")
        else:
            hints.append("sudo apt-get install -y ffmpeg  (or: pip install imageio-ffmpeg)")

    if not (faster_w or openai_w):
        missing.append("whisper (faster-whisper or openai-whisper)")
        hints.append(f"{sys.executable} -m pip install faster-whisper")

    if not edge_tts_ok:
        missing.append("edge-tts")
        hints.append(f"{sys.executable} -m pip install edge-tts")

    if not pil_ok:
        missing.append("Pillow")
        hints.append(f"{sys.executable} -m pip install Pillow")

    return {
        "os": platform.system(),
        "python": sys.version.split()[0],
        "node": node_info,
        "hyperframes": hf_info,
        "browser": browser_info,
        "ffmpeg": ff_info,
        "python_packages": {
            "faster_whisper": faster_w,
            "openai_whisper": openai_w,
            "whisper_backend": "faster-whisper" if faster_w else ("openai-whisper" if openai_w else None),
            "edge_tts": edge_tts_ok,
            "pillow": pil_ok,
            "opencv": cv2_ok,
        },
        "ready_for_render": bool(
            node_info["ok"]
            and hf_info["ready"]
            and browser_info["installed"]
            and ff_info["ffmpeg_installed"]
            and (faster_w or openai_w)
            and edge_tts_ok
        ),
        "missing": missing,
        "install_hints": hints,
        "core_repos": CORE_DEPENDENCY_REPOS,
    }


def _pip_install(packages):
    if not packages:
        return {"attempted": [], "ok": True, "detail": "already installed"}
    cmd = [sys.executable, "-m", "pip", "install", "--quiet"] + packages
    rc, out, err = _run(cmd, timeout=300)
    if rc != 0 and "externally-managed-environment" in (err + out).lower():
        cmd_bsp = [sys.executable, "-m", "pip", "install", "--quiet", "--break-system-packages"] + packages
        rc, out, err = _run(cmd_bsp, timeout=300)
    return {"attempted": packages, "ok": rc == 0, "detail": (err or out or "ok")[:400]}


def ensure_prerequisites(report):
    actions = []
    pkgs_needed = []
    pp = report["python_packages"]
    if not (pp["faster_whisper"] or pp["openai_whisper"]):
        pkgs_needed.append("faster-whisper")
    if not pp["edge_tts"]:
        pkgs_needed.append("edge-tts")
    if not pp["pillow"]:
        pkgs_needed.append("Pillow")
    if not report["ffmpeg"]["ffmpeg_installed"]:
        pkgs_needed.append("imageio-ffmpeg")

    if pkgs_needed:
        res = _pip_install(pkgs_needed)
        actions.append({"step": "pip_install", **res})

    if report["node"]["ok"] and report["hyperframes"]["npx_path"] and not report["browser"]["installed"]:
        npx = report["hyperframes"]["npx_path"]
        rc, out, err = _run([npx, "--yes", "hyperframes@latest", "--version"], timeout=120)
        actions.append({
            "step": "hyperframes_bootstrap",
            "ok": rc == 0,
            "detail": (out or err or "checked")[:300],
        })
    return actions


def main():
    ap = argparse.ArgumentParser(description="Cutframe cross-platform prerequisite doctor & auto-bootstrapper.")
    ap.add_argument("--json", action="store_true", help="Print machine-readable JSON status report.")
    ap.add_argument("--print-browser", action="store_true", help="Print discovered chrome-headless-shell path only.")
    ap.add_argument(
        "--ensure",
        action="store_true",
        help="Idempotently install missing Python/HyperFrames prerequisites without reinstalling existing tools.",
    )
    args = ap.parse_args()

    report = inspect_environment()
    if args.ensure:
        actions = ensure_prerequisites(report)
        report = inspect_environment()
        report["bootstrap_actions"] = actions

    if args.print_browser:
        bpath = report["browser"].get("path") or ""
        if bpath:
            print(bpath)
            return 0
        print("[WARN] chrome-headless-shell not found yet.", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    print("================================================================")
    print("  CUTFRAME — ENVIRONMENT DOCTOR")
    print("================================================================")
    n = report["node"]
    print(f"• Node.js (>=22)        : {'OK' if n['ok'] else 'MISSING/OLD'} ({n.get('version') or 'not found'})")
    b = report["browser"]
    print(f"• chrome-headless-shell : {'OK' if b['installed'] else 'MISSING'} ({b.get('path') or 'not found'})")
    if b.get("warning"):
        print(f"  [WARN] {b['warning']}")
    f = report["ffmpeg"]
    print(f"• FFmpeg / FFprobe      : {'OK' if f['ffmpeg_installed'] else 'MISSING'} ({f.get('ffmpeg_path') or 'not found'})")
    p = report["python_packages"]
    print(f"• Whisper Backend       : {p['whisper_backend'] or 'MISSING'}")
    print(f"• edge-tts (Default)    : {'OK' if p['edge_tts'] else 'MISSING'}")
    print(f"• Pillow / OpenCV       : PIL={'OK' if p['pillow'] else 'MISSING'} | cv2={'OK' if p['opencv'] else 'MISSING'}")
    if report["missing"]:
        print("----------------------------------------------------------------")
        print("Missing / Action Needed :")
        for hint in report["install_hints"]:
            print(f"  -> {hint}")
        print("Official Core Repos     :")
        for k, url in CORE_DEPENDENCY_REPOS.items():
            print(f"  - {k}: {url}")
    else:
        print("----------------------------------------------------------------")
        print("[OK] All Cutframe prerequisites are ready.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
