#!/usr/bin/env bash
# install.sh - install all 7 cutframe Tier A standalone skills AND sync shared library/ & platforms/ to ~/.cutframe/.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS=(cutframe-planner cutframe-script cutframe-audio cutframe-code cutframe-ai cutframe-audit cutframe-polish)
MODE=copy
TARGETS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --link) MODE=link ;;
    --all) TARGETS=(agents claude antigravity gemini cursor) ;;
    --project) TARGETS+=(project) ;;
    agents|claude|antigravity|gemini|cursor) TARGETS+=("$1") ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
  shift
done
[ ${#TARGETS[@]} -eq 0 ] && TARGETS=(agents)

# Sync shared base library/ and platforms/ into ~/.cutframe/ so globally installed skills always resolve them
SHARED_HOME="$HOME/.cutframe"
mkdir -p "$SHARED_HOME"
for shared in library platforms; do
  if [ -d "$ROOT/$shared" ]; then
    rm -rf "$SHARED_HOME/$shared"
    if [ "$MODE" = link ]; then ln -s "$ROOT/$shared" "$SHARED_HOME/$shared"; else cp -R "$ROOT/$shared" "$SHARED_HOME/$shared"; fi
    echo "synced shared ($MODE) -> $SHARED_HOME/$shared"
  fi
done

dest_for() {
  case "$1" in
    agents)      echo "$HOME/.agents/skills" ;;
    claude)      echo "$HOME/.claude/skills" ;;
    antigravity) echo "$HOME/.gemini/config/skills" ;;
    gemini)      echo "$HOME/.gemini/skills" ;;
    cursor)      echo "$HOME/.cursor/skills" ;;
    project)     echo "$PWD/.agents/skills" ;;
  esac
}
for t in "${TARGETS[@]}"; do
  base="$(dest_for "$t")"
  mkdir -p "$base"
  for s in "${SKILLS[@]}"; do
    src="$ROOT/skills/$s"
    dest="$base/$s"
    if [ -e "$dest" ] || [ -L "$dest" ]; then rm -rf "$dest"; fi
    if [ "$MODE" = link ]; then ln -s "$src" "$dest"; else cp -R "$src" "$dest"; fi
    echo "installed ($MODE) -> $dest"
  done
done
