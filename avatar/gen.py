"""Redesenho fiel do avatar (original.png) em SVG. Rode: python3 avatar/gen.py

Mantem a silhueta e a expressao do original; corrige so o que foi apontado na critica:
peso unico de contorno, dois pesos de detalhe, pontas e cantos com a mesma terminacao,
juncao do fone sem frestas e margem para recorte redondo.
Coordenadas medidas sobre o PNG original (400x400).
"""
from pathlib import Path

OUT = Path(__file__).parent
W = 14    # contorno externo (um peso so)
D = 9     # detalhes: sobrancelha, boca
E = 7     # cilios (olho fechado)


def smooth(points, closed=False):
    """Catmull-Rom -> Bezier. Pontos marcados com '*' viram cantos (quebram a suavizacao)."""
    pts = [(p[0], p[1], len(p) > 2) for p in points]
    n = len(pts)
    d = f"M{pts[0][0]} {pts[0][1]}"
    for i in range(n if closed else n - 1):
        p1, p2 = pts[i], pts[(i + 1) % n]
        p0 = p1 if p1[2] else pts[(i - 1) % n] if (closed or i > 0) else p1
        p3 = p2 if p2[2] else pts[(i + 2) % n] if (closed or i + 2 < n) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]} {p2[1]}"
    return d + (" Z" if closed else "")


C = "*"
HAIR = smooth([
    # pontas sem '*': a curva passa por elas arredondada, mecha em vez de espinho
    (137, 311, C), (95, 313), (74, 299), (61, 276), (57, 248), (58, 224, C),
    (38, 214), (28, 200), (46, 199), (63, 192, C),
    (62, 162), (74, 127), (97, 102, C),
    (90, 78), (102, 58), (114, 70), (136, 80, C),
    (166, 64), (194, 60, C),
    (204, 40), (222, 22), (222, 42), (232, 60, C),
    (262, 64), (292, 82, C),
    (316, 74), (338, 80), (322, 92), (311, 118, C),
    (331, 152), (337, 192, C),
    (356, 206), (364, 226), (347, 222), (327, 224, C),
    (324, 258), (318, 280), (300, 286, C),
    (230, 300, C),                      # fecha por tras do rosto
], closed=True)


FACE = smooth([
    (136, 222, C), (150, 240, C), (170, 220, C), (187, 246, C), (212, 215, C),
    (230, 244, C), (250, 205, C), (267, 230, C), (282, 197, C),
    (284, 245), (284, 288), (275, 330), (250, 357), (214, 366), (181, 358),
    (160, 342), (143, 312), (138, 270),
], closed=True)

CABLE = "M121 306 C111 338 112 372 134 420"

FEATURES = (
    f'<g fill="none" stroke="#000" stroke-width="{D}" stroke-linecap="round">'
    '<path d="M161 276 L195 270"/><path d="M221 267 L254 262"/>'
    '<path d="M197 328 C203 320 210 321 216 325 C222 329 228 326 234 320"/>'
    '</g>'
    # palpebra pesada: meia-elipse lisa no lugar dos calombos
    '<path d="M166 275 A13 10 0 0 0 192 271 Z" fill="#000"/>'
    '<path d="M226 266 A13 10 0 0 0 252 262 Z" fill="#000"/>'
    f'<g fill="none" stroke="#000" stroke-width="{E}" stroke-linecap="round">'
    '<path d="M170 297 Q181 302 191 292"/><path d="M231 287 Q242 291 251 283"/></g>'
    # fone: um circulo so, encostado no contorno do rosto, sem lascas
    '<circle cx="128" cy="297" r="16" fill="#000"/><circle cx="128" cy="297" r="5" fill="#fff"/>'
)


def shape(d, fill="#fff", extra=0):
    return (f'<path d="{d}" fill="{fill}" stroke="#000" stroke-width="{W + extra}" '
            f'stroke-linejoin="round" stroke-linecap="round"/>')


def tube(d, core, edge):
    return (f'<path d="{d}" fill="none" stroke="#000" stroke-width="{core + 2 * edge}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{core}" stroke-linecap="round"/>')


def build():
    body = shape(HAIR) + shape(FACE) + tube(CABLE, 7, 6) + FEATURES
    # viewBox com margem: o topete e as pontas nao encostam na borda do recorte redondo
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-14 -20 428 428"><title>Avatar</title>'
            f'{body}</svg>\n')


(OUT / "avatar.svg").write_text(build())
print("ok")
