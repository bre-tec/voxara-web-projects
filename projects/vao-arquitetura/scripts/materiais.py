# Gera amostras de material por código (empresa fictícia: nada de foto de obra falsa)
import numpy as np, cv2, sys
rng = np.random.default_rng(7)
def ruido(h, w, escala, sem):
    r = np.random.default_rng(sem)
    gh, gw = max(2, h // escala + 2), max(2, w // escala + 2)
    g = r.random((gh, gw)).astype(np.float32)
    return cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
def fbm(h, w, escala, sem, oit=5):
    s = np.zeros((h, w), np.float32); a = 0.5; t = 0
    for i in range(oit):
        s += a * ruido(h, w, max(2, escala >> i), sem + i * 17); t += a; a *= 0.5
    return s / t
def cor(hexa): return np.array([int(hexa[i:i+2], 16) for i in (5, 3, 1)], np.float32)  # BGR
def mistura(a, b, t): return a[None, None, :] * (1 - t[..., None]) + b[None, None, :] * t[..., None]
def salvar(nome, img, larguras=(1200, 640)):
    img = np.clip(img, 0, 255).astype(np.uint8)
    for lw in larguras:
        h = int(img.shape[0] * lw / img.shape[1])
        cv2.imwrite(f'{sys.argv[1]}/{nome}-{lw}.webp', cv2.resize(img, (lw, h), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 78])

H, W = 1600, 1200
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)

# travertino: faixas horizontais + poros alongados
f = fbm(H, W, 400, 1)
faixas = 0.5 + 0.5 * np.sin(Y / 41.0 + f * 7.0) * 0.8 + (fbm(H, W, 80, 2) - 0.5) * 0.35
t = mistura(cor('#e3d5bd'), cor('#c4ab88'), np.clip(faixas, 0, 1) * 0.75)
t *= (0.94 + 0.12 * fbm(H, W, 30, 3))[..., None]
poros = np.zeros((H, W), np.float32)
for _ in range(260):
    x, y = rng.integers(0, W), rng.integers(0, H)
    a, b = int(rng.choice([6, 10, 18, 34, 60], p=[0.35, 0.3, 0.2, 0.1, 0.05])), int(rng.integers(1, 4))
    cv2.ellipse(poros, (int(x), int(y)), (a, b), 0, 0, 360, float(rng.uniform(0.45, 0.9)), -1, cv2.LINE_AA)
poros = cv2.GaussianBlur(poros, (0, 0), sigmaX=2.2, sigmaY=1.1)
t = t * (1 - poros[..., None]) + mistura(cor('#a48a68'), cor('#8a7152'), fbm(H, W, 40, 5)) * poros[..., None]
salvar('travertino', cv2.GaussianBlur(t, (0, 0), 0.6))

# mármore branco: poucos veios longos e irregulares
f = fbm(H, W, 700, 11); f2 = fbm(H, W, 260, 12); f3 = fbm(H, W, 90, 14)
d1 = (X * 0.55 - Y * 0.83) / 260.0 + f * 2.6 + f3 * 0.25
veio1 = np.exp(-np.abs(np.sin(d1 * np.pi * 0.5)) * 40) * (0.4 + 0.6 * fbm(H, W, 200, 15))
d2 = (X * 0.9 + Y * 0.42) / 380.0 + f2 * 2.2
veio2 = np.exp(-np.abs(np.sin(d2 * np.pi * 0.5)) * 120) * 0.3
nuvem = np.exp(-np.abs(np.sin(d1 * np.pi * 0.5)) * 6) * 0.25 * fbm(H, W, 60, 16)
base = mistura(cor('#f3f1ec'), cor('#dcdad5'), fbm(H, W, 260, 13) * 0.8)
m = base * (1 - np.clip(veio1 * 0.75 + veio2 + nuvem, 0, 0.85)[..., None])
m = m + (cor('#8a8986') * 0)[None, None]
salvar('marmore', cv2.GaussianBlur(m, (0, 0), 0.6))

# terrazzo: base clara + lascas coloridas
t = mistura(cor('#e8e2d8'), cor('#d6cfc3'), fbm(H, W, 120, 21))
cores = ['#b5543a', '#3e4a46', '#d9b98c', '#7b7d79', '#f5f1ea', '#9c8a6e']
for _ in range(1500):
    cx, cy = rng.integers(-20, W + 20), rng.integers(-20, H + 20)
    r = rng.choice([4, 6, 9, 14, 22], p=[0.35, 0.3, 0.2, 0.1, 0.05])
    n = rng.integers(4, 8); ang = np.sort(rng.random(n) * 2 * np.pi)
    pts = np.stack([cx + np.cos(ang) * r * rng.uniform(0.5, 1.2, n), cy + np.sin(ang) * r * rng.uniform(0.5, 1.2, n)], 1).astype(np.int32)
    c = cor(rng.choice(cores)) * rng.uniform(0.9, 1.05)
    cv2.fillPoly(t, [pts], tuple(float(x) for x in c), cv2.LINE_AA)
salvar('terrazzo', t * (0.97 + 0.06 * fbm(H, W, 40, 22))[..., None])

# concreto aparente: cinza com manchas e bolhas de ar
c = mistura(cor('#8e8c88'), cor('#b4b2ad'), fbm(H, W, 300, 31))
c *= (0.92 + 0.14 * fbm(H, W, 25, 32))[..., None]
for _ in range(700):
    x, y, r = int(rng.integers(0, W)), int(rng.integers(0, H)), int(rng.integers(1, 5))
    cv2.circle(c, (x, y), r, tuple(float(v) for v in cor('#5d5b57')), -1, cv2.LINE_AA)
cv2.line(c, (0, 533), (W, 533), tuple(float(v) for v in cor('#7c7a76')), 2, cv2.LINE_AA)   # junta da forma
cv2.line(c, (0, 1066), (W, 1066), tuple(float(v) for v in cor('#7c7a76')), 2, cv2.LINE_AA)
salvar('concreto', cv2.GaussianBlur(c, (0, 0), 0.7))

# cal (parede caiada): branco quente com marcas de pincel
f = fbm(H, W, 250, 41)
p = fbm(H, W, 18, 42); pinc = cv2.GaussianBlur(p, (0, 0), sigmaX=14, sigmaY=2)
k = mistura(cor('#efe8dc'), cor('#d8ccb8'), np.clip(f * 0.8 + (pinc - 0.5) * 0.9, 0, 1))
salvar('cal', k)
print('ok')
