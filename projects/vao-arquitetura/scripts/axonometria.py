# Vão V2: desenhos novos em SVG (projetos fictícios).
#  - casa-patio-axo.svg: axonometria (isométrica) da Casa Pátio, desenhada em linhas.
#    As faces são desenhadas de trás para frente ("pintor"): o preenchimento cor de cal esconde as linhas de trás.
#    Cada traço tem a classe da sua "etapa" (e0 chão, e1 paredes, e2 telhados, e3 detalhes) para o site desenhar em ordem.
#  - galeria-fachada.svg e cerrado-corte.svg: desenhos para as fichas dos outros projetos.
import math, sys, os
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
S = 26                      # pixels por metro
C, SN = math.cos(math.radians(30)), math.sin(math.radians(30))
OX, OY = 330, 120           # origem na tela
def P(x, y, z): return (OX + (x - y) * C * S, OY + (x + y) * SN * S - z * S)
def poli(pts, etapa, fill='cal', fechar=True):
    tela = [P(*p) for p in pts]
    d = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in tela) + (' Z' if fechar else '')
    f = {'cal': 'var(--cal)', 'sombra': 'var(--cal-2)', 'none': 'none'}[fill]
    return f'<path class="{etapa}" d="{d}" style="fill:{f}"/>'

partes = []
# ---------- etapa 0: chão (contorno do terreno e do pátio) ----------
partes.append(poli([(-1, -1, 0), (18, -1, 0), (18, 12, 0), (-1, 12, 0)], 'e0 f', 'none'))
partes.append(poli([(4.75, 2.75, 0), (12.25, 2.75, 0), (12.25, 7.75, 0), (4.75, 7.75, 0)], 'e0', 'cal'))
for i in range(1, 6):   # juntas do piso de travertino no pátio
    x = 4.75 + i * 1.25
    partes.append(poli([(x, 2.75, 0), (x, 7.75, 0)], 'e0 f', 'none', False))

def caixa(x0, y0, x1, y1, z_esq, z_dir=None, inclina='x'):
    """volume com telhado reto (z) ou inclinado: z_esq na borda x0 e z_dir na borda x1."""
    z_dir = z_esq if z_dir is None else z_dir
    zt = lambda x: z_esq + (z_dir - z_esq) * (x - x0) / (x1 - x0)
    o = []
    # face voltada para +y (frente-esquerda na tela): trapézio se o telhado inclina
    o.append(poli([(x0, y1, 0), (x1, y1, 0), (x1, y1, zt(x1)), (x0, y1, zt(x0))], 'e1', 'cal'))
    # face voltada para +x (frente-direita): mais escura (sombra)
    o.append(poli([(x1, y0, 0), (x1, y1, 0), (x1, y1, zt(x1)), (x1, y0, zt(x1))], 'e1', 'sombra'))
    # telhado
    o.append(poli([(x0, y0, zt(x0)), (x1, y0, zt(x1)), (x1, y1, zt(x1)), (x0, y1, zt(x0))], 'e2', 'cal'))
    return o

def janela_y(x0, x1, y, z0, z1):   # abertura numa face +y
    return poli([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], 'e3', 'sombra')
def janela_x(y0, y1, x, z0, z1):   # abertura numa face +x
    return poli([(x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1)], 'e3', 'sombra')

# ordem de trás para frente
partes += caixa(0, 0, 4.75, 11, 4.4, 3.2)                       # ala esquerda (telhado cai para o pátio)
partes.append(janela_x(4.0, 7.0, 4.75, 0, 2.6))                  # porta-janela para o pátio
partes.append(janela_y(1.0, 3.6, 11, 0.9, 2.4))
partes += caixa(4.75, 0, 12.25, 2.75, 3.0)                       # varanda / ala dos fundos
partes.append(janela_y(5.6, 11.4, 2.75, 0, 2.5))                 # vidro para o pátio
# pátio: árvore e pergolado
tx, ty = 8.5, 5.3
partes.append(poli([(tx, ty, 0), (tx, ty, 2.6)], 'e3', 'none', False))
cx, cy = P(tx, ty, 3.6)
partes.append(f'<ellipse class="e3" cx="{cx:.1f}" cy="{cy:.1f}" rx="{1.9*S:.1f}" ry="{1.35*S:.1f}" style="fill:var(--cal)"/>')
partes.append(f'<ellipse class="e3 f" cx="{cx-14:.1f}" cy="{cy-6:.1f}" rx="{1.0*S:.1f}" ry="{0.7*S:.1f}" style="fill:none"/>')
for i in range(9):
    y = 2.9 + i * 0.6
    partes.append(poli([(4.75, y, 3.0), (12.25, y, 3.0)], 'e3 f', 'none', False))
partes += caixa(4.75, 7.75, 12.25, 11, 3.0)                      # ala da frente (jantar)
partes.append(janela_y(6.0, 11.0, 11, 0.9, 2.3))
partes += caixa(12.25, 0, 17, 11, 3.2, 4.4)                      # ala direita (suíte), telhado sobe para fora
partes.append(janela_x(2.0, 5.5, 17, 1.0, 2.4))
partes.append(janela_y(13.2, 16.0, 11, 0.9, 2.4))

xs = []; ys = []
for x in (-1, 18):
    for y in (-1, 12):
        for z in (0, 4.6):
            a, b = P(x, y, z); xs.append(a); ys.append(b)
