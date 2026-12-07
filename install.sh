#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$SCRIPT_DIR/skill/researchagent-review"
DST="$HOME/.agents/skills/researchagent-review"
mkdir -p "$(dirname "$DST")"
rm -rf "$DST"
cp -R "$SRC" "$DST"
echo "[OK] Installed ProfessorReview (researchagent-review v12.3) -> $DST"
if [[ "${1:-}" == "--also-claude" ]]; then
  CLAUDE_DST="$HOME/.claude/skills/researchagent-review"
  mkdir -p "$(dirname "$CLAUDE_DST")"
  rm -rf "$CLAUDE_DST"
  cp -R "$SRC" "$CLAUDE_DST"
  echo "[OK] Installed ProfessorReview -> $CLAUDE_DST"
fi
