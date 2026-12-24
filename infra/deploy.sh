#!/usr/bin/env bash
# Phase 2 deploy: LiteLLM proxy on Azure Container Apps.
# Run in Azure Cloud Shell or any shell with az logged in.
# Keys come from your shell environment only, never from files.
set -euo pipefail

RG="${RG:-agent-lab-rg}"
LOCATION="${LOCATION:-centralindia}"
ACR="${ACR:-agentlabacr$RANDOM}"
ENV_NAME="${ENV_NAME:-agent-lab-env}"
APP="${APP:-litellm-proxy}"

: "${AZURE_KIMI_API_KEY:?Set AZURE_KIMI_API_KEY in your shell first}"
: "${AZURE_KIMI_PRO_API_KEY:?Set AZURE_KIMI_PRO_API_KEY in your shell first}"
: "${AZURE_ASTRA_API_KEY:?Set AZURE_ASTRA_API_KEY in your shell first}"
LITELLM_MASTER_KEY="${LITELLM_MASTER_KEY:-sk-$(openssl rand -hex 24)}"

# Fetch keys from Azure directly, nothing to paste.
fetch_key() {
  local name="$1"
  local rg
  rg=$(az cognitiveservices account list --query "[?name=='$name'].resourceGroup | [0]" -o tsv)
  az cognitiveservices account keys list --name "$name" --resource-group "$rg" --query key1 -o tsv
}
AZURE_KIMI_API_KEY="${AZURE_KIMI_API_KEY:-$(fetch_key compass-kimi-fdry)}"
AZURE_KIMI_PRO_API_KEY="${AZURE_KIMI_PRO_API_KEY:-$(fetch_key compass-codex-fdry)}"
if [ -z "${AZURE_ASTRA_API_KEY:-}" ]; then
  ASTRA_RG=$(az containerapp list --query "[?name=='kimi-proxy'].resourceGroup | [0]" -o tsv)
  SECRET_NAME=$(az containerapp secret list --name kimi-proxy --resource-group "$ASTRA_RG" --query "[0].name" -o tsv)
  AZURE_ASTRA_API_KEY=$(az containerapp secret show --name kimi-proxy --resource-group "$ASTRA_RG" --secret-name "$SECRET_NAME" --query value -o tsv)
fi
echo "Keys fetched from Azure."

echo "Resource group: $RG ($LOCATION)"
az group create --name "$RG" --location "$LOCATION" --output none

echo "Container registry: $ACR"
az acr create --resource-group "$RG" --name "$ACR" --sku Basic --admin-enabled true --output none

echo "Building LiteLLM image in Azure (no local Docker needed)"
az acr build --registry "$ACR" --image litellm-proxy:latest infra/litellm --output none

echo "Container Apps environment: $ENV_NAME"
az containerapp env create --name "$ENV_NAME" --resource-group "$RG" --location "$LOCATION" --output none

ACR_USER=$(az acr credential show --name "$ACR" --query username -o tsv)
ACR_PASS=$(az acr credential show --name "$ACR" --query "passwords[0].value" -o tsv)

echo "Deploying $APP"
az containerapp create \
  --name "$APP" \
  --resource-group "$RG" \
  --environment "$ENV_NAME" \
  --image "$ACR.azurecr.io/litellm-proxy:latest" \
  --registry-server "$ACR.azurecr.io" \
  --registry-username "$ACR_USER" \
  --registry-password "$ACR_PASS" \
  --target-port 4000 \
  --ingress external \
  --min-replicas 0 \
  --max-replicas 1 \
  --cpu 0.5 --memory 1.0Gi \
  --secrets \
    kimi-key="$AZURE_KIMI_API_KEY" \
    kimi-pro-key="$AZURE_KIMI_PRO_API_KEY" \
    astra-key="$AZURE_ASTRA_API_KEY" \
    master-key="$LITELLM_MASTER_KEY" \
  --env-vars \
    AZURE_KIMI_API_KEY=secretref:kimi-key \
    AZURE_KIMI_PRO_API_KEY=secretref:kimi-pro-key \
    AZURE_ASTRA_API_KEY=secretref:astra-key \
    LITELLM_MASTER_KEY=secretref:master-key \
  --output none

FQDN=$(az containerapp show --name "$APP" --resource-group "$RG" --query properties.configuration.ingress.fqdn -o tsv)
echo ""
echo "Done."
echo "Proxy URL: https://$FQDN"
echo "Master key (save it in your password manager, shown once): $LITELLM_MASTER_KEY"
echo "Send Milo the proxy URL only. Never the master key."
echo "Also add the master key to GitHub repo secrets as LITELLM_MASTER_KEY."