vb = f'{min(xs)-10:.0f} {min(ys)-10:.0f} {max(xs)-min(xs)+20:.0f} {max(ys)-min(ys)+20:.0f}'
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" fill="none" stroke="currentColor" stroke-linejoin="round" stroke-linecap="round">{"".join(partes)}</svg>\n'
open(f'{OUT}/casa-patio-axo.svg', 'w').write(svg)

# ---------- fachada da Galeria Rua 10 (comercial) ----------
def L(pts, c='p'): return f'<path class="{c}" d="M' + ' L'.join(f'{x} {y}' for x, y in pts) + '"/>'
g = [L([(40, 420), (760, 420)], 'p g')]
g += [L([(80, 420), (80, 120), (720, 120), (720, 420)])]                    # volume
g += [L([(80, 160), (720, 160)], 'f')]                                       # platibanda
g += [L([(140, 420), (140, 230), (660, 230), (660, 420)], 'j')]              # vitrine
g += [L([(x, 230), (x, 420)], 'f') for x in (270, 400, 530)]                 # caixilhos
g += [L([(380, 420), (380, 300), (420, 300), (420, 420)], 'p')]              # porta
g += [f'<path class="f" d="M{x} 120 L{x} 160"/>' for x in range(100, 720, 20)]  # brises
g += ['<text class="t" x="400" y="200" text-anchor="middle">GALERIA RUA 10</text>', '<text class="t" x="400" y="455" text-anchor="middle">FACHADA</text>']
open(f'{OUT}/galeria-fachada.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 480" fill="none" stroke="currentColor" stroke-linecap="square">{"".join(g)}</svg>\n')

# ---------- corte da Casa do Cerrado (telhado único que avança) ----------
k = [L([(30, 400), (770, 400)], 'p g')]
k += [f'<path class="f" d="M{30+i*30} 400 L{50+i*30} 420"/>' for i in range(25)]
k += [L([(60, 230), (400, 120), (740, 230)], 'p g')]                         # telhado de duas águas largo
k += [L([(150, 400), (150, 200)]), L([(650, 400), (650, 200)])]               # pilares/paredes
k += [L([(150, 300), (650, 300)], 'f')]                                       # mezanino
k += [L([(250, 400), (250, 320), (330, 320), (330, 400)], 'j')]
k += ['<path class="f" d="M700 400 C 690 350, 720 330, 705 290"/>', '<circle class="f" cx="705" cy="270" r="28"/>']
k += ['<text class="t" x="400" y="440" text-anchor="middle">CORTE</text>', '<text class="t" x="400" y="360" text-anchor="middle">ESTAR</text>', '<text class="t" x="400" y="270" text-anchor="middle">MEZANINO</text>']
open(f'{OUT}/cerrado-corte.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 460" fill="none" stroke="currentColor" stroke-linecap="square">{"".join(k)}</svg>\n')
print('ok', vb, len(partes))

# ---------- fachada da Casa Pátio (vista da rua): usada na ficha, para não repetir a planta do destaque ----------
E, X0, CH = 40, 60, 400                                # 40 px por metro; x=0 em 60 px; chão em 400 px
def F(x, z): return (round(X0 + x * E, 1), round(CH - z * E, 1))
fz = [L([(30, CH), (770, CH)], 'p g')]
fz += [f'<path class="f" d="M{30+i*30} {CH} L{50+i*30} {CH+20}"/>' for i in range(25)]
fz += [L([F(0, 0), F(0, 4.4), F(4.75, 3.2), F(4.75, 0)])]                     # ala esquerda (telhado cai para dentro)
fz += [L([F(4.75, 3.0), F(12.25, 3.0)]), L([F(4.75, 2.75), F(12.25, 2.75)], 'f')]  # barra da frente + pingadeira
fz += [L([F(12.25, 0), F(12.25, 3.2), F(17, 4.4), F(17, 0)])]                 # ala direita
fz += [L([F(1, 1.0), F(1, 2.2), F(3.75, 2.2), F(3.75, 1.0), F(1, 1.0)], 'f')]  # janelas das alas
fz += [L([F(13.25, 1.0), F(13.25, 2.2), F(16, 2.2), F(16, 1.0), F(13.25, 1.0)], 'f')]
fz += [L([F(7.9, 0), F(7.9, 2.3), F(9.1, 2.3), F(9.1, 0)], 'j')]              # porta de entrada
fz += [f'<path class="f" d="M{F(x,0)[0]} {F(x,0)[1]} L{F(x,2.3)[0]} {F(x,2.3)[1]}"/>' for x in (5.75, 6.75, 10.25, 11.25)]  # ripado da frente
fz += [L([F(8.5, 3.0), F(8.5, 4.5)], 'f'), f'<circle class="f" cx="{F(8.5,5.4)[0]}" cy="{F(8.5,5.4)[1]}" r="{1.1*E}"/>']  # árvore do pátio aparecendo atrás
fz += [f'<text class="t" x="400" y="{CH+44}" text-anchor="middle">FACHADA</text>']
open(f'{OUT}/casa-patio-fachada.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 100 800 370" fill="none" stroke="currentColor" stroke-linecap="square">{"".join(fz)}</svg>\n')
print('fachada ok')
