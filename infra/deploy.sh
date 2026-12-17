#!/usr/bin/env bash
# Phase 2 Azure deploy. Run once, signed in with az login.
# Fills placeholders first: subscription, resource group, registry.
# Secrets are passed as Container Apps secrets, never written to disk here.
set -euo pipefail

RG="${RG:-agent-lab-rg}"
LOCATION="${LOCATION:-centralindia}"
ACR="${ACR:?set ACR to your Azure Container Registry name}"
ENV_NAME="${ENV_NAME:-agent-lab-env}"

az group create --name "$RG" --location "$LOCATION"
az containerapp env create --name "$ENV_NAME" --resource-group "$RG" --location "$LOCATION"

# LiteLLM proxy: build, push, deploy. Scale 0 to 1, internal by default;
# expose externally only if GitHub-hosted runners must reach it, and then
# only behind the master key plus virtual keys with budget caps.
az acr build --registry "$ACR" --image litellm-proxy:latest ./infra/litellm
az containerapp create \
  --name litellm-proxy --resource-group "$RG" --environment "$ENV_NAME" \
  --image "$ACR.azurecr.io/litellm-proxy:latest" \
  --target-port 4000 --ingress external \
  --min-replicas 0 --max-replicas 1 \
  --secrets kimi-key="$AZURE_KIMI_API_KEY" astra-key="$AZURE_ASTRA_API_KEY" master-key="$LITELLM_MASTER_KEY" \
  --env-vars AZURE_KIMI_API_KEY=secretref:kimi-key AZURE_ASTRA_API_KEY=secretref:astra-key LITELLM_MASTER_KEY=secretref:master-key

echo "LiteLLM deployed. Next: create virtual keys with budget caps,"
echo "then the runner job (see docs/phase2-plan.md)."
