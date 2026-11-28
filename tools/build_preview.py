"""Gera uma prévia em arquivo único (imagens e fonte embutidas) para abrir sem servidor,
por exemplo no celular ou no app. O site publicado continua sendo a pasta site/.

Uso: python3 tools/build_preview.py  ->  relatorios/previa-pool-house.html
"""
import base64, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = ROOT / "relatorios" / "previa-pool-house.html"
MIME = {".webp": "image/webp", ".woff2": "font/woff2", ".png": "image/png", ".svg": "image/svg+xml", ".jpg": "image/jpeg"}


def data_uri(rel):
    f = SITE / rel
    return f"data:{MIME[f.suffix]};base64," + base64.b64encode(f.read_bytes()).decode()


def biggest(srcset):
    cands = [c.strip().split() for c in srcset.split(",") if c.strip()]
    return max(cands, key=lambda c: int(c[1][:-1]) if len(c) > 1 else 0)[0]


html = (SITE / "index.html").read_text()
html = re.sub(r'<link rel="preload"[^>]*>\n?', "", html)
html = re.sub(r'<link rel="(icon|apple-touch-icon|manifest)"[^>]*>\n?', "", html)
html = html.replace('url("assets/fonts/bricolage-var.woff2")', f'url("{data_uri("assets/fonts/bricolage-var.woff2")}")')


def img_tag(m):
    tag = m.group(0)
    ss = re.search(r'srcset="([^"]+)"', tag)
    if ss:
        best = biggest(ss.group(1))
        tag = re.sub(r'\s(srcset|sizes)="[^"]*"', "", tag)
        tag = re.sub(r'src="[^"]+"', f'src="{data_uri(best)}"', tag)
    else:
        tag = re.sub(r'src="(img/[^"]+)"', lambda s: f'src="{data_uri(s.group(1))}"', tag)
    return tag


def source_tag(m):
    tag = m.group(0)
    best = biggest(re.search(r'srcset="([^"]+)"', tag).group(1))
    tag = re.sub(r'\ssizes="[^"]*"', "", tag)
    return re.sub(r'srcset="[^"]+"', f'srcset="{data_uri(best)}"', tag)


html = re.sub(r"<img\b[^>]*>", img_tag, html)
html = re.sub(r"<source\b[^>]*>", source_tag, html)
assert 'src="img/' not in html and 'srcset="img/' not in html
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(html)
print(OUT.relative_to(ROOT), round(OUT.stat().st_size / 1024), "KB")
