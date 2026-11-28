"""Converte os PNGs renderizados (2x) em WebP leves para o site, em dois tamanhos.

Uso: python3 tools/render/export.py
"""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
OUT = HERE.parent.parent / "site" / "img"
OUT.mkdir(parents=True, exist_ok=True)

# nome -> larguras finais
SIZES = {
    "hero-noite": [1440, 2400],
    "hero-noite-m": [800, 1200],
    "disco-a": [400],
    "disco-b": [400],
    "servico-spa": [700, 1200],
    "servico-automacao": [700, 1200],
    "servico-manutencao": [700, 1200],
    "galeria-01": [600, 1000],
    "galeria-02": [700, 1250],
    "galeria-03": [700, 1200],
    "galeria-04": [600, 1000],
    "galeria-05": [600, 1000],
    "galeria-06": [700, 1200],
}

for name, widths in SIZES.items():
    src = Image.open(HERE / "out" / f"{name}.png").convert("RGB")
    for w in widths:
        h = round(src.height * w / src.width)
        im = src.resize((w, h), Image.LANCZOS)
        dst = OUT / f"{name}-{w}.webp"
        im.save(dst, "WEBP", quality=68, method=6)
        print(f"{dst.name:32s} {w}x{h} {dst.stat().st_size // 1024} KB")
