#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OLLAMA_DIR="$ROOT_DIR/exports/ollama"

usage() {
  cat <<EOF
Usage:
  ./scripts/install_ollama.sh <media/slug>   Install one personality (e.g. halo/black-box-late-era)
  ./scripts/install_ollama.sh <media>        Install all personalities in a media folder (e.g. halo)
  ./scripts/install_ollama.sh --all          Install all personalities

Optional:
  Rebuild exports first with a different base model:
    python3 scripts/export.py --base-model qwen2.5:14b
EOF
}

if [[ $# -ne 1 ]]; then
  usage
  exit 1
fi

target="$1"

install_file() {
  local modelfile="$1"
  local name
  name="$(basename "$modelfile" .Modelfile)"
  echo "Creating Ollama model: $name"
  ollama create "$name" -f "$modelfile"
}

if [[ "$target" == "--all" ]]; then
  while IFS= read -r -d '' file; do
    install_file "$file"
  done < <(find "$OLLAMA_DIR" -name "*.Modelfile" -print0 | sort -z)
elif [[ -d "$OLLAMA_DIR/$target" ]]; then
  while IFS= read -r -d '' file; do
    install_file "$file"
  done < <(find "$OLLAMA_DIR/$target" -name "*.Modelfile" -print0 | sort -z)
elif [[ -f "$OLLAMA_DIR/$target.Modelfile" ]]; then
  install_file "$OLLAMA_DIR/$target.Modelfile"
else
  echo "Error: '$target' not found under $OLLAMA_DIR" >&2
  exit 1
fi
