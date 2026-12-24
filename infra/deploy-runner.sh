#!/usr/bin/env bash
# Phase 2c: self-hosted runner as a Container Apps Job with KEDA scaling.
# Needs a GitHub PAT: export GITHUB_PAT first (fine-grained, agent-lab only,
# Actions read/write, Administration read/write for runner registration).
set -euo pipefail
RG="${RG:-agent-lab-rg}"
LOCATION="${LOCATION:-centralindia}"
ENV_NAME="${ENV_NAME:-agent-lab-env}"
: "${GITHUB_PAT:?export GITHUB_PAT first}"

ACR=$(az acr list --resource-group "$RG" --query "[0].name" -o tsv)
echo "Building runner image in $ACR"
az acr build --registry "$ACR" --image github-runner:latest infra/runner --output none
ACR_USER=$(az acr credential show --name "$ACR" --query username -o tsv)
ACR_PASS=$(az acr credential show --name "$ACR" --query "passwords[0].value" -o tsv)

echo "Creating runner job"
az containerapp job create \
  --name github-runner --resource-group "$RG" --environment "$ENV_NAME" \
  --trigger-type Event --replica-timeout 3600 --replica-retry-limit 0 \
  --parallelism 1 --replica-completion-count 1 \
  --image "$ACR.azurecr.io/github-runner:latest" \
  --registry-server "$ACR.azurecr.io" \
  --registry-username "$ACR_USER" --registry-password "$ACR_PASS" \
  --cpu 1.0 --memory 2.0Gi \
  --secrets github-pat="$GITHUB_PAT" \
  --env-vars GITHUB_PAT=secretref:github-pat GITHUB_REPO=imaxtiwari/agent-lab \
  --scale-rule-name github-runner \
  --scale-rule-type github-runner \
  --scale-rule-metadata "owner=imaxtiwari" "runnerScope=repo" "repos=agent-lab" "labels=self-hosted,azure" \
  --scale-rule-auth "personalAccessToken=github-pat" \
  --output none
echo "Done. Runner job scales from zero when a job queues for labels self-hosted,azure."
