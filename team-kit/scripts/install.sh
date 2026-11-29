#!/usr/bin/env bash
# Install Content Team Kit skills into Claude Code.
# Usage: install.sh [--project DIR] [skill-name ...]
set -euo pipefail
KIT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$HOME/.claude/skills"
if [[ "${1:-}" == "--project" ]]; then
  [[ -n "${2:-}" ]] || { echo "Usage: install.sh --project DIR [skill ...]"; exit 1; }
  DEST="$2/.claude/skills"; shift 2
fi
mkdir -p "$DEST"
if [[ $# -gt 0 ]]; then SKILLS=("$@"); else
  SKILLS=(); for d in "$KIT_DIR"/skills/*/; do SKILLS+=("$(basename "$d")"); done
fi
for s in "${SKILLS[@]}"; do
  src="$KIT_DIR/skills/$s"
  [[ -f "$src/SKILL.md" ]] || { echo "skip: $s (no SKILL.md)"; continue; }
  rm -rf "${DEST:?}/$s" && cp -r "$src" "$DEST/$s"
  echo "installed: $s -> $DEST/$s"
done
echo "Done. Restart Claude Code (or start a new session) to load new skills."
