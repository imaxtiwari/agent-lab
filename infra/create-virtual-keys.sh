#!/usr/bin/env bash
# Create one LiteLLM virtual key per persona, each with a monthly budget cap.
# Needs the master key: export LITELLM_MASTER_KEY first (from your password manager).
set -euo pipefail
PROXY="https://litellm-proxy.wonderfulfield-819ee165.centralindia.azurecontainerapps.io"
: "${LITELLM_MASTER_KEY:?export LITELLM_MASTER_KEY first}"

make_key() {
  local persona="$1" budget="$2"
  curl -s -X POST "$PROXY/key/generate" \
    -H "Authorization: Bearer $LITELLM_MASTER_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"key_alias\":\"$persona\",\"models\":[\"$persona\"],\"max_budget\":$budget,\"budget_duration\":\"30d\"}" \
    | python3 -c "import json,sys; print(json.load(sys.stdin)['key'])"
}

echo "Add each key to GitHub repo secrets with the name shown. Shown once."
echo "LITELLM_KEY_KABIR=$(make_key kabir 30)"
echo "LITELLM_KEY_JACOB=$(make_key jacob 30)"
echo "LITELLM_KEY_SARA=$(make_key sara 15)"
echo "LITELLM_KEY_TARA=$(make_key tara 10)"
echo "LITELLM_KEY_PRIYA=$(make_key priya 20)"
