#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-antigravity}"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="${REPO_ROOT}/skills"

copy_skills() {
  local dest="$1"
  mkdir -p "$dest"
  cp -R "${SKILLS_SRC}/"* "$dest/"
  echo "[+] Copied skills to ${dest}"
}

case "$TARGET" in
  antigravity|all)
    PLUGIN_DIR="${HOME}/.gemini/config/plugins/ctf-suite"
    mkdir -p "$PLUGIN_DIR"
    cp "${REPO_ROOT}/plugin.json" "${REPO_ROOT}/README.md" "${REPO_ROOT}/AGENTS.md" "${REPO_ROOT}/INSTALL_PROMPT.md" "${REPO_ROOT}/skills.claude-red.json" "$PLUGIN_DIR/"
    cp -R "${REPO_ROOT}/rules" "${REPO_ROOT}/skills" "${REPO_ROOT}/scripts" "$PLUGIN_DIR/"
    echo "[+] Installed Antigravity plugin at ${PLUGIN_DIR}"
    ;;
esac

if [[ "$TARGET" == "codex" || "$TARGET" == "all" ]]; then
  copy_skills "${HOME}/.codex/skills"
  cp "${REPO_ROOT}/AGENTS.md" "${HOME}/.codex/AGENTS.md"
  echo "[+] Installed Codex global AGENTS.md at ${HOME}/.codex/AGENTS.md"
fi

if [[ "$TARGET" == "claude" || "$TARGET" == "all" ]]; then
  copy_skills "${HOME}/.claude/skills"
fi

if [[ "$TARGET" == "agents" || "$TARGET" == "all" ]]; then
  copy_skills "$(pwd)/.agents/skills"
  cp "${REPO_ROOT}/AGENTS.md" "$(pwd)/AGENTS.md"
  echo "[+] Copied AGENTS.md to $(pwd)/AGENTS.md"
fi
