# Testes automáticos de qualidade para qualquer demo VOXARA (Playwright).
# Uso: python3 qa.py URL nome-da-demo   -> imprime o resultado e salva qa-<nome>.json
# Confere: erros de console, rolagem lateral (3 larguras), conteúdo visível depois de rolar,
# sem JavaScript, "reduzir movimento", teclado (pular para o conteúdo), imagens quebradas,
# SEO básico (title, description, 1 h1, lang) e FPS com o processador 4x mais lento.
import sys, json
from playwright.sync_api import sync_playwright

URL, NOME = sys.argv[1], sys.argv[2]
r = {'demo': NOME, 'url': URL, 'telas': {}, 'falhas': []}
def falha(m): r['falhas'].append(m)

VISIVEL = """() => {
  const els = [...document.querySelectorAll('main h1, main h2, main h3, main p, main li, main img, main a')];
  const escondidos = els.filter(e => { const s = getComputedStyle(e); const b = e.getBoundingClientRect();
    if (b.width === 0 && b.height === 0) return false;              // fora do layout de propósito (ex.: mini foto no PC)
    if (e.closest('[aria-hidden="true"]')) return false;
    // conteúdo de painel fechado (acordeão): fica escondido de propósito e abre pelo botão com aria-expanded="false"
    const painel = e.closest('[id]'); if (painel) { const bt = document.querySelector('[aria-controls="' + painel.id + '"]'); if (bt && bt.getAttribute('aria-expanded') === 'false') return false; }
    let o = 1, el = e; while (el && el !== document.body) { o *= parseFloat(getComputedStyle(el).opacity); el = el.parentElement; }
    return s.visibility === 'hidden' || o < 0.2; });
  return escondidos.map(e => e.tagName + ':' + (e.textContent || e.alt || '').trim().slice(0, 40));
}"""

def rolar_tudo(pg, passo=350, espera=60):
    h = pg.evaluate('document.documentElement.scrollHeight')
    y = 0
    while y < h:
        pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(espera); y += passo
        h = pg.evaluate('document.documentElement.scrollHeight')
    pg.wait_for_timeout(1500)

with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
    for nome, vp, mob in [('pc', (1440, 900), False), ('tablet', (820, 1180), True), ('celular', (390, 844), True)]:
        c = b.new_context(viewport={'width': vp[0], 'height': vp[1]}, is_mobile=mob, has_touch=mob)
        pg = c.new_page(); erros = []
        pg.on('pageerror', lambda e: erros.append(str(e)))
        pg.on('console', lambda m: erros.append(m.text) if m.type == 'error' else None)
        pg.on('requestfailed', lambda q: erros.append('falhou: ' + q.url))
        pg.goto(URL, wait_until='load'); pg.wait_for_timeout(2500)
        rolar_tudo(pg)
        lateral = pg.evaluate('document.documentElement.scrollWidth - innerWidth')
        quebradas = pg.evaluate("[...document.images].filter(i => i.complete && i.naturalWidth === 0 && i.getAttribute('src')).map(i => i.src)")
        # depois de rolar até o fim, volta mostrando cada parte: nada pode continuar escondido
        escondidos = []
        h = pg.evaluate('document.documentElement.scrollHeight')
        for y in range(0, h, vp[1] // 2):
            pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(250)
        pg.wait_for_timeout(1200)
        escondidos = pg.evaluate(VISIVEL)
        r['telas'][nome] = {'erros': erros, 'rolagem_lateral_px': lateral, 'imagens_quebradas': quebradas, 'escondidos_no_fim': escondidos[:10]}
        if erros: falha(f'{nome}: erros de console {erros[:3]}')
        if lateral > 0: falha(f'{nome}: rolagem lateral de {lateral}px')
        if quebradas: falha(f'{nome}: imagens quebradas {quebradas}')
        c.close()

    # sem JavaScript: o conteúdo precisa aparecer
    c = b.new_context(viewport={'width': 1440, 'height': 900}, java_script_enabled=False); pg = c.new_page()
    pg.goto(URL); pg.wait_for_timeout(500)
    esc = pg.evaluate(VISIVEL)
    texto = len(pg.inner_text('main')) if pg.query_selector('main') else 0
    r['sem_js'] = {'caracteres_de_texto': texto, 'escondidos': esc[:10]}
    if texto < 200: falha('sem JS: pouco texto no HTML (SEO ruim)')
    if esc: falha(f'sem JS: elementos escondidos {esc[:3]}')
    # SEO básico
    seo = pg.evaluate("""() => ({ lang: document.documentElement.lang, titulo: document.title,
      descricao: (document.querySelector('meta[name=description]')||{}).content || '', h1: document.querySelectorAll('h1').length,
      alt_faltando: [...document.images].filter(i => !i.hasAttribute('alt')).length })""")
    r['seo'] = seo
    if not seo['lang'] or not seo['titulo'] or len(seo['descricao']) < 50 or seo['h1'] != 1 or seo['alt_faltando']: falha(f'SEO: {seo}')
    c.close()

    # reduzir movimento: tudo visível sem rolar
    c = b.new_context(viewport={'width': 1440, 'height': 900}, reduced_motion='reduce'); pg = c.new_page()
    pg.goto(URL); pg.wait_for_timeout(800)
    h = pg.evaluate('document.documentElement.scrollHeight')
    esc = []
    for y in range(0, h, 450):
        pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(30)
        esc += pg.evaluate(VISIVEL)
    r['reduzir_movimento'] = {'escondidos': sorted(set(esc))[:10]}
    if esc: falha(f'reduzir movimento: escondidos {sorted(set(esc))[:3]}')
    # teclado: o 1º Tab vai para "pular para o conteúdo"
    pg.evaluate('window.scrollTo(0,0)'); pg.keyboard.press('Tab')
    primeiro = pg.evaluate('document.activeElement.className + " " + document.activeElement.textContent.trim().slice(0,30)')
    r['teclado_primeiro_foco'] = primeiro
    if 'pular' not in primeiro.lower(): falha(f'teclado: primeiro foco foi "{primeiro}"')
    c.close()

    # FPS ao rolar com o processador 4x mais lento (simula celular médio)
    c = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True); pg = c.new_page()
    cdp = c.new_cdp_session(pg); cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
    pg.goto(URL); pg.wait_for_timeout(3000)
    fps = pg.evaluate("""async () => {
      const h = document.documentElement.scrollHeight - innerHeight; const quadros = []; let ult = performance.now();
      return await new Promise(ok => { let y = 0; function q(t) { quadros.push(t - ult); ult = t; y += 14; window.scrollTo(0, y);
        if (y < h) requestAnimationFrame(q); else { const s = quadros.slice(5); const media = s.reduce((a,b)=>a+b,0)/s.length;
          ok({ fps_medio: Math.round(1000/media), quadros: s.length, travadas_acima_50ms: s.filter(x => x > 50).length, pior_ms: Math.round(Math.max(...s)) }); } }
        requestAnimationFrame(q); });
    }""")
    r['fps_celular_cpu4x'] = fps
    c.close(); b.close()

r['aprovado'] = not r['falhas']
json.dump(r, open(f'qa-{NOME}.json', 'w'), ensure_ascii=False, indent=2)
print(json.dumps({k: r[k] for k in ('demo', 'aprovado', 'falhas', 'fps_celular_cpu4x', 'seo')}, ensure_ascii=False, indent=1))
