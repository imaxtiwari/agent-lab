#!/usr/bin/env bash
set -euo pipefail
brew install gh azure-cli opencode 2>/dev/null || brew install gh azure-cli
gh auth login
az login
mkdir -p "$HOME/bin"
cp "$(dirname "$0")/agents" "$HOME/bin/agents"
chmod +x "$HOME/bin/agents"
grep -q 'HOME/bin' "$HOME/.zshrc" || echo 'export PATH="$HOME/bin:$PATH"' >> "$HOME/.zshrc"
echo "Done. Open a new terminal, run: agents"
