#!/usr/bin/env bash
# 安装 AI 影视创作套件到 ~/.workbuddy/skills/（已存在先备份）
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
DEST="${HOME}/.workbuddy/skills"
STAMP="$(date +%Y%m%d-%H%M%S)"
BACKUP="${HOME}/.workbuddy/skill-backups/skill-movie-${STAMP}"
mkdir -p "$DEST"
installed=0; updated=0; skipped=0
for d in "$SRC"/*/; do
  [ -f "$d/SKILL.md" ] || continue
  name="$(basename "$d")"
  tgt="$DEST/$name"
  if [ -e "$tgt" ]; then
    if [ "${FORCE:-}" != "1" ]; then echo "Skip existing: $name"; skipped=$((skipped+1)); continue; fi
    mkdir -p "$BACKUP"
    cp -r "$tgt" "$BACKUP/$name"
    rm -rf "$tgt"
    updated=$((updated+1))
  fi
  cp -r "$d" "$tgt"
  installed=$((installed+1))
  echo "Installed: $name"
done
echo "Installed: $installed; updated: $updated; skipped: $skipped"
echo "Entrypoint: director-workflow-70"
