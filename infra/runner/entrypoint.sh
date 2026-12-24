#!/usr/bin/env bash
set -uo pipefail
cd /actions-runner
echo "Runner starting for $GITHUB_REPO"
RESP=$(curl -s -w "\n%{http_code}" -X POST \
  -H "Authorization: Bearer $GITHUB_PAT" \
  -H "Accept: application/vnd.github+json" \
  "https://api.github.com/repos/$GITHUB_REPO/actions/runners/registration-token")
CODE=$(echo "$RESP" | tail -1)
BODY=$(echo "$RESP" | head -n -1)
echo "Registration token HTTP status: $CODE"
if [ "$CODE" != "201" ]; then
  echo "Token request failed: $BODY"
  exit 1
fi
TOKEN=$(echo "$BODY" | python3 -c "import json,sys; print(json.load(sys.stdin)['token'])")
./config.sh --url "https://github.com/$GITHUB_REPO" --token "$TOKEN" \
  --name "azure-runner-$HOSTNAME" --labels self-hosted,azure --ephemeral --unattended || exit 1
echo "Runner registered, waiting for job"
./run.sh
