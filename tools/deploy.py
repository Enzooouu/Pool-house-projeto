"""Publica a pasta site/ na Netlify pela API (deploy em zip).

Uso: python3 tools/deploy.py
O token é injetado pelo proxy do ambiente no cabeçalho Authorization;
fora desse ambiente, defina NETLIFY_AUTH_TOKEN.
"""
import io, json, os, sys, time, zipfile, urllib.request
from pathlib import Path

NAME = "poolhouse-previa"
API = "https://api.netlify.com/api/v1"
TOKEN = os.environ.get("NETLIFY_AUTH_TOKEN", "proxy-injected")
SITE = Path(__file__).resolve().parent.parent / "site"


def call(method, path, body=None, ctype="application/json"):
    data = json.dumps(body).encode() if isinstance(body, dict) else body
    req = urllib.request.Request(API + path, data=data, method=method,
                                 headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": ctype})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read() or b"{}")


sites = call("GET", f"/sites?name={NAME}&filter=all")
site = next((s for s in sites if s.get("name") == NAME), None)
if not site:
    site = call("POST", "/sites", {"name": NAME})
    print("site criado:", site["name"])
site_id = site["id"]

buf = io.BytesIO()
with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(SITE.rglob("*")):
        if f.is_file():
            z.write(f, f.relative_to(SITE).as_posix())
dep = call("POST", f"/sites/{site_id}/deploys", buf.getvalue(), "application/zip")
for _ in range(60):
    dep = call("GET", f"/deploys/{dep['id']}")
    if dep["state"] in ("ready", "error"):
        break
    time.sleep(3)
print("estado:", dep["state"])
print("url:", dep.get("ssl_url") or site.get("ssl_url"))
sys.exit(0 if dep["state"] == "ready" else 1)
