#!/usr/bin/env python3
"""Fetch agent secrets from Azure and write them as GitHub repo secrets.
Run in Azure Cloud Shell. Needs: az logged in, GITHUB_PAT env with
Secrets read/write on the target repo. Values never print."""
import base64, json, os, subprocess, sys, time, urllib.request

REPO = sys.argv[1] if len(sys.argv) > 1 else "imaxtiwari/pf-copilot"
PAT = os.environ.get("GITHUB_PAT") or subprocess.run(["gh","auth","token"],capture_output=True,text=True).stdout.strip()
SUB = "57cee2d2-c116-4f28-b703-b47ff2a64b04"
PROXY = "https://litellm-proxy.wonderfulfield-819ee165.centralindia.azurecontainerapps.io"

def az(*args):
    out = subprocess.run(["az", *args, "-o", "json"], capture_output=True, text=True)
    if out.returncode != 0:
        raise SystemExit(f"az failed: {' '.join(args)}\n{out.stderr[:400]}")
    return json.loads(out.stdout) if out.stdout.strip() else None

def foundry_key(name):
    res = az("resource", "list", "--name", name, "--subscription", SUB)
    rid = res[0]["id"]
    keys = az("rest", "--method", "post",
              "--url", f"https://management.azure.com{rid}/listKeys?api-version=2025-06-01")
    return keys["key1"]

def app_secret(app, rg, secret):
    return az("containerapp", "secret", "show", "-n", app, "-g", rg,
              "--secret-name", secret, "--subscription", SUB)["value"]

def http(method, url, body=None, headers=None):
    req = urllib.request.Request(url, method=method,
        data=json.dumps(body).encode() if body else None,
        headers={"Authorization": f"Bearer {PAT}", "Accept": "application/vnd.github+json",
                 "Content-Type": "application/json", **(headers or {})})
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read() or b"{}")

def new_virtual_key(master, persona, cap):
    req = urllib.request.Request(f"{PROXY}/key/generate", method="POST",
        data=json.dumps({"models": [persona], "max_budget": cap,
                         "budget_duration": "30d", "key_alias": f"{persona}-{REPO.split('/')[1]}-{int(time.time())}"}).encode(),
        headers={"Authorization": f"Bearer {master}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read())["key"]

print("Fetching from Azure...")
master = app_secret("litellm-proxy", "agent-lab-rg", "master-key")
secrets = {
    "AZURE_KIMI_API_KEY": foundry_key("compass-kimi-fdry"),
    "AZURE_KIMI_PRO_API_KEY": foundry_key("compass-codex-fdry"),
    "AZURE_ASTRA_API_KEY": app_secret("kimi-proxy", "compass-rg", "astra-key") if False else None,
    "LITELLM_MASTER_KEY": master,
    "WATCHDOG_PAT": os.environ.get("GITHUB_PAT"),
}
# Astra key: first secret of kimi-proxy, name unknown, list then take value
names = az("containerapp", "secret", "list", "-n", "kimi-proxy", "-g", "compass-rg",
           "--subscription", SUB, "--query", "[].name")
secrets["AZURE_ASTRA_API_KEY"] = app_secret("kimi-proxy", "compass-rg", names[0])

print("Minting fresh capped keys...")
for persona, cap in [("kabir",30),("jacob",30),("sara",15),("tara",10),("priya",20)]:
    secrets[f"LITELLM_KEY_{persona.upper()}"] = new_virtual_key(master, persona, cap)

try:
    from nacl import public, encoding
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pynacl"], check=True)
    from nacl import public, encoding

pub = http("GET", f"https://api.github.com/repos/{REPO}/actions/secrets/public-key")
box = public.SealedBox(public.PublicKey(pub["key"].encode(), encoding.Base64Encoder()))
for name, value in secrets.items():
    if not value: continue
    enc = base64.b64encode(box.encrypt(value.encode())).decode()
    http("PUT", f"https://api.github.com/repos/{REPO}/actions/secrets/{name}",
         {"encrypted_value": enc, "key_id": pub["key_id"]})
    print(f"set {name}")
print(f"Done. {len(secrets)} secrets written to {REPO}.")
