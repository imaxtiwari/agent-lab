#!/usr/bin/env bash
# Phase 2b: Postgres for LiteLLM virtual keys with budget caps.
# Run in Azure Cloud Shell, right subscription selected.
set -euo pipefail
RG="${RG:-agent-lab-rg}"
LOCATION="${LOCATION:-centralindia}"
PG="${PG:-agentlab-pg-$RANDOM}"
APP="${APP:-litellm-proxy}"
PG_PASS="$(openssl rand -hex 16)"

echo "Creating Postgres Flexible Server $PG (burstable, cheapest tier)"
az postgres flexible-server create \
  --resource-group "$RG" --name "$PG" --location "$LOCATION" \
  --tier Burstable --sku-name Standard_B1ms \
  --storage-size 32 --version 16 \
  --admin-user litellmadmin --admin-password "$PG_PASS" \
  --public-access 0.0.0.0 --output none

az postgres flexible-server db create \
  --resource-group "$RG" --server-name "$PG" --database-name litellm --output none

DB_URL="postgresql://litellmadmin:$PG_PASS@$PG.postgres.database.azure.com:5432/litellm?sslmode=require"

echo "Attaching database to $APP"
az containerapp secret set --name "$APP" --resource-group "$RG" \
  --secrets database-url="$DB_URL" --output none
az containerapp update --name "$APP" --resource-group "$RG" \
  --set-env-vars DATABASE_URL=secretref:database-url --output none

FQDN=$(az containerapp show --name "$APP" --resource-group "$RG" --query properties.configuration.ingress.fqdn -o tsv)
echo ""
echo "Done. Proxy restarting with database: https://$FQDN"
echo "Wait 2 minutes, then run: bash infra/create-virtual-keys.sh"
