#!/usr/bin/env bash
# Ephemeral GitHub Actions runner: registers, runs one job, exits.
set -euo pipefail
cd /actions-runner
TOKEN=$(curl -s -X POST \
  -H "Authorization: Bearer $GITHUB_PAT" \
  -H "Accept: application/vnd.github+json" \
  "https://api.github.com/repos/$GITHUB_REPO/actions/runners/registration-token" \
  | python3 -c "import json,sys; print(json.load(sys.stdin)['token'])")
./config.sh --url "https://github.com/$GITHUB_REPO" --token "$TOKEN" \
  --name "azure-runner-$HOSTNAME" --labels self-hosted,azure --ephemeral --unattended
./run.sh
