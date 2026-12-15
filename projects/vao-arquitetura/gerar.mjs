// Gera o index.html (versão 2) a partir do conteudo.js. O HTML sai completo: o Google lê tudo e funciona sem JavaScript.
// Uso: node gerar.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import c from './conteudo.js';

const esc = (s) => String(s).replace(/[&<>"']/g, (x) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[x]));
const svg = (nome, rotulo, classe = '') => readFileSync(new URL(`img/${nome}.svg`, import.meta.url), 'utf8').trim()
  .replace('<svg ', `<svg role="img" aria-label="${esc(rotulo)}" class="desenho ${classe}" `);
const img = (nome, alt, sizes = '(min-width: 900px) 20vw, 30vw') => `<img src="img/${nome}-640.webp" srcset="img/${nome}-640.webp 640w, img/${nome}-1200.webp 1200w" sizes="${sizes}" width="1200" height="1600" alt="${esc(alt)}" loading="lazy" decoding="async">`;
const mailto = `mailto:${c.contato.email}?subject=${encodeURIComponent(c.chamada.assunto)}`;
const total = c.projetos.length;

// imagem do projeto: foto real se existir; senão o desenho (nunca foto inventada)
const imagemProjeto = (p) => (p.foto
  ? `<img src="img/${esc(p.foto)}" alt="${esc(p.nome)}" loading="lazy" decoding="async">`
  : svg(p.desenho, `Desenho do projeto ${p.nome}`));

const html = `<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(c.tituloSeo)}</title>
<meta name="description" content="${esc(c.descricaoSeo)}">
<meta name="theme-color" content="#eeeae2">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%231b1b19'/%3E%3Cpath d='M8 8v16h16' stroke='%23eeeae2' stroke-width='2' fill='none'/%3E%3C/svg%3E">
<link rel="preload" href="fontes/familjen-grotesk-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/estilo.css">
<script>/* liga as animações só se o JavaScript rodar; se algo falhar, mostra tudo em 3 s */
(function(){var h=document.documentElement;if(!matchMedia('(prefers-reduced-motion: reduce)').matches){h.classList.add('anima');setTimeout(function(){if(!h.classList.contains('pronto'))h.classList.remove('anima')},3000)}})();</script>
<script type="application/ld+json">${JSON.stringify({ '@context': 'https://schema.org', '@type': 'ProfessionalService', name: `${c.marca} ${c.descricao}`, description: c.descricaoSeo, areaServed: c.cidade, email: c.contato.email }).replace(/</g, '\\u003c')}</script>
</head>
<body>
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo">
  <a class="marca" href="#topo"><span class="marca-nome">${esc(c.marca)}</span> <span class="marca-desc">${esc(c.descricao)}</span></a>
  <nav aria-label="Principal"><a href="#projetos">Projetos</a><a href="#estudio">Estúdio</a><a href="#processo">Processo</a><a href="#contato">Contato</a></nav>
  <a class="cta-topo" href="${esc(mailto)}">${esc(c.chamada.texto)}<span aria-hidden="true"> →</span></a>
</header>

<main id="conteudo">
<section class="abertura" id="topo" aria-labelledby="t-abertura">
  <h1 id="t-abertura" class="abertura-titulo">${c.titulo.map((l) => `<span class="linha"><span>${esc(l)}</span></span>`).join('')}</h1>
  <div class="abertura-desenho">${svg('casa-patio-axo', 'Axonometria da Casa Pátio: a casa em U ao redor do pátio com árvore', 'axo')}</div>
  <p class="abertura-apoio">${esc(c.apoio)}</p>
  <p class="abertura-meta">${esc(c.cidade)}<span class="abertura-dica" aria-hidden="true">Role para desenhar a casa</span></p>
</section>

<section class="manifesto" id="estudio" aria-labelledby="t-estudio">
  <h2 id="t-estudio" class="sr">Estúdio</h2>
  <p class="manifesto-texto" data-manifesto>${esc(c.manifesto)}</p>
</section>

<section class="projetos" id="projetos" aria-labelledby="t-projetos">
  <div class="secao-cab"><h2 id="t-projetos" class="secao-titulo">Projetos<sup>${total}</sup></h2><p class="secao-nota">Demonstrações de um estúdio fictício</p></div>
  <ul class="indice" data-indice>
    ${c.projetos.map((p) => `<li class="indice-item">
      <button type="button" class="indice-linha" aria-expanded="false" aria-controls="ficha-${p.id}">
        <span class="indice-nome">${esc(p.nome)}</span>
        <span class="indice-tipo">${esc(p.tipo)}</span><span class="indice-cidade">${esc(p.cidade)}</span>
        <span class="indice-ano">${p.situacao === 'em-breve' ? '<span class="selo">Em breve</span>' : esc(p.ano)}</span>
        <span class="indice-mais" aria-hidden="true"></span>
      </button>
      <div class="ficha" id="ficha-${p.id}" role="region" aria-label="Ficha do projeto ${esc(p.nome)}">
        <div class="ficha-grade">
          <figure class="ficha-imagem">${imagemProjeto(p)}</figure>
          <div class="ficha-texto">
            <p class="ficha-resumo">${esc(p.resumo)}</p>
            <p class="ficha-dados">${esc(p.tipo)} · ${esc(p.cidade)} · ${p.situacao === 'em-breve' ? 'em desenvolvimento' : esc(p.ano)}</p>
            <p class="ficha-aviso">${p.situacao === 'em-breve' ? 'Em breve: o projeto completo será publicado quando a obra começar.' : 'Projeto demonstrativo, desenho criado para esta apresentação.'}</p>
            ${p.verMais ? `<a class="link-seta" href="${esc(p.verMais)}">Ver o projeto completo<span aria-hidden="true"> ↓</span></a>` : ''}
          </div>
        </div>
      </div>
    </li>`).join('')}
  </ul>
  <div class="seguidor" aria-hidden="true"></div>
</section>

<section class="destaque" id="casa-patio" aria-labelledby="t-destaque">
  <div class="secao-cab"><h2 id="t-destaque" class="secao-titulo secao-titulo-italico">${esc(c.destaque.nome)}</h2><p class="secao-nota">Projeto em destaque</p></div>
  <div class="destaque-grade">
    <div class="destaque-palco" data-palco>
      <div class="palco-item" data-etapa="0">${svg('casa-patio-planta', 'Planta da Casa Pátio')}</div>
      <div class="palco-item" data-etapa="1">${svg('casa-patio-corte', 'Corte da Casa Pátio mostrando o pátio e a árvore')}</div>
      <div class="palco-item palco-amostras" data-etapa="2">
        ${c.destaque.amostras.map((a) => `<figure class="amostra"><div class="amostra-peca">${img(a.imagem, `Amostra de ${a.nome.toLowerCase()} (textura gerada por código)`)}</div><figcaption><b>${esc(a.nome)}</b> ${esc(a.uso)}</figcaption></figure>`).join('')}
      </div>
    </div>
    <div class="destaque-textos">
      ${c.destaque.capitulos.map((k, i) => `<article class="capitulo" data-capitulo="${i}"><h3>${esc(k.titulo)}</h3><p>${esc(k.texto)}</p></article>`).join('')}
      <p class="cta-linha">Quer conversar sobre uma casa assim? <a class="link-seta" href="${esc(mailto)}">${esc(c.chamada.texto)}<span aria-hidden="true"> →</span></a></p>
    </div>
  </div>
</section>

<section class="materiais" id="materiais" aria-labelledby="t-materiais">
  <div class="secao-cab"><h2 id="t-materiais" class="secao-titulo">Materiais</h2><p class="secao-nota">Amostras geradas por código</p></div>
  <ul class="materiais-lista">
    ${c.materiais.map((m) => `<li class="material"><span class="material-chip">${img(m.imagem, '', '64px').replace('alt=""', 'alt="" aria-hidden="true"')}</span><span class="material-nome">${esc(m.nome)}</span><span class="material-uso">${esc(m.uso)}</span></li>`).join('')}
  </ul>
</section>

<section class="processo" id="processo" aria-labelledby="t-processo">
  <div class="secao-cab"><h2 id="t-processo" class="secao-titulo">Processo</h2></div>
  <ol class="processo-lista">
    ${c.processo.map((p) => `<li><h3>${esc(p.etapa)}</h3><p>${esc(p.texto)}</p></li>`).join('')}
  </ol>
</section>

<section class="contato" id="contato" aria-labelledby="t-contato">
  <div class="secao-cab"><h2 id="t-contato" class="secao-titulo">Contato</h2></div>
  <a class="contato-email" href="${esc(mailto)}">${esc(c.contato.email)}</a>
  <div class="contato-dados">
    <p>${esc(c.contato.endereco)}<br>${esc(c.cidade)}</p>
    <p><a class="link-seta" href="https://wa.me/${esc(c.contato.whatsapp)}" rel="noopener">Conversar pelo WhatsApp<span aria-hidden="true"> →</span></a></p>
  </div>
</section>
</main>

<footer class="rodape"><p>Demonstração VOXARA STUDIO CREATIONS. Estúdio e projetos fictícios. Desenhos e texturas gerados por código.</p></footer>

<script src="vendor/gsap.min.js" defer></script>
<script src="vendor/ScrollTrigger.min.js" defer></script>
<script src="js/site.js" defer></script>
</body>
</html>
`;
writeFileSync(new URL('index.html', import.meta.url), html);
console.log('index.html gerado');
