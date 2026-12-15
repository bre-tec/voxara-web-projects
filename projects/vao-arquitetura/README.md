# Vão Arquitetura (V2)

> **Projeto demonstrativo.** O Vão Arquitetura é um estúdio de arquitetura **fictício**, criado pela VOXARA STUDIO CREATIONS para mostrar um site premium e minimalista. Os projetos, endereços e contatos são de exemplo. Não há fotografias: todas as imagens são desenhos técnicos e texturas **gerados por código** (scripts nesta pasta).

<p align="center">
  <img src="docs/capturas/01-computador-abertura.png" alt="Primeira tela no computador: título editorial e axonometria da Casa Pátio" width="90%">
</p>

## A ideia

Um escritório de arquitetura vende **espaço e luz**. Por isso o site é calmo, editorial e quase sem cor (cal, grafite e um terracota só na chamada). A assinatura visual é o **desenho técnico que se constrói enquanto a pessoa rola**: primeiro o chão, depois as paredes, os telhados, os detalhes e, por fim, os planos de cor.

## O que o site faz

| Recurso | Como foi feito |
|---|---|
| **Axonometria desenhada pela rolagem** | SVG gerado em Python (`scripts/axonometria.py`), com cada traço numa etapa (`e0` chão → `e3` detalhes). O GSAP ScrollTrigger anima `stroke-dashoffset`; no computador a primeira tela fica presa por 70% da altura. No celular não fica presa |
| **Fichas dos 4 projetos** | Botões com `aria-expanded`/`aria-controls`, uma ficha aberta por vez. Sem JavaScript, todas aparecem abertas. "Casa do Cerrado" aparece como *Em breve* |
| **Desenho que segue o cursor** | Só com mouse (`hover: hover`). Copia o desenho que já está na ficha, sem carregar outra imagem, e fica à direita do nome, para não cobrir o texto |
| **Projeto em destaque** | Palco preso com 3 capítulos: planta → corte → mostruário de acabamentos. O palco solta junto com o último texto. No celular, cada desenho fica acima do seu texto |
| **Frase que escurece com a rolagem** | Palavras com cor animada. O leitor de tela lê a frase inteira, em texto escondido |
| **Conteúdo num arquivo só** | `conteudo.js` → `node gerar.mjs` → `index.html` completo (SEO, funciona sem JavaScript) |
| **Fotos reais no futuro** | Cada projeto tem o campo `foto`. Preenchido, a foto substitui o desenho. Veja [docs/LISTA-DE-FOTOS.md](docs/LISTA-DE-FOTOS.md) |

## Demonstrações

| Abertura (computador) | Fichas e desenho no cursor |
|---|---|
| ![A casa se desenha com a rolagem](docs/demos/abertura.gif) | ![Fichas abrindo e fechando](docs/demos/fichas.gif) |

| Projeto em destaque | Celular |
|---|---|
| ![Planta, corte e amostras](docs/demos/palco.gif) | <img src="docs/demos/celular.gif" alt="Versão de celular: a casa se monta e a ficha abre com um toque" width="260"> |

Gravações reais do site, quadro a quadro, a 30 fps (também em MP4 na pasta `docs/demos/`).

## Capturas

| Computador | Tablet | Celular |
|---|---|---|
| ![Fichas](docs/capturas/02-computador-fichas.png) | ![Tablet](docs/capturas/05-tablet-ficha.png) | ![Celular](docs/capturas/06-celular-ficha.png) |
| ![Desenhos](docs/capturas/03-computador-desenhos.png) | ![Tablet abertura](docs/capturas/05-tablet-abertura.png) | ![Celular abertura](docs/capturas/06-celular-abertura.png) |
| ![Materiais](docs/capturas/04-computador-materiais.png) | | |

## Tecnologias

- **HTML, CSS e JavaScript** sem framework. Grade de 12 colunas, tipografia fluida com `clamp()`.
- **GSAP 3.15.1 + ScrollTrigger** para as animações, com `gsap.matchMedia` separando computador e celular.
- **Node.js** apenas para gerar o `index.html` (`gerar.mjs`, sem dependências).
- **Python** (NumPy e OpenCV) para gerar desenhos e texturas.
- **Playwright** para os testes automáticos (`../../tools/qa.py`).

## Estrutura

```
vao-arquitetura/
├── conteudo.js        textos, projetos, materiais e contatos (o único arquivo a editar)
├── gerar.mjs          monta o index.html a partir do conteudo.js
├── index.html         página gerada (pronta para hospedar)
├── css/estilo.css
├── js/site.js         animações e fichas (o site funciona sem ele)
├── img/               SVG e WebP gerados pelos scripts
├── fontes/            Familjen Grotesk e Newsreader (OFL)
├── vendor/            GSAP e ScrollTrigger (arquivos originais, sem edição)
├── scripts/           geradores das imagens
└── docs/              capturas, demonstrações e lista de fotos
```

## Rodar e testar

```bash
# na raiz do repositório
node tools/servidor.mjs . 4300
# abra http://localhost:4300/projects/vao-arquitetura/

# depois de editar o conteudo.js
cd projects/vao-arquitetura && node gerar.mjs
```

Regenerar as imagens (reproduzem byte a byte as que estão em `img/`):

```bash
pip install numpy opencv-python-headless
cd projects/vao-arquitetura
python scripts/plantas.py img
python scripts/axonometria.py img
python scripts/materiais.py img
python scripts/limpar_concreto.py img   # tira as marcas de fôrma do concreto (ajuste da V2)
```

## Resultados medidos

Medições feitas em 15/12/2026, com o servidor local `tools/servidor.mjs` (compressão brotli) e Lighthouse 12.2.1 no Chromium com celular emulado:

| Medição | Celular | Computador |
|---|---|---|
| Lighthouse (desempenho / acessibilidade / boas práticas / SEO) | 99 / 100 / 100 / 100 | 100 / 100 / 100 / 100 |
| LCP | 2,1 s | 0,4 s |
| Peso total transferido | 219 KiB | — |

Teste automático (`tools/qa.py`): **aprovado** em 1440, 820 e 390 px de largura. Sem erros de console, sem rolagem lateral e nada escondido depois de rolar. Também funciona sem JavaScript, com "reduzir movimento" e pelo teclado. Rodou a 60 fps no celular emulado com o processador 4x mais lento.

> Os números são de laboratório (emulação). Em aparelho real eles podem variar.

## Histórico

- **V1:** primeira versão do laboratório de experiências web da VOXARA.
- **V2:** abertura com axonometria desenhada pela rolagem, mostruário pequeno no lugar da textura gigante (corrige espaço vazio e sobreposição), fichas nos 4 projetos, títulos de seção grandes, chamada discreta, menu reorganizado, mais contraste nos nomes dos projetos ao passar o mouse e fachada própria na ficha da Casa Pátio.

---

<sub>Projeto demonstrativo da VOXARA STUDIO CREATIONS · empresa fictícia · imagens geradas por código.</sub>
