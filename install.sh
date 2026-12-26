#!/usr/bin/env bash
# 安装到 ~/.workbuddy/skills/。默认跳过已有项，FORCE=1 时备份后更新。
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd -P)"
DEST="${HOME}/.workbuddy/skills"
STAMP="$(date +%Y%m%d-%H%M%S)"
BACKUP="$HOME/.workbuddy/skill-backups/skill-movie-$STAMP-$$"
mkdir -p "$DEST"
DEST="$(cd "$DEST" && pwd -P)"
if [[ "$DEST/" == "$SRC/"* || "$SRC/" == "$DEST/"* ]]; then
  echo "Choose an install directory outside the source tree." >&2
  exit 1
fi
installed=0; updated=0; skipped=0
for d in "$SRC"/*/; do
  [ -f "$d/SKILL.md" ] || continue
  name="$(basename "$d")"
  tgt="$DEST/$name"
  if [ -e "$tgt" ] || [ -L "$tgt" ]; then
    if [ "${FORCE:-}" != "1" ]; then echo "Skip existing: $name"; skipped=$((skipped+1)); continue; fi
    if [ ! -d "$tgt" ] || [ -L "$tgt" ] || [ -e "$BACKUP/$name" ]; then
      echo "Refusing to replace file, link, or existing backup: $name" >&2
      exit 1
    fi
    mkdir -p "$BACKUP"
    mv "$tgt" "$BACKUP/$name"
    updated=$((updated+1))
  fi
  cp -r "$d" "$tgt"
  installed=$((installed+1))
  echo "Installed: $name"
done
echo "Installed: $installed; updated: $updated; skipped: $skipped"
echo "Entrypoint: director-workflow-70"
