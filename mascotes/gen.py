"""Gera a familia de mascotes. Rode: python3 mascotes/gen.py

Linguagem: cabeca-adesivo branca, contorno preto grosso, inclinada, cara minima
(olho fechado em traco + boca em "Y"). Contorno feito com o truque
"traco preto embaixo, preenchimento branco em cima", que une as formas sem boolean.
Regras completas e como criar um bicho novo: README.md na raiz.
"""
from pathlib import Path

OUT = Path(__file__).parent
W = 16      # contorno externo (largura total do traco preto; metade fica visivel)
F = 11      # tracos do rosto
TILT = -18  # inclinacao da cabeca, como no gato
SCALE = 0.8  # folga para guelras e rabo caberem no quadro


def sticker(shapes, fill="#fff"):
    """shapes: lista de elementos SVG sem estilo; devolve contorno + preenchimento unidos."""
    body = "".join(shapes)
    return (f'<g fill="#000" stroke="#000" stroke-width="{W * 2}" stroke-linejoin="round" '
            f'stroke-linecap="round">{body}</g>'
            f'<g fill="{fill}" stroke="{fill}" stroke-width="0.01">{body}</g>')


def thick_line(d, width):
    """Forma tubular (rabo, guelra): traco grosso que tambem recebe contorno."""
    return (f'<path d="{d}" fill="none" stroke="#000" stroke-width="{width + W * 2}" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')


def face(*paths):
    return (f'<g fill="none" stroke="#000" stroke-width="{F}" stroke-linecap="round" '
            f'stroke-linejoin="round">{"".join(paths)}</g>')


def svg(inner, name):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">'
           f'<g transform="rotate({TILT} 128 132) translate(128 132) scale({SCALE}) translate(-128 -132)">{inner}</g></svg>\n')
    (OUT / f"{name}.svg").write_text(doc)


# Boca do gato: "Y" deitado. Reaproveitado em todos para manter a familia.
def mouth(x, y, s=1.0):
    return (f'<path d="M{x - 18 * s} {y - 14 * s} L{x} {y} L{x + 26 * s} {y - 2 * s} '
            f'M{x} {y} L{x - 2 * s} {y + 26 * s}"/>')


def eye(x, y, length=30):
    return f'<path d="M{x} {y + 3} L{x + length} {y - 3}"/>'


# ---------- Panda: orelhas e manchas pretas sao o unico sinal ----------
panda = (
    f'<circle cx="60" cy="82" r="{30 + W}" fill="#000"/><circle cx="186" cy="70" r="{30 + W}" fill="#000"/>'
    + sticker(['<ellipse cx="124" cy="142" rx="98" ry="82"/>'])
    + '<ellipse cx="80" cy="142" rx="19" ry="25" transform="rotate(35 80 142)" fill="#000"/>'
    + '<ellipse cx="154" cy="134" rx="21" ry="27" transform="rotate(-35 154 134)" fill="#000"/>'
    + f'<path d="M72 144 L88 139 M146 135 L164 128" stroke="#fff" stroke-width="{F - 3}" stroke-linecap="round"/>'
    + '<ellipse cx="114" cy="168" rx="11" ry="8" fill="#000"/>'
    + face('<path d="M114 172 L114 184 L101 193 M114 184 L127 193"/>')
)
svg(panda, "panda")

# ---------- Urso pardo (mascote principal): focinho + orelha interna ----------
# Unico com versao em cor: em preto e branco ele vira "urso qualquer"; o marrom e o que diz "pardo".
URSO_COR = {"pelo": "#9A6234", "focinho": "#E6C49C"}


def urso(pelo="#fff", focinho="#fff"):
    return (
        sticker(['<circle cx="60" cy="80" r="30"/>', '<circle cx="184" cy="68" r="30"/>',
                 '<ellipse cx="124" cy="144" rx="100" ry="82"/>'], fill=pelo)
        + face('<path d="M50 86 A14 14 0 0 1 72 70"/>', '<path d="M174 60 A14 14 0 0 1 198 66"/>')
        + f'<ellipse cx="100" cy="166" rx="38" ry="28" fill="{focinho}" stroke="#000" stroke-width="{F}"/>'
        + '<ellipse cx="98" cy="154" rx="13" ry="9" fill="#000"/>'
        + face(eye(140, 122, 26), eye(44, 130, 18),
               '<path d="M98 160 L98 172 L86 180 M98 172 L110 180"/>')
    )


svg(urso(), "urso-pardo")
svg(urso(URSO_COR["pelo"], URSO_COR["focinho"]), "urso-pardo-cor")

# ---------- Axolote: guelras em leque dos dois lados ----------
gills = []
for base, tip in [((62, 104), (34, 70)), ((48, 122), (14, 104)), ((42, 142), (8, 138)),
                  ((194, 104), (222, 70)), ((208, 122), (242, 104)), ((214, 142), (248, 138))]:
    gills.append(thick_line(f"M{base[0]} {base[1]} L{tip[0]} {tip[1]}", 20))
axo = (
    "".join(g[0] for g in gills) + "".join(g[1] for g in gills)
    + sticker(['<ellipse cx="128" cy="140" rx="96" ry="70"/>'])
    + face(eye(68, 130, 24), eye(146, 124, 24),
           '<path d="M84 166 Q110 186 138 164"/>')
)
svg(axo, "axolote")

# ---------- Esquilo: rabo em espiral atras + dentinhos ----------
tail = thick_line("M186 204 C246 198 252 112 222 72 C202 46 168 50 172 86", 50)
esq = (
    tail[0] + tail[1]
    + sticker(['<path d="M60 110 Q44 70 60 42 Q88 62 94 90 Z"/>',
               '<path d="M132 88 Q136 50 162 32 Q176 62 170 98 Z"/>',
               '<ellipse cx="118" cy="150" rx="86" ry="72"/>'])
    + '<ellipse cx="64" cy="156" rx="9" ry="7" fill="#000"/>'
    + face(eye(116, 130), '<path d="M64 160 L64 168 M48 166 Q56 174 64 168 Q72 174 80 166"/>')
    + f'<rect x="57" y="172" width="14" height="15" rx="3" fill="#fff" stroke="#000" stroke-width="{F - 4}"/>'
)
svg(esq, "esquilo")

# ---------- Tamandua-bandeira: focinho comprido + faixa preta da "bandeira" ----------
# Focinho aponta para a esquerda; com a inclinacao da familia ele desce, como se farejasse.
tongue = thick_line("M30 186 Q18 206 30 222", 8)  # lingua branca com contorno: preta sumia no fundo escuro
tam = (
    tongue[0] + tongue[1]
    + sticker(['<circle cx="200" cy="74" r="18"/>',
             '<ellipse cx="160" cy="130" rx="72" ry="64"/>',
             # focinho em tubo: ponta larga e redonda para nao virar fio em tamanho pequeno
             '<path d="M108 96 C72 108 44 132 24 156 C12 170 16 192 34 188 C66 178 98 176 126 182 Z"/>'])
    + face('<path d="M192 76 A9 9 0 0 1 206 66"/>', eye(132, 120, 26))
    + '<ellipse cx="21" cy="172" rx="10" ry="9" fill="#000"/>'
    # faixa da "bandeira" solta dentro da cabeca: o branco dos dois lados faz a borda clara do bicho real
    + f'<path d="M178 176 Q196 146 220 130" fill="none" stroke="#000" stroke-width="22" stroke-linecap="round"/>'
)
svg(tam, "tamandua-bandeira")
print("ok")
