// =====================================================================
//  CONTEÚDO DO SITE (VERSÃO 2) — único arquivo para trocar textos, projetos, fotos e contatos.
//  Depois de mudar, rode no terminal:  node gerar.mjs   (gera o index.html)
//  ESTÚDIO E PROJETOS FICTÍCIOS (demonstração VOXARA). Nada aqui é de cliente real.
//
//  FOTOS: cada projeto tem o campo "foto". Enquanto estiver vazio (''), o site mostra o DESENHO do projeto.
//  Quando houver foto de verdade, coloque o arquivo em img/ (ex.: 'casa-patio-fachada.webp') e escreva o nome aqui.
//  A lista de fotos necessárias está em LISTA-DE-FOTOS.md.
// =====================================================================
export default {
  marca: 'Vão',
  descricao: 'Arquitetura e interiores',
  cidade: 'Goiânia, GO',
  tituloSeo: 'Vão Arquitetura | Casas e interiores em Goiânia (demonstração)',
  descricaoSeo: 'Estúdio fictício de arquitetura e interiores criado pela VOXARA para demonstrar um site premium minimalista: projetos residenciais, materiais e processo.',

  // primeira tela: cada item é uma linha do título (a última fica em itálico)
  titulo: ['Casas que', 'respiram', 'pelo vão.'],
  apoio: 'Projetos residenciais e de interiores pensados a partir da luz, do pátio e do material à mostra.',

  // frase grande que "escurece" enquanto a pessoa rola (seção Estúdio)
  manifesto: 'Começamos todo projeto pelo vazio: onde a luz entra, por onde o vento passa e o que fica aberto. As paredes vêm depois.',

  // chamada de contato (discreta): aparece no topo e no fim do projeto em destaque
  chamada: { texto: 'Agendar conversa', assunto: 'Conversa sobre projeto' },

  // projetos da lista. situacao: 'demonstracao' (abre a ficha) ou 'em-breve' (ficha curta com aviso)
  // desenho = arquivo .svg em img/ (sem a extensão). foto = '' até existir foto real.
  projetos: [
    { id: 'casa-patio', nome: 'Casa Pátio', tipo: 'Residência', cidade: 'Goiânia', ano: '2025', situacao: 'demonstracao', desenho: 'casa-patio-fachada', foto: '',
      resumo: 'Casa térrea em U ao redor de um pátio com árvore. Todos os ambientes sociais abrem para o centro.', verMais: '#casa-patio' },
    { id: 'apartamento-marista', nome: 'Apartamento Marista', tipo: 'Interiores', cidade: 'Goiânia', ano: '2025', situacao: 'demonstracao', desenho: 'apartamento-planta', foto: '',
      resumo: 'Reforma de 82 m²: a parede da cozinha saiu e a sala ganhou uma bancada contínua até a varanda.' },
    { id: 'galeria-rua-10', nome: 'Galeria Rua 10', tipo: 'Comercial', cidade: 'Goiânia', ano: '2024', situacao: 'demonstracao', desenho: 'galeria-fachada', foto: '',
      resumo: 'Fachada de vidro protegida por brises verticais. A vitrine vira a própria galeria à noite.' },
    { id: 'casa-do-cerrado', nome: 'Casa do Cerrado', tipo: 'Residência', cidade: 'Pirenópolis', ano: '2026', situacao: 'em-breve', desenho: 'cerrado-corte', foto: '',
      resumo: 'Projeto em desenvolvimento: um único telhado largo sobre o estar e o mezanino.' }
  ],

  // projeto em destaque: 3 capítulos (planta -> corte -> materiais da casa)
  destaque: {
    nome: 'Casa Pátio',
    capitulos: [
      { titulo: 'Planta', texto: 'A casa abraça um pátio de 6 por 4 metros. Todos os ambientes sociais abrem para ele, e a circulação acontece pela borda.' },
      { titulo: 'Corte', texto: 'Os dois volumes têm telhados inclinados para fora. O pátio fica protegido do sol da tarde e a árvore ganha altura livre.' },
      { titulo: 'Acabamentos', texto: 'Travertino no piso, cal nas paredes e concreto aparente na laje. Poucos materiais, sem revestimento escondendo a estrutura.' }
    ],
    // amostras do capítulo "Materiais" (texturas geradas por código, mostradas pequenas, como mostruário)
    amostras: [
      { nome: 'Travertino', uso: 'Piso', imagem: 'travertino' },
      { nome: 'Cal', uso: 'Paredes', imagem: 'cal' },
      { nome: 'Concreto', uso: 'Laje', imagem: 'concreto' }
    ]
  },

  // biblioteca de materiais do estúdio (lista com amostras pequenas)
  materiais: [
    { nome: 'Travertino', uso: 'Pisos e bancadas', imagem: 'travertino' },
    { nome: 'Cal', uso: 'Paredes internas', imagem: 'cal' },
    { nome: 'Concreto aparente', uso: 'Lajes e pilares', imagem: 'concreto' },
    { nome: 'Terrazzo', uso: 'Áreas molhadas', imagem: 'terrazzo' },
    { nome: 'Mármore', uso: 'Lavabos e detalhes', imagem: 'marmore' }
  ],

  processo: [
    { etapa: 'Conversa', texto: 'Visita ao terreno ou ao imóvel e uma lista do que a família precisa.' },
    { etapa: 'Estudo', texto: 'Duas ou três opções de implantação em desenho e maquete.' },
    { etapa: 'Projeto', texto: 'Executivo completo, com detalhamento de marcenaria e materiais.' },
    { etapa: 'Obra', texto: 'Acompanhamento quinzenal até a entrega das chaves.' }
  ],

  contato: {
    email: 'ola@vao.exemplo',          // [EXEMPLO]
    whatsapp: '5562900000000',         // [EXEMPLO]
    endereco: 'Rua Exemplo, 100, Setor Marista' // [EXEMPLO]
  }
};
