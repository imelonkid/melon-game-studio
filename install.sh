#!/bin/sh
set -eu
source_dir=$(cd "$(dirname "$0")" && pwd)/skills/melon-game-init
for base in "${CODEX_HOME:-$HOME/.codex}" "${CLAUDE_CONFIG_DIR:-$HOME/.claude}" "$HOME/.gemini/config"; do
  dest="$base/skills/melon-game-init"
  mkdir -p "$base/skills"
  if [ -L "$dest" ] && [ "$(readlink "$dest")" = "$source_dir" ]; then continue; fi
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    echo "保留已有路径 $dest" >&2
    exit 1
  fi
  ln -s "$source_dir" "$dest"
  echo "已链接 $dest"
done
