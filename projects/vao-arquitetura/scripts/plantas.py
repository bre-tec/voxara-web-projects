# Gera desenhos técnicos (plantas e cortes) em SVG para a demo 1 (Vão Arquitetura, fictícia).
# Cada traço é um <path> separado: o site "desenha" as linhas com stroke-dashoffset.
import sys, math, os
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)

def svg(w, h, corpo):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" fill="none" stroke="currentColor" stroke-linecap="square" stroke-linejoin="miter">{corpo}</svg>\n'
def linha(pts, cls='p', fechar=False):
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + (' Z' if fechar else '')
    return f'<path class="{cls}" d="{d}"/>'
def ret(x, y, w, h, cls='p'): return linha([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], cls, True)
def porta(x, y, r, ang0, cls='f'):
    # folha + arco de abertura
    a = math.radians(ang0); b = math.radians(ang0 + 90)
    x1, y1 = x + r * math.cos(a), y + r * math.sin(a); x2, y2 = x + r * math.cos(b), y + r * math.sin(b)
    return f'<path class="{cls}" d="M{x:.1f} {y:.1f} L{x1:.1f} {y1:.1f} A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}"/>'
def cota(x1, y1, x2, y2, txt, off=18):
    # linha de cota com marcas e texto
    if y1 == y2:
        y = y1 - off
        s = linha([(x1, y), (x2, y)], 'c') + linha([(x1 - 4, y + 4), (x1 + 4, y - 4)], 'c') + linha([(x2 - 4, y + 4), (x2 + 4, y - 4)], 'c')
        return s + f'<text class="t" x="{(x1 + x2) / 2:.1f}" y="{y - 6:.1f}" text-anchor="middle">{txt}</text>'
    x = x1 - off
    s = linha([(x, y1), (x, y2)], 'c') + linha([(x - 4, y1 + 4), (x + 4, y1 - 4)], 'c') + linha([(x - 4, y2 + 4), (x + 4, y2 - 4)], 'c')
    return s + f'<text class="t" x="{x - 6:.1f}" y="{(y1 + y2) / 2:.1f}" text-anchor="middle" transform="rotate(-90 {x - 6:.1f} {(y1 + y2) / 2:.1f})">{txt}</text>'
def rotulo(x, y, t): return f'<text class="t" x="{x}" y="{y}" text-anchor="middle">{t}</text>'

# ---------- Casa Pátio: planta em U com pátio central ----------
c = []
c.append(ret(60, 60, 680, 440, 'p g'))                         # contorno
c.append(ret(250, 170, 300, 200, 'p'))                          # pátio
for i in range(7): c.append(linha([(262 + i * 46, 182), (262 + i * 46, 358)], 'f'))  # piso do pátio (réguas)
c.append(linha([(250, 60), (250, 170)])); c.append(linha([(550, 60), (550, 170)]))
c.append(linha([(250, 370), (250, 500)])); c.append(linha([(420, 370), (420, 500)]))
c.append(linha([(60, 260), (250, 260)])); c.append(linha([(550, 300), (740, 300)]))
c.append(porta(250, 230, 34, 180)); c.append(porta(550, 250, 34, 0)); c.append(porta(420, 440, 30, 270))
for x in (110, 330, 620): c.append(linha([(x, 60), (x + 60, 60)], 'j'))          # janelas
c.append(ret(95, 300, 120, 70, 'f')); c.append(ret(600, 120, 90, 120, 'f'))    # mobiliário
c.append(f'<circle class="f" cx="335" cy="420" r="28"/>')
c.append(rotulo(155, 180, 'ESTAR')); c.append(rotulo(155, 420, 'COZINHA')); c.append(rotulo(400, 275, 'PÁTIO'))
c.append(rotulo(645, 400, 'SUÍTE')); c.append(rotulo(335, 482, 'JANTAR')); c.append(rotulo(400, 120, 'VARANDA'))
c.append(cota(60, 60, 740, 60, '17,00', 30)); c.append(cota(60, 60, 60, 500, '11,00', 30))
open(f'{OUT}/casa-patio-planta.svg', 'w').write(svg(800, 560, ''.join(c)))

# ---------- Casa Pátio: corte ----------
c = []
c.append(linha([(40, 420), (760, 420)], 'p g'))                    # terreno
for i in range(24): c.append(linha([(40 + i * 30, 420), (60 + i * 30, 440)], 'f'))  # hachura do terreno
c.append(linha([(90, 420), (90, 190), (300, 150), (300, 420)], 'p'))  # volume 1, telhado inclinado
c.append(linha([(500, 420), (500, 150), (710, 190), (710, 420)], 'p'))
c.append(linha([(300, 420), (500, 420)], 'p'))                      # pátio aberto
c.append(f'<path class="f" d="M400 420 C 380 360, 420 330, 400 290 C 380 250, 430 230, 405 200"/>')  # árvore
c.append(f'<circle class="f" cx="405" cy="230" r="48"/>')
c.append(linha([(90, 300), (300, 300)], 'f')); c.append(linha([(500, 300), (710, 300)], 'f'))     # forro
c.append(linha([(150, 420), (150, 330), (240, 330), (240, 420)], 'j'))  # porta-janela
c.append(rotulo(195, 270, 'ESTAR')); c.append(rotulo(605, 270, 'SUÍTE')); c.append(rotulo(400, 455, 'PÁTIO'))
c.append(cota(90, 150, 90, 420, '+5,40', 40))
open(f'{OUT}/casa-patio-corte.svg', 'w').write(svg(800, 480, ''.join(c)))

# ---------- Apartamento: planta compacta ----------
c = []
c.append(ret(60, 60, 520, 360, 'p g'))
c.append(linha([(300, 60), (300, 250)])); c.append(linha([(300, 250), (580, 250)])); c.append(linha([(60, 230), (180, 230)]))
c.append(porta(300, 200, 30, 90)); c.append(porta(420, 250, 30, 0))
c.append(ret(80, 90, 160, 90, 'f')); c.append(ret(360, 290, 160, 100, 'f')); c.append(f'<circle class="f" cx="200" cy="330" r="40"/>')
for x in (100, 380): c.append(linha([(x, 420), (x + 120, 420)], 'j'))
c.append(rotulo(180, 210, 'SALA')); c.append(rotulo(440, 160, 'QUARTO')); c.append(rotulo(440, 410, 'VARANDA'))
c.append(cota(60, 60, 580, 60, '10,40', 30))
open(f'{OUT}/apartamento-planta.svg', 'w').write(svg(640, 460, ''.join(c)))
print('ok')
