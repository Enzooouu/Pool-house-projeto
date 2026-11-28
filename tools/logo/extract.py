"""Recorta a logo da Pool House do print enviado e remove o fundo escuro.

Uso: python3 tools/logo/extract.py
Gera site/img/logo-pool-house-{320,560,1000}.webp (com transparência) e um PNG de referência.
Troque pelo arquivo vetorial original da logo quando o cliente enviar.
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).parent
OUT = HERE.parent.parent / "site" / "img"

im = Image.open(HERE / "original-screenshot.jpg").convert("RGB").crop((100, 1000, 1120, 1720))
a = np.asarray(im).astype(np.float32)
bg = np.array([0x17, 0x18, 0x1B], np.float32)
mx = a.max(axis=2)
alpha = np.clip((mx - 40.0) / 58.0, 0, 1)
alpha = np.asarray(Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) / 255
safe = np.maximum(alpha, 1e-3)[..., None]
col = np.clip((a - bg * (1 - alpha[..., None])) / safe, 0, 255)
rgba = np.dstack([col, alpha * 255]).astype(np.uint8)
logo = Image.fromarray(rgba, "RGBA")
logo = logo.crop(logo.getbbox())
logo.save(HERE / "logo-pool-house.png")
for w in (320, 560, 1000):
    h = round(logo.height * w / logo.width)
    logo.resize((w, h), Image.LANCZOS).save(OUT / f"logo-pool-house-{w}.webp", "WEBP", quality=80, alpha_quality=70, method=6)
    print(w, h, (OUT / f"logo-pool-house-{w}.webp").stat().st_size // 1024, "KB")
print(logo.size)
