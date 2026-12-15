// Vão Arquitetura V2: animações e fichas. O site funciona e fica bonito SEM este arquivo
// (sem JavaScript as fichas ficam todas abertas e os desenhos aparecem completos).
// Técnicas: (1) título em máscara com ritmo lento, (2) axonometria desenhada pela rolagem,
// (3) frase que escurece com a rolagem, (4) fichas dos projetos + desenho que segue o cursor,
// (5) palco preso com capítulos (planta -> corte -> mostruário de materiais).
(function () {
  'use strict';
  var html = document.documentElement;

  // ---------- fichas dos projetos (funciona mesmo com "reduzir movimento") ----------
  var indice = document.querySelector('[data-indice]');
  var reduzir = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (indice) {
    html.classList.add('js-fichas');
    indice.querySelectorAll('.indice-linha').forEach(function (botao) {
      var ficha = document.getElementById(botao.getAttribute('aria-controls'));
      botao.addEventListener('click', function () {
        var abrir = botao.getAttribute('aria-expanded') !== 'true';
        // só uma ficha aberta por vez: a lista continua curta e organizada
        indice.querySelectorAll('.indice-linha[aria-expanded="true"]').forEach(function (b) { if (b !== botao) alternar(b, false); });
        alternar(botao, abrir);
      });
      function alternar(b, abrir) {
        var f = document.getElementById(b.getAttribute('aria-controls'));
        b.setAttribute('aria-expanded', String(abrir));
        if (!window.gsap || reduzir) { f.classList.toggle('aberta', abrir); if (window.ScrollTrigger) ScrollTrigger.refresh(); return; }
        if (abrir) {
          f.classList.add('aberta');
          gsap.fromTo(f, { height: 0 }, { height: 'auto', duration: 0.7, ease: 'expo.out', overwrite: true, onComplete: function () { ScrollTrigger.refresh(); } });
          gsap.fromTo(f.querySelector('.ficha-grade'), { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.6, delay: 0.1, ease: 'expo.out' });
        } else {
          gsap.to(f, { height: 0, duration: 0.45, ease: 'power3.inOut', overwrite: true, onComplete: function () { f.classList.remove('aberta'); f.style.height = ''; ScrollTrigger.refresh(); } });
        }
      }
      void ficha;
    });
  }

  if (!html.classList.contains('anima') || !window.gsap || !window.ScrollTrigger) { html.classList.remove('anima'); return; }
  gsap.registerPlugin(ScrollTrigger);
  html.classList.add('pronto');
  var SAIDA = 'expo.out';

  // ---------- utilitário: prepara os traços de um SVG para serem "desenhados" ----------
  function prepararTracos(svg, seletor) {
    var tracos = svg.querySelectorAll(seletor || 'path, circle, ellipse');
    tracos.forEach(function (t) {
      var n = Math.ceil(t.getTotalLength ? t.getTotalLength() : 1000) + 1;
      t.style.strokeDasharray = n; t.style.strokeDashoffset = n;
    });
    var textos = svg.querySelectorAll('text');
    gsap.set(textos, { opacity: 0 });
    return { tracos: tracos, textos: textos };
  }
  function desenhar(partes, opcoes) {
    var tl = gsap.timeline(opcoes);
    var grossos = [], finos = [];
    partes.tracos.forEach(function (t) { (/\b[pg]\b/.test(t.getAttribute('class')) ? grossos : finos).push(t); });
    tl.to(grossos, { strokeDashoffset: 0, duration: 1.4, ease: 'power2.inOut', stagger: 0.06 })
      .to(finos, { strokeDashoffset: 0, duration: 0.9, ease: 'power1.inOut', stagger: 0.02 }, '-=0.6')
      .to(partes.textos, { opacity: 1, duration: 0.5, stagger: 0.04 }, '-=0.4');
    return tl;
  }

  var mm = gsap.matchMedia();

  // ---------- 1 + 2: abertura com a axonometria ----------
  // O chão (e0) se desenha ao abrir a página. Depois a rolagem levanta as paredes (e1),
  // os telhados (e2) e os detalhes (e3); por último entram os planos de cor.
  var axo = document.querySelector('.abertura-desenho svg');
  var etapas = ['e0', 'e1', 'e2', 'e3'].map(function (e) { return Array.prototype.slice.call(axo.querySelectorAll('.' + e)); });
  axo.querySelectorAll('path, ellipse').forEach(function (t) {
    var n = Math.ceil(t.getTotalLength()) + 1;
    t.style.strokeDasharray = n; t.style.strokeDashoffset = n;
  });
  // a cor dos planos entra só no fim (começa transparente)
  var comPreenchimento = Array.prototype.slice.call(axo.querySelectorAll('path, ellipse')).filter(function (t) { return t.style.fill && t.style.fill !== 'none'; });
  gsap.set(comPreenchimento, { fillOpacity: 0 });

  var entrada = gsap.timeline({ defaults: { ease: SAIDA } });
  // A1: as duas primeiras linhas sobem; a linha em itálico só entra depois que o desenho começa
  entrada.to('.abertura-titulo .linha:nth-child(-n+2) > span', { y: 0, duration: 1.3, stagger: 0.18 })
    .to(etapas[0], { strokeDashoffset: 0, duration: 1.6, ease: 'power2.inOut', stagger: 0.05 }, 0.5)
    .to('.abertura-titulo .linha:nth-child(3) > span', { y: 0, duration: 1.4 }, 1.25)
    .to(['.abertura-apoio', '.abertura-meta'], { opacity: 1, duration: 1.2, stagger: 0.15 }, 1.6);

  function construcao() {
    var tl = gsap.timeline();
    tl.to(etapas[1], { strokeDashoffset: 0, ease: 'none', stagger: 0.08, duration: 1 })
      .to(etapas[2], { strokeDashoffset: 0, ease: 'none', stagger: 0.1, duration: 0.8 }, '-=0.3')
      .to(etapas[3], { strokeDashoffset: 0, ease: 'none', stagger: 0.03, duration: 0.6 }, '-=0.2')
      .to(comPreenchimento, { fillOpacity: 1, ease: 'none', duration: 0.6 }, '-=0.2')
      .to('.abertura-dica', { opacity: 0, duration: 0.3 }, 0);
    return tl;
  }
  mm.add({ grande: '(min-width: 861px)', pequeno: '(max-width: 860px)' }, function (ctx) {
    if (ctx.conditions.grande) {
      // computador: a primeira tela fica presa por um trecho curto enquanto a casa se constrói
      gsap.timeline({ scrollTrigger: { trigger: '.abertura', start: 'top top', end: '+=70%', pin: true, scrub: 0.8 } }).add(construcao());
    } else {
      // celular: sem prender a tela; a casa se constrói enquanto o desenho atravessa a tela
      gsap.timeline({ scrollTrigger: { trigger: '.abertura-desenho', start: 'top 70%', end: 'bottom 30%', scrub: 0.8 } }).add(construcao());
    }
  });

  // ---------- 3: manifesto escurece palavra por palavra ----------
  var manifesto = document.querySelector('[data-manifesto]');
  if (manifesto) {
    var frase = manifesto.textContent.trim();
    var palavras = frase.split(/\s+/);
    manifesto.innerHTML = '<span class="sr">' + frase.replace(/[<>&]/g, '') + '</span><span aria-hidden="true">' +
      palavras.map(function (p) { return '<span class="palavra">' + p.replace(/[<>&]/g, '') + '</span>'; }).join(' ') + '</span>';
    gsap.fromTo(manifesto.querySelectorAll('.palavra'), { color: '#857e72' }, {
      color: '#1b1b19', stagger: 0.12, ease: 'none',
      scrollTrigger: { trigger: manifesto, start: 'top 80%', end: 'bottom 45%', scrub: true }
    });
  }

  // ---------- 4: desenho do projeto que segue o cursor (só com mouse) ----------
  mm.add('(hover: hover) and (pointer: fine)', function () {
    var seg = document.querySelector('.seguidor');
    document.body.classList.add('tem-seguidor');
    var irX = gsap.quickTo(seg, 'x', { duration: 0.6, ease: 'power3' });
    var irY = gsap.quickTo(seg, 'y', { duration: 0.6, ease: 'power3' });
    var altura = seg.offsetHeight;
    // o seguidor mostra uma cópia do desenho (ou da foto) que já está na ficha do projeto: mesmo estilo, nada a carregar
    function copia(li) {
      var original = li.querySelector('.ficha-imagem').firstElementChild.cloneNode(true);
      original.removeAttribute('role'); original.removeAttribute('aria-label'); original.setAttribute('alt', '');
      return original;
    }
    // o desenho fica sempre à direita do nome do projeto, para não cobrir o nome que a pessoa está lendo
    var limiteNome = 0;
    function mover(e) {
      var largura = seg.offsetWidth;
      var x = Math.min(Math.max(e.clientX + 24, limiteNome + 32), innerWidth - largura - 16);
      irX(x); irY(e.clientY - altura / 2);
    }
    function entrar(li) {
      // com alguma ficha aberta o desenho já está na tela: o seguidor não aparece (evita imagem duplicada)
      if (indice.querySelector('.indice-linha[aria-expanded="true"]')) { sair(); return; }
      limiteNome = li.querySelector('.indice-nome').getBoundingClientRect().right;
      var desenho = copia(li);
      seg.replaceChildren(desenho);
      gsap.to(seg, { clipPath: 'inset(0% 0% 0% 0%)', duration: 0.7, ease: SAIDA, overwrite: 'auto' });
      gsap.fromTo(desenho, { scale: 1.15 }, { scale: 1, duration: 1.1, ease: SAIDA });
    }
    function sair() { gsap.to(seg, { clipPath: 'inset(50% 50% 50% 50%)', duration: 0.45, ease: 'power3.in', overwrite: 'auto' }); }
    indice.addEventListener('pointermove', mover);
    indice.querySelectorAll('.indice-item').forEach(function (li) {
      var linha = li.querySelector('.indice-linha');
      linha.addEventListener('pointerenter', function () { entrar(li); });
      linha.addEventListener('pointerleave', sair);
      linha.addEventListener('click', function () { sair(); });
    });
    return function () { document.body.classList.remove('tem-seguidor'); indice.removeEventListener('pointermove', mover); };
  });

  // ---------- 5: palco preso com capítulos (computador) / desenhos em sequência (celular) ----------
  var palco = document.querySelector('[data-palco]');
  var itens = palco.querySelectorAll('.palco-item');
  var planta = prepararTracos(itens[0].querySelector('svg'));
  var corte = prepararTracos(itens[1].querySelector('svg'));
  var amostras = itens[2].querySelectorAll('.amostra');
  var capitulos = document.querySelectorAll('.capitulo');
  gsap.set(amostras, { clipPath: 'inset(100% 0% 0% 0%)' });

  function mostrarAmostras() {
    return gsap.timeline().to(amostras, { clipPath: 'inset(0% 0% 0% 0%)', duration: 1.1, ease: 'expo.inOut', stagger: 0.18 });
  }

  mm.add('(min-width: 861px)', function () {
    var titulosCap = document.querySelectorAll('.capitulo h3');
    gsap.set(titulosCap, { opacity: 0.5 });
    gsap.set(itens[2], { autoAlpha: 0 });
    ScrollTrigger.create({ trigger: capitulos[0], start: 'top 75%', once: true, onEnter: function () { desenhar(planta); } });
    // capítulo 1: a planta some e o corte se desenha
    var tlCorte = gsap.timeline({ paused: true }).to(itens[0], { opacity: 0, duration: 0.5 }).add(desenhar(corte), 0.2);
    ScrollTrigger.create({ trigger: capitulos[1], start: 'top 60%', onEnter: function () { tlCorte.play(); }, onLeaveBack: function () { tlCorte.reverse(); } });
    // capítulo 2: o corte sai e as três amostras sobem uma a uma (mostruário pequeno, sem textura gigante)
    var tlAmostras = gsap.timeline({ paused: true }).to(itens[1], { opacity: 0, duration: 0.5 }).set(itens[2], { autoAlpha: 1 }).add(mostrarAmostras(), 0.25);
    ScrollTrigger.create({ trigger: capitulos[2], start: 'top 60%', onEnter: function () { tlAmostras.play(); }, onLeaveBack: function () { tlAmostras.reverse(); } });
    capitulos.forEach(function (c) {
      ScrollTrigger.create({ trigger: c, start: 'top 60%', end: 'bottom 40%', onToggle: function (s) { gsap.to(c.querySelector('h3'), { opacity: s.isActive ? 1 : 0.5, duration: 0.4 }); } });
    });
    return function () { gsap.set([itens[0], itens[1], itens[2]], { clearProps: 'opacity,visibility' }); };
  });
  mm.add('(max-width: 860px)', function () {
    [[itens[0], planta], [itens[1], corte]].forEach(function (par) {
      ScrollTrigger.create({ trigger: par[0], start: 'top 80%', once: true, onEnter: function () { desenhar(par[1]); } });
    });
    ScrollTrigger.create({ trigger: itens[2], start: 'top 80%', once: true, onEnter: mostrarAmostras });
  });

  // ---------- materiais: a lista aparece em sequência, discreta ----------
  gsap.from('.material', { opacity: 0, y: 16, duration: 0.9, ease: SAIDA, stagger: 0.07, scrollTrigger: { trigger: '.materiais-lista', start: 'top 85%', once: true } });

  // ---------- cabeçalho: some ao descer, volta ao subir ----------
  var topo = document.querySelector('.topo');
  ScrollTrigger.create({ start: 0, end: 'max', onUpdate: function (s) {
    topo.classList.toggle('rolou', s.scroll() > 20);
    topo.classList.toggle('escondido', s.direction === 1 && s.scroll() > 400);
  } });

  if (document.fonts) document.fonts.ready.then(function () { ScrollTrigger.refresh(); });
})();
