# Vão Arquitetura V2: lista de fotos necessárias

Este site é uma **demonstração** de estúdio fictício. Hoje nenhum espaço usa foto: onde entraria uma foto existe um **desenho técnico** (planta, corte, fachada ou axonometria) feito por código. Isso é intencional, para não apresentar fotos inventadas como obras reais.

Quando o site for usado por um escritório de verdade, estas são as fotos que fazem falta. **Só use fotos de obras reais do próprio cliente**, com autorização do fotógrafo e do morador.

## Como trocar o desenho pela foto
1. Salve a foto em `img/` em WebP, com 1600 px no lado maior (ex.: `casa-patio-patio.webp`).
2. No `conteudo.js`, no projeto certo, escreva o nome no campo `foto:` (ex.: `foto: 'casa-patio-patio.webp'`).
3. Rode `node gerar.mjs`. A ficha passa a mostrar a foto e o desenho sai.

## Regras gerais (valem para todas)
- Luz natural, de preferência manhã cedo ou fim de tarde; nada de flash.
- Ambiente arrumado e vazio de objetos pessoais; sem pessoas posando.
- Linhas verticais retas (câmera nivelada, lente de deslocamento ou correção depois).
- Cores neutras, sem filtro forte: a paleta do site é cal e grafite.
- Formato da ficha: **4:3 horizontal**. Fotos das amostras: **3:4 vertical**.

## Fotos por espaço do site

| # | Onde entra | Projeto | Tipo de foto | Enquadramento | Ambiente / momento |
|---|---|---|---|---|---|
| 1 | Ficha "Casa Pátio" | Casa Pátio | Arquitetura, interna-externa | 4:3, câmera na altura dos olhos dentro do estar, olhando para o pátio através do vão aberto; a árvore no centro | Fim de tarde, portas de correr abertas, luz entrando no pátio |
| 2 | Ficha "Apartamento Marista" | Apartamento Marista | Interiores | 4:3, diagonal da sala mostrando a bancada contínua até a varanda | Manhã, cortinas abertas, bancada limpa com no máximo 2 objetos |
| 3 | Ficha "Galeria Rua 10" | Galeria Rua 10 | Fachada | 4:3 frontal e simétrica, da calçada oposta, brises verticais ocupando a largura | "Hora azul" (logo depois do pôr do sol), vitrine acesa por dentro |
| 4 | Ficha "Casa do Cerrado" | Casa do Cerrado | **Não fotografar ainda** | Projeto marcado como "Em breve". Quando a obra começar: 4:3, maquete física ou canteiro | — |
| 5 | Amostra "Travertino" (capítulo Acabamentos) | Casa Pátio | Detalhe de material | 3:4, piso de travertino de cima para baixo (90°), junta visível | Luz lateral rasante para mostrar os poros |
| 6 | Amostra "Cal" | Casa Pátio | Detalhe de material | 3:4, parede de cal com a textura da desempenadeira | Luz lateral suave |
| 7 | Amostra "Concreto" | Casa Pátio | Detalhe de material | 3:4, laje de concreto aparente mostrando as marcas da fôrma | Luz difusa, sem sombra dura |
| 8 | (opcional) Abertura | Casa Pátio | Aérea | A abertura usa a axonometria desenhada pela rolagem: **recomendo manter o desenho**. Se o cliente quiser foto, uma aérea de drone a 45° da casa em U | Meio da manhã |
| 9 | (opcional) Lista "Materiais" | Estúdio | Detalhe de material | Quadrados 1:1 pequenos (aparecem com 56 px); fotos das amostras reais do mostruário do escritório | Fundo neutro, luz difusa |

## O que NÃO usar
- Fotos de banco de imagens apresentadas como obra do escritório.
- Renders ou imagens de IA apresentadas como obra construída (se usar render, escrever "imagem ilustrativa" na ficha).
- Fotos de outros escritórios encontradas na internet.
