"""Gera os SVGs e exporta PNGs + folha da familia.

    pip install -r requirements.txt
    python3 render.py

Saida em png/: cada SVG em 512 px com fundo transparente, avatar de perfil em 1024 px
(transparente e com fundo branco) e familia.png com todos os mascotes em 3 tamanhos.
"""
import io
import subprocess
import sys
from pathlib import Path

import cairosvg
from PIL import Image

ROOT = Path(__file__).parent
OUT = ROOT / "png"


def raster(svg, size, bg=None):
    im = Image.open(io.BytesIO(cairosvg.svg2png(url=str(svg), output_width=size, output_height=size))).convert("RGBA")
    if bg:
        base = Image.new("RGBA", im.size, bg)
        base.alpha_composite(im)
        im = base
    return im


def family_sheet(svgs, bg):
    # tamanhos pequenos na folha: o desenho precisa se sustentar em 32 px, nao so grande
    cell = 300
    sheet = Image.new("RGBA", (cell * len(svgs), cell + 90), bg)
    for i, svg in enumerate(svgs):
        big = raster(svg, cell)
        sheet.alpha_composite(big, (i * cell, 0))
        for j, s in enumerate([64, 32, 20]):
            sheet.alpha_composite(big.resize((s, s), Image.LANCZOS), (i * cell + 20 + j * 80, cell + 10))
    return sheet


def main():
    for gen in ["mascotes/gen.py", "avatar/gen.py"]:
        subprocess.run([sys.executable, str(ROOT / gen)], check=True, stdout=subprocess.DEVNULL)
    OUT.mkdir(exist_ok=True)

    mascotes = sorted((ROOT / "mascotes").glob("*.svg"))
    for svg in mascotes:
        raster(svg, 512).save(OUT / f"{svg.stem}.png")

    avatar = ROOT / "avatar" / "avatar.svg"
    raster(avatar, 1024).save(OUT / "perfil-1024.png")
    # o contorno preto some em fundo escuro; esta versao serve para tema escuro
    raster(avatar, 1024, "#ffffff").save(OUT / "perfil-1024-fundo-branco.png")

    # antes e depois para o README: original desenhado a mao ao lado do redesenho
    pair = Image.new("RGBA", (1040, 520), "#ffffff")
    orig = Image.open(ROOT / "avatar" / "original.png").convert("RGBA").resize((480, 480), Image.LANCZOS)
    pair.alpha_composite(orig, (20, 20))
    pair.alpha_composite(raster(avatar, 480), (540, 20))
    pair.save(OUT / "avatar-antes-depois.png")

    mono = [s for s in mascotes if not s.stem.endswith("-cor")]
    mono.sort(key=lambda s: s.stem != "urso-pardo")  # mascote principal abre a folha
    family_sheet(mono, "#1e1e1e").save(OUT / "familia-escuro.png")
    family_sheet(mono, "#ffffff").save(OUT / "familia-claro.png")
    print(f"ok: {len(list(OUT.glob('*.png')))} PNGs em {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
