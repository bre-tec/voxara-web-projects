<p align="center">
  <img src="docs/assets/banner.png" alt="VOXARA STUDIO CREATIONS — Web Projects" width="100%">
</p>

<h1 align="center">VOXARA Web Projects</h1>

<p align="center">
  <strong>VOXARA STUDIO CREATIONS</strong> · CREATE • BUILD • INNOVATE<br>
  Sites completos, com o código, as ferramentas de teste e o processo à mostra.
</p>

<p align="center">
  <img alt="HTML5" src="https://img.shields.io/badge/HTML5-101522?style=flat-square&logo=html5&logoColor=38CFFF">
  <img alt="CSS3" src="https://img.shields.io/badge/CSS3-101522?style=flat-square&logo=css3&logoColor=38CFFF">
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-101522?style=flat-square&logo=javascript&logoColor=38CFFF">
  <img alt="GSAP" src="https://img.shields.io/badge/GSAP-101522?style=flat-square&logo=greensock&logoColor=38CFFF">
  <img alt="Node.js" src="https://img.shields.io/badge/Node.js-101522?style=flat-square&logo=nodedotjs&logoColor=38CFFF">
  <img alt="Python" src="https://img.shields.io/badge/Python-101522?style=flat-square&logo=python&logoColor=38CFFF">
  <img alt="Playwright" src="https://img.shields.io/badge/Playwright-101522?style=flat-square&logo=playwright&logoColor=38CFFF">
</p>

---

## Sobre a VOXARA

A **VOXARA STUDIO CREATIONS** é um estúdio de criação digital. Neste repositório publicamos sites completos: o código-fonte, os scripts que geram as imagens, as ferramentas de teste e as decisões de design.

> **Transparência:** os projetos deste repositório são **demonstrativos**. As empresas são **fictícias**, criadas para mostrar o padrão de trabalho do estúdio. Nenhum projeto aqui é apresentado como trabalho de cliente real.

## Projetos

| Projeto | Estilo | Destaques técnicos | Situação |
|---|---|---|---|
| [**Vão Arquitetura**](projects/vao-arquitetura) | Premium minimalista, editorial | Axonometria desenhada pela rolagem, fichas de projeto acessíveis, palco preso com capítulos, imagens geradas por código | ✅ Publicado (V2) |
| Pomar Estúdio | Moderno e interativo | React 19 + Motion | Em revisão |
| KORA S1 | Cinematográfico com 3D | Three.js | Em revisão |

<p align="center">
  <a href="projects/vao-arquitetura"><img src="projects/vao-arquitetura/docs/demos/abertura.gif" alt="Vão Arquitetura: a casa se desenha enquanto a página rola" width="80%"></a>
</p>

## Como cada projeto é feito

1. **Conteúdo num arquivo só.** Textos, projetos e contatos ficam em `conteudo.js`. Um script (`gerar.mjs`) monta o HTML completo, que o Google consegue ler e que funciona mesmo sem JavaScript.
2. **Melhoria progressiva.** As animações só ligam quando o JavaScript carrega e quando a pessoa não pediu para reduzir movimento.
3. **Imagens honestas.** Quando não existe foto real, usamos desenhos técnicos e texturas gerados por código, e o site avisa isso. Os scripts estão em `scripts/` e reproduzem as imagens byte a byte.
4. **Testes antes de publicar.** `tools/qa.py` (Playwright) confere erros, três larguras de tela, conteúdo sem JavaScript, "reduzir movimento", teclado, SEO básico e FPS com o processador 4x mais lento.

## Estrutura

```
voxara-web-projects/
├── projects/
│   └── vao-arquitetura/        site completo + scripts + documentação
├── tools/
│   ├── servidor.mjs            servidor local com compressão (parecido com a hospedagem)
│   ├── qa.py                   testes automáticos (Playwright)
│   └── requirements.txt
├── licenses/                   licenças das fontes usadas
├── docs/assets/                imagens deste README
├── CREDITS.md                  créditos e licenças de terceiros
└── LICENSE.md
```

## Rodar localmente

Requisitos: **Node.js** (testado com a versão 22) e, só para os testes e para regenerar imagens, **Python** (testado com a versão 3.13).

Baixe o repositório (botão **Code** no GitHub → *Download ZIP* ou `git clone`), entre na pasta e rode:

```bash
node tools/servidor.mjs . 4300
# abra http://localhost:4300/projects/vao-arquitetura/
```

Testes automáticos:

```bash
pip install -r tools/requirements.txt
python -m playwright install chromium
python tools/qa.py http://localhost:4300/projects/vao-arquitetura/ vao-arquitetura
```

## Licença

Código © 2026 VOXARA STUDIO CREATIONS. Veja [LICENSE.md](LICENSE.md). Bibliotecas e fontes de terceiros mantêm as próprias licenças: veja [CREDITS.md](CREDITS.md).

---

<sub>**English summary:** Portfolio repository of VOXARA STUDIO CREATIONS. It contains complete, tested website projects built for fictional companies (demonstration only), with their source code, asset-generation scripts and automated QA tooling (Playwright). Documentation is in Brazilian Portuguese.</sub>
