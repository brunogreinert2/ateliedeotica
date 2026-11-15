# Gera pecas/figura-progressiva.html: duas lentes progressivas, mesma adição,
# corredor longo × curto. Astigmatismo lateral pelo teorema de Minkwitz:
# perto da linha umbilical, cil(x,y) ≈ 2·|P'(y)|·|x|.  Modelo ilustrativo.
import math, sys
R, ESC = 30.0, 3.6          # raio da lente (mm), px por mm
ADD, Y0 = 2.0, -4.0         # adição (D), início do corredor (mm, y para baixo)
NIVEIS = [0.5, 1.0, 1.5, 2.0]
K = 3.0   # alarga a escala lateral: é ESQUEMA, não o mapa de um desenho real
def ss(t): t = min(max(t, 0.0), 1.0); return t*t*(3 - 2*t)
def G(y, L):
    # Gradiente efetivo: nasce no início do corredor e NÃO some embaixo — a
    # zona de perto é limitada dos lados (é ali que a lente mais distorce).
    pmax = 1.5 * ADD / L
    return pmax * ss((y - Y0 + 6) / (0.9*L)) * (1 - 0.35*ss((y - (Y0 + L)) / 8))
def contorno(L, c, cx, cy):
    dir_, ys = [], [i * 0.5 for i in range(int(-R*2), int(R*2)+1)]
    for y in ys:
        borda = math.sqrt(max(R*R - y*y, 0))
        d = G(y, L)
        x = borda if d <= 1e-9 else min(K * c / (2*d), borda)
        dir_.append((x, y))
    pts = dir_ + [(-x, y) for x, y in reversed(dir_)]
    return "M" + " L".join(f"{cx + x*ESC:.1f} {cy + y*ESC:.1f}" for x, y in pts) + " Z"
def lente(cx, cy, L, ident, rotulo):
    circ = f"M{cx-R*ESC:.1f} {cy} a{R*ESC:.1f} {R*ESC:.1f} 0 1 0 {2*R*ESC:.1f} 0 a{R*ESC:.1f} {R*ESC:.1f} 0 1 0 {-2*R*ESC:.1f} 0 Z"
    out = [f'<g class="progressiva">', f'<clipPath id="{ident}"><circle cx="{cx}" cy="{cy}" r="{R*ESC:.1f}"/></clipPath>',
           f'<g clip-path="url(#{ident})">']
    for i, c in enumerate(NIVEIS):
        out.append(f'<path class="nivel nivel-{i+1}" fill-rule="evenodd" d="{circ} {contorno(L, c, cx, cy)}"/>')
    out.append('</g>')
    y1, y2 = cy + Y0*ESC, cy + (Y0+L)*ESC
    out.append(f'<path class="corredor" pathLength="1" d="M{cx} {y1:.1f} L{cx} {y2:.1f}"/>')
    out.append(f'<circle class="aro" cx="{cx}" cy="{cy}" r="{R*ESC:.1f}"/>')
    out.append(f'<text class="rotulo-miudo" text-anchor="middle" x="{cx}" y="{cy - R*ESC + 26:.0f}">LONGE</text>')
    out.append(f'<text class="rotulo-miudo" text-anchor="middle" x="{cx}" y="{cy + R*ESC - 14:.0f}">PERTO</text>')
    out.append(f'<text class="rotulo-lente" text-anchor="middle" x="{cx}" y="{cy + R*ESC + 34:.0f}">{rotulo}</text>')
    out.append('</g>')
    return "\n".join(out)
svg = [
'<figure class="figura-lente figura-progressiva">',
'<svg viewBox="0 0 560 340" role="img" aria-labelledby="fig-prog-tit">',
'<title id="fig-prog-tit">Duas lentes progressivas com a mesma adição. Em cada uma, um corredor vertical liga a zona de longe, em cima, à de perto, embaixo. Dos dois lados do corredor, faixas cada vez mais escuras marcam o astigmatismo indesejado. Na lente de corredor longo as faixas ficam mais afastadas e o corredor é mais largo; na de corredor curto elas se apertam e o corredor estreita.</title>',
lente(140, 150, 18, "prog-longo", "corredor longo"),
lente(420, 150, 11, "prog-curto", "corredor curto"),
'</svg>',
'<figcaption>A mesma adição, dois corredores. Quanto mais depressa o grau muda descendo a lente, mais depressa o astigmatismo cresce para os lados — o dobro, diz o teorema de Minkwitz. Faixas: 0,5 · 1,0 · 1,5 · 2,0 dioptria de astigmatismo indesejado, da mais clara para a mais escura.</figcaption>',
'</figure>']
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(svg) + "\n")
