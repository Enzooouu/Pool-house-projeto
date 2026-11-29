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

trocados = 0
for f in sorted((ROOT / "site").rglob("*")):
    if f.suffix in {".html", ".txt", ".xml", ".webmanifest"}:
        s = f.read_text()
        if OLD in s:
            f.write_text(s.replace(OLD, new))
            trocados += 1
            print("domínio trocado:", f.relative_to(ROOT))
sm = ROOT / "site" / "sitemap.xml"
import datetime
sm.write_text(re.sub(r"<lastmod>[^<]+</lastmod>", "<lastmod>%s</lastmod>" % datetime.date.today().isoformat(), sm.read_text()))
if not trocados:
    print("aviso: nenhum arquivo ainda usa", OLD, "- o domínio já foi trocado antes?")

hdr = ROOT / "site" / "_headers"
s = hdr.read_text()
s2 = re.sub(r"^# PRÉVIA:.*\n(# .*\n)?", "", s.replace("  X-Robots-Tag: noindex\n", ""), flags=re.M)
if s2 != s:
    hdr.write_text(s2)
    print("noindex da prévia retirado de site/_headers")
else:
    print("aviso: site/_headers já estava sem o noindex da prévia")
print()
print("Depois de publicar: defina o domínio como principal na Netlify, cadastre-o no Google Search Console")
print("(envie o sitemap.xml) e atualize o site no Perfil da Empresa no Google.")
