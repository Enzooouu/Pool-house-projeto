"""Prepara o site para o domínio definitivo.

Troca https://poolhouse-previa.netlify.app/ pelo domínio novo em todos os arquivos
de site/ e retira o "X-Robots-Tag: noindex" da prévia em site/_headers.

Uso: python3 tools/lancar.py https://www.dominio-da-pool-house.com.br
Depois: python3 tools/deploy.py (ajuste o nome do site lá, se for outro).
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OLD = "https://poolhouse-previa.netlify.app/"

if len(sys.argv) != 2 or not re.match(r"^https://[a-z0-9.-]+\.[a-z]{2,}/?$", sys.argv[1]):
    sys.exit("Uso: python3 tools/lancar.py https://www.seudominio.com.br")
new = sys.argv[1].rstrip("/") + "/"

for f in sorted((ROOT / "site").rglob("*")):
    if f.suffix in {".html", ".txt", ".xml", ".webmanifest"}:
        s = f.read_text()
        if OLD in s:
            f.write_text(s.replace(OLD, new))
            print("domínio trocado:", f.relative_to(ROOT))

hdr = ROOT / "site" / "_headers"
s = hdr.read_text()
s2 = s.replace("  X-Robots-Tag: noindex\n", "")
if s2 != s:
    hdr.write_text(s2)
    print("noindex da prévia retirado de site/_headers")
