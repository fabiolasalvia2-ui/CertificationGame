import { CategoryId, CategoryInfo, ExamSectionNumber } from '../types/quiz';

export interface OfficialExamSectionInfo {
  sectionNumber: ExamSectionNumber;
  title: string;
  weightPercent: number;
  xpMultiplier: number;
  accentHex: string;
  summary: string;
  categoryIds: CategoryId[];
}

export const OFFICIAL_EXAM_SECTIONS: OfficialExamSectionInfo[] = [
  {
    sectionNumber: 1,
    title: 'Seção 1: Conceitos Básicos da IA Generativa',
    weightPercent: 30,
    xpMultiplier: 1.3,
    accentHex: '#0EA5E9',
    summary:
      'Abordagens de ML (supervisionado, não supervisionado, reforço), ciclo de vida de ML, dados estruturados/rotulados, 5 camadas da IA e modelos Gemini, Gemma, Imagen e Veo.',
    categoryIds: ['fundamentos', 'modelos'],
  },
  {
    sectionNumber: 2,
    title: 'Seção 2: Soluções de IA Generativa do Google Cloud',
    weightPercent: 35,
    xpMultiplier: 1.35,
    accentHex: '#EC4899',
    summary:
      'Maior peso da prova (35%)! Vertex AI, Model Garden, Agent Builder, Agentes (loop de raciocínio + ferramentas), Gemini Enterprise, CCaaS, AutoML e TPUs.',
    categoryIds: ['agentes', 'cloud_mlops'],
  },
  {
    sectionNumber: 3,
    title: 'Seção 3: Técnicas para Melhorar a Resposta do Modelo',
    weightPercent: 20,
    xpMultiplier: 1.2,
    accentHex: '#10B981',
    summary:
      'Superação de alucinações e limite de conhecimento com RAG, Grounding (Embasamento), NotebookLM, Engenharia de Comando (Zero-Shot, Personas) e Temperatura.',
    categoryIds: ['prompts_workspace', 'rag_embasamento'],
  },
  {
    sectionNumber: 4,
    title: 'Seção 4: Estratégias de Negócios para uma Solução Bem-Sucedida',
    weightPercent: 15,
    xpMultiplier: 1.15,
    accentHex: '#14B8A6',
    summary:
      'Planejamento top-down e bottom-up, métricas de impacto, Framework de IA Segura (SAIF), IA Responsável, explicabilidade (XAI), mitigação de vieses e HITL.',
    categoryIds: ['etica_seguranca'],
  },
];

export const CATEGORIES: CategoryInfo[] = [
  {
    id: 'fundamentos',
    islandNumber: 1,
    islandName: 'Ilha da Gênese',
    title: 'Fundamentos de IA e Machine Learning',
    shortTitle: 'Fundamentos de IA',
    description:
      'Conceitos base de IA generativa, aprendizado por reforço, dados rotulados e ciclo de vida de ML.',
    bossName: 'Autômato de Dados Brutos',
    bossTitle: 'Guardião do Ciclo de ML',
    bossTagline: 'Testa sua base sobre rótulos, reforço e preparação de dados.',
    accentHex: '#0EA5E9',
    mapCoords: { x: 130, y: 265 },
    examSectionNumber: 1,
    examSectionTitle: 'Seção 1: Conceitos Básicos da IA Generativa',
    examSectionWeightPercent: 30,
    xpWeightMultiplier: 1.3,
    masterBriefing: {
      masterTitle: 'Lição do Mestre Orion · Seção 1 do Exame (Peso: 30%)',
      animationType: 'ml_lifecycle',
      introQuote:
        'Bem-vindo à Ilha da Gênese, Comandante! Esta fase pertence à Seção 1 da prova GAIL, que vale 30% da sua nota oficial. Escute com atenção os 3 segredos para derrotar o Autômato de Dados Brutos.',
      goldenRules: [
        'Rótulo = Supervisionado · Agrupamento sem rótulo = Não Supervisionado · Tentativa/Recompensa = Reforço.',
        'Dados Estruturados vivem em tabelas/SQL; Dados Não Estruturados são áudios, vídeos, PDFs e imagens.',
        'A primeira etapa do ciclo de ML é Ingestão e Preparação de Dados (limpeza e consistência antes do treino).',
      ],
      slides: [
        {
          id: 's1-ml-approaches',
          headline: '1. Os 3 Caminhos do Machine Learning',
          spokenNarration:
            'Saudações, Comandante GAIL! Na Seção 1 do exame, que representa 30 por cento da prova, você precisa distinguir as três abordagens de Machine Learning em segundos. Se o enunciado falar em dados rotulados com respostas conhecidas, como prever vendas ou classificar spam, marque Aprendizado Supervisionado! Se falar em descobrir padrões ocultos ou agrupar clientes sem rótulos prévios, é Não Supervisionado. E se falar em aprender por tentativa e erro, recebendo recompensas e penalidades em um ambiente dinâmico, é Aprendizado por Reforço!',
          visualRule: 'Etiqueta = Supervisionado | Lupa de Grupos = Não Supervisionado | Troféu de Recompensa = Reforço',
          examKeywords: ['Dados rotulados', 'Supervisionado', 'Não supervisionado', 'Aprendizado por reforço'],
        },
        {
          id: 's1-data-quality',
          headline: '2. Dados Estruturados vs. Não Estruturados e Ciclo de ML',
          spokenNarration:
            'Segunda regra de ouro: a qualidade do modelo depende da qualidade dos dados! Dados estruturados são tabelas organizadas em linhas e colunas, como planilhas e bancos SQL. Já dados não estruturados são textos livres, e-mails, PDFs, imagens, áudios e vídeos. Lembre-se também do ciclo de vida do Machine Learning: tudo começa na Ingestão e Preparação dos dados, limpando inconsistências antes de treinar, implantar e monitorar o modelo.',
          visualRule: 'Ingestão → Preparação (Limpeza) → Treinamento → Implantação → Gerenciamento',
          examKeywords: ['Dados estruturados', 'Não estruturados', 'Preparação de dados', 'Consistência'],
        },
      ],
    },
  },
  {
    id: 'modelos',
    islandNumber: 2,
    islandName: 'Forja dos Titãs',
    title: 'Modelos de Fundação, LLMs e Mídia',
    shortTitle: 'Modelos e Mídia',
    description:
      'Características de LLMs, modelos de difusão, Gemini, Imagen, Veo e limitações como alucinações.',
    bossName: 'Quimera das Alucinações',
    bossTitle: 'Senhora dos Modelos Multimodais',
    bossTagline: 'Desafia você a distinguir Gemini, Imagen, Veo e armadilhas factuais.',
    accentHex: '#8B5CF6',
    mapCoords: { x: 275, y: 140 },
    examSectionNumber: 1,
    examSectionTitle: 'Seção 1: Conceitos Básicos da IA Generativa',
    examSectionWeightPercent: 30,
    xpWeightMultiplier: 1.3,
    masterBriefing: {
      masterTitle: 'Lição do Mestre Orion · Seção 1.4 do Exame (Peso: 30%)',
      animationType: 'model_pantheon',
      introQuote:
        'Na Forja dos Titãs você enfrentará a Quimera das Alucinações! O guia oficial cobra os 4 modelos de fundação do Google e as limitações dos LLMs. Grave este quarteto na memória visual!',
      goldenRules: [
        'Gemini = Multimodal nativo | Gemma = Modelo Aberto e leve | Imagen = Imagens por Difusão | Veo = Vídeo generativo.',
        'Alucinação = Quando a IA gera informações falsas ou inventadas com total aparência de confiança.',
        'Janela de Contexto = Quantidade máxima de tokens que o modelo processa de uma só vez.',
      ],
      slides: [
        {
          id: 's2-pantheon',
          headline: '1. O Quarteto de Modelos do Google: Gemini, Gemma, Imagen e Veo',
          spokenNarration:
            'Escute bem, Comandante! O exame adora testar se você sabe escolher o modelo de fundação certo. O Gemini é o modelo multimodal principal, capaz de raciocinar sobre texto, código, áudio, imagem e vídeo. O Gemma é a família de modelos abertos e leves, ideal quando a empresa quer executar e personalizar pesos próprios. O Imagen usa modelos de difusão para criar e editar imagens fotorrealistas. E o Google Veo gera vídeos de alta definição a partir de comandos de texto ou imagem!',
          visualRule: 'Gemini (Multimodal) · Gemma (Aberto) · Imagen (Foto/Difusão) · Veo (Cinema/Vídeo)',
          examKeywords: ['Gemini', 'Gemma', 'Imagen', 'Veo', 'Modelos de difusão'],
        },
        {
          id: 's2-limitations',
          headline: '2. Alucinações, Limite de Conhecimento e Janela de Contexto',
          spokenNarration:
            'Cuidado com os ataques da Quimera! Todo modelo de fundação possui três limitações clássicas na prova: primeiro, a Alucinação, que ocorre quando o modelo inventa fatos incorretos de forma convincente. Segundo, o Limite de Conhecimento ou Knowledge Cutoff, pois o modelo sozinho não conhece eventos ocorridos após seu treinamento. E terceiro, a Janela de Contexto, que define quantos tokens o modelo consegue ler em uma única requisição.',
          visualRule: 'Alucinação = Miragem Falsa | Limite de Conhecimento = Congelado no Tempo do Treino',
          examKeywords: ['Alucinação', 'Limite de conhecimento', 'Janela de contexto', 'Tokens'],
        },
      ],
    },
  },
  {
    id: 'prompts_workspace',
    islandNumber: 3,
    islandName: 'Observatório dos Comandos',
    title: 'Engenharia de Comandos e Workspace',
    shortTitle: 'Prompts e Workspace',
    description:
      'Comandos zero-shot, personas, Gems, informações salvas, Gemini no Meet e Documentos.',
    bossName: 'Oráculo Zero-Shot',
    bossTitle: 'Mestre das Personas e Temperatura',
    bossTagline: 'Exige precisão em prompts de papel, Gems e produtividade no Workspace.',
    accentHex: '#F59E0B',
    mapCoords: { x: 430, y: 275 },
    examSectionNumber: 3,
    examSectionTitle: 'Seção 3: Técnicas para Melhorar a Resposta do Modelo',
    examSectionWeightPercent: 20,
    xpWeightMultiplier: 1.2,
    masterBriefing: {
      masterTitle: 'Lição do Mestre Orion · Seção 3.2 & 2.2 do Exame (Peso: 20%)',
      animationType: 'prompt_temperature',
      introQuote:
        'Chegamos ao Observatório dos Comandos! Aqui combinamos Engenharia de Comando e Parâmetros de Amostragem da Seção 3 com as ferramentas do Gemini e Workspace.',
      goldenRules: [
        'Zero-Shot = Sem exemplos | One-Shot = 1 exemplo | Few-Shot = Vários exemplos para guiar o formato.',
        'Temperatura Baixa (perto de 0) = Factual, determinístico e preciso | Temperatura Alta = Criativo e variado.',
        'Gems = Especialistas personalizados no Gemini Advanced | Informações Salvas = Preferências fixas do usuário.',
      ],
      slides: [
        {
          id: 's3-prompting',
          headline: '1. Zero-Shot, Few-Shot, Personas e Temperatura',
          spokenNarration:
            'Para derrotar o Oráculo Zero-Shot, domine a Engenharia de Comando! Quando você pede uma tarefa direto sem dar nenhum exemplo, é comando Zero-Shot. Se inclui um exemplo, é One-Shot; se inclui vários exemplos de entrada e saída, é Few-Shot. E quando define quem a IA deve ser, como um analista financeiro sênior, é um comando baseado em Papel ou Persona. Para controlar a criatividade, ajuste a Temperatura: temperatura baixa gera respostas consistentes e exatas; temperatura alta aumenta a diversidade e criatividade.',
          visualRule: '0 exemplos = Zero-Shot | N exemplos = Few-Shot | Termômetro Frio = Preciso / Quente = Criativo',
          examKeywords: ['Zero-shot', 'Few-shot', 'Persona', 'Temperatura', 'Top-p'],
        },
        {
          id: 's3-workspace-gems',
          headline: '2. Gems, Informações Salvas e Gemini para Google Workspace',
          spokenNarration:
            'No dia a dia corporativo, o app do Gemini oferece dois recursos que caem muito na prova: os Gems são especialistas personalizados que você cria com instruções detalhadas para tarefas recorrentes. Já as Informações Salvas guardam preferências globais sobre você para todas as conversas. E no Google Workspace, o painel lateral do Gemini integra Docs, Sheets, Gmail e Meet para resumir reuniões, redigir rascunhos e organizar planilhas sem sair do aplicativo!',
          visualRule: 'Gems = Especialista p/ Tarefa Específica | Informações Salvas = Memória de Preferências',
          examKeywords: ['Gems', 'Informações salvas', 'Gemini para Google Workspace', 'Google Meet'],
        },
      ],
    },
  },
  {
    id: 'rag_embasamento',
    islandNumber: 4,
    islandName: 'Biblioteca Ancorada',
    title: 'Embasamento, RAG e NotebookLM',
    shortTitle: 'RAG e NotebookLM',
    description:
      'Geração aumentada por recuperação, técnicas de embasamento, NotebookLM e redução de alucinações.',
    bossName: 'Espectro Sem Fonte',
    bossTitle: 'Guardião da Verdade Verificável',
    bossTagline: 'Só é derrotado por quem domina RAG, Grounding e NotebookLM.',
    accentHex: '#10B981',
    mapCoords: { x: 565, y: 125 },
    examSectionNumber: 3,
    examSectionTitle: 'Seção 3: Técnicas para Melhorar a Resposta do Modelo',
    examSectionWeightPercent: 20,
    xpWeightMultiplier: 1.2,
    masterBriefing: {
      masterTitle: 'Lição do Mestre Orion · Seção 3.1 & 3.3 do Exame (Peso: 20%)',
      animationType: 'rag_pipeline',
      introQuote:
        'A Biblioteca Ancorada guarda a arma mais poderosa contra alucinações na prova GAIL: o Embasamento (Grounding) e a Geração Aumentada por Recuperação (RAG)!',
      goldenRules: [
        'RAG busca documentos atualizados da empresa em tempo real SEM precisar retreinar o modelo de fundação.',
        'Embasamento (Grounding) ancora a resposta em fontes verificáveis (dados próprios ou Pesquisa Google) com citações.',
        'NotebookLM é o assistente de pesquisa ancorado exclusivamente nas fontes que o usuário faz upload (PDFs, Docs, áudios).',
      ],
      slides: [
        {
          id: 's4-rag-grounding',
          headline: '1. Como o RAG e o Embasamento Eliminam Alucinações',
          spokenNarration:
            'Preste máxima atenção, Comandante! Quando uma questão perguntar como fazer um modelo responder com base em políticas internas ou dados que mudam toda semana sem gastar fortunas retreinando o modelo, a resposta é RAG: Geração Aumentada por Recuperação! O sistema busca os trechos relevantes no banco de dados da empresa, injeta no comando e gera uma resposta embasada em fatos reais.',
          visualRule: 'Pergunta → Busca na Base da Empresa → Injeta Contexto → Resposta Verificável Sem Retreinar',
          examKeywords: ['RAG', 'Geração aumentada por recuperação', 'Embasamento', 'Grounding'],
        },
        {
          id: 's4-notebooklm',
          headline: '2. NotebookLM e Vertex AI Search (Agent Platform para Pesquisa)',
          spokenNarration:
            'Quando uma equipe precisa analisar dezenas de relatórios, contratos ou aulas e gerar resumos, guias de estudo ou até um Resumo em Áudio com citações exatas das fontes enviadas, a ferramenta ideal é o NotebookLM! Já para criar mecanismos de busca corporativa em larga escala conectados aos portais e bancos da empresa, usamos a RAG pré-configurada com o Vertex AI Search.',
          visualRule: 'NotebookLM = Caderno de Pesquisa nas Suas Fontes + Citações + Resumo em Áudio',
          examKeywords: ['NotebookLM', 'Resumo em Áudio', 'Citações', 'APIs RAG'],
        },
      ],
    },
  },
  {
    id: 'agentes',
    islandNumber: 5,
    islandName: 'Cidadela Autônoma',
    title: 'Agentes de IA e Arquitetura',
    shortTitle: 'Agentes de IA',
    description:
      'Loop de raciocínio, ferramentas, sistemas multiagentes, camadas de arquitetura e Gemini Enterprise.',
    bossName: 'Arconte Multiagente',
    bossTitle: 'Comandante do Loop de Raciocínio',
    bossTagline: 'Coordena ferramentas, extensões e agentes em todo o ecossistema.',
    accentHex: '#EC4899',
    mapCoords: { x: 710, y: 265 },
    examSectionNumber: 2,
    examSectionTitle: 'Seção 2: Soluções de IA Generativa do Google Cloud',
    examSectionWeightPercent: 35,
    xpWeightMultiplier: 1.35,
    masterBriefing: {
      masterTitle: 'Lição do Mestre Orion · Seção 2 & 1.3 do Exame (MAIOR PESO: 35%)',
      animationType: 'agent_architecture',
      introQuote:
        'Atenção total, Comandante! Entramos na Seção 2 do exame, que sozinha vale 35% de toda a prova GAIL — o maior peso da certificação! Cada acerto aqui concede bônus de 1.35x XP!',
      goldenRules: [
        'As 5 Camadas da IA Generativa (de baixo para cima): Infraestrutura → Modelos → Plataformas → Agentes → Aplicativos.',
        'Anatomia de um Agente = Modelo de Fundação (Cérebro) + Loop de Raciocínio (Planejamento) + Ferramentas (Mãos).',
        'Ferramentas de Agentes: Extensões (APIs ao vivo), Funções (código/ações) e Repositórios de Dados (Data Stores).',
      ],
      slides: [
        {
          id: 's5-five-layers',
          headline: '1. As 5 Camadas do Cenário de IA Generativa',
          spokenNarration:
            'Bem-vindo à Cidadela Autônoma, no coração da Seção 2, que vale 35 por cento do exame! Primeiro, memorize a torre de 5 camadas da IA generativa: na base fica a Infraestrutura, com TPUs, GPUs e data centers. Acima estão os Modelos de fundação, como Gemini e Imagen. No meio fica a Plataforma, como a Vertex AI. Acima dela operam os Agentes autônomos. E no topo estão os Aplicativos finais usados pelos usuários!',
          visualRule: '1. Infraestrutura → 2. Modelos → 3. Plataformas → 4. Agentes → 5. Aplicativos',
          examKeywords: ['Infraestrutura', 'Modelos', 'Plataformas', 'Agentes', 'Aplicativos'],
        },
        {
          id: 's5-agent-loop',
          headline: '2. Loop de Raciocínio, Ferramentas e Sistemas Multiagentes',
          spokenNarration:
            'O que transforma um modelo em um Agente de IA? Três pilares: o Modelo de Fundação, o Loop de Raciocínio iterativo — como ReAct e cadeia de pensamento — e as Ferramentas para agir no mundo externo! Essas ferramentas incluem Extensões para conectar APIs em tempo real, Funções e Repositórios de Dados. E quando uma tarefa é complexa, vários agentes especializados colaboram em um Sistema Multiagente ou através do Gemini Enterprise!',
          visualRule: 'Agente = Cérebro (Modelo) + Loop de Raciocínio + Ferramentas (Extensões/Funções/Dados)',
          examKeywords: ['Loop de raciocínio', 'Ferramentas', 'Extensões', 'Multiagente', 'Gemini Enterprise'],
        },
      ],
    },
  },
  {
    id: 'cloud_mlops',
    islandNumber: 6,
    islandName: 'Núcleo de Tensores',
    title: 'Google Cloud, Vertex AI e MLOps',
    shortTitle: 'Google Cloud e MLOps',
    description:
      'Vertex AI, Model Garden, AutoML, CCaaS, Gemini Code Assist, GPUs/TPUs e estratégia corporativa.',
    bossName: 'Colosso Vertex',
    bossTitle: 'Titã da Infraestrutura e MLOps',
    bossTagline: 'Domina pipelines corporativos, TPUs, Model Garden e AutoML.',
    accentHex: '#3B82F6',
    mapCoords: { x: 855, y: 135 },
    examSectionNumber: 2,
    examSectionTitle: 'Seção 2: Soluções de IA Generativa do Google Cloud',
    examSectionWeightPercent: 35,
    xpWeightMultiplier: 1.35,
    masterBriefing: {
      masterTitle: 'Lição do Mestre Orion · Seção 2.1, 2.3 & 2.4 do Exame (MAIOR PESO: 35%)',
      animationType: 'cloud_tpu_stack',
      introQuote:
        'No Núcleo de Tensores você enfrentará o Colosso Vertex! Esta ilha também faz parte da Seção 2 (35% da prova). Domine o ecossistema Google Cloud para garantir sua aprovação!',
      goldenRules: [
        'Vertex AI = Plataforma unificada de MLOps | Model Garden = Catálogo de modelos do Google, terceiros e código aberto.',
        'AutoML = Treina modelos personalizados sem exigir código profundo | Agent Builder = Cria agentes com pouco ou nenhum código.',
        'Pacote de Engajamento do Cliente (CCaaS) = Conversational Agents + Agent Assist + Conversational Insights.',
      ],
      slides: [
        {
          id: 's6-vertex-platform',
          headline: '1. Vertex AI, Model Garden, AutoML e TPUs Personalizadas',
          spokenNarration:
            'No Núcleo de Tensores, você precisa conhecer cada ferramenta do Google Cloud! A Vertex AI é a plataforma unificada para construir, implantar e escalar IA com governança corporativa. Dentro dela, o Model Garden funciona como uma biblioteca onde você descobre modelos do Google, de parceiros e modelos abertos. O AutoML permite treinar modelos sob medida sem escrever código complexo. E tudo isso roda sobre os hipercomputadores e as TPUs, processadores criados pelo Google especificamente para acelerar cargas de trabalho de IA!',
          visualRule: 'Vertex AI (Plataforma) · Model Garden (Catálogo) · AutoML (Sem Código) · TPU (Hardware IA)',
          examKeywords: ['Vertex AI', 'Model Garden', 'AutoML', 'TPU', 'Google AI Studio'],
        },
        {
          id: 's6-ccaas-strategy',
          headline: '2. Atendimento ao Cliente (CCaaS) e Estratégia Top-Down + Bottom-Up',
          spokenNarration:
            'Para transformar o atendimento ao cliente, o Pacote de Engajamento do Cliente do Google Cloud combina três soluções: Conversational Agents para autoatendimento virtual, Agent Assist para dar sugestões em tempo real ao atendente humano, e Conversational Insights para analisar o sentimento das chamadas. E na estratégia de negócios, lembre-se: a adoção vencedora une liderança executiva Top-Down com experimentação prática Bottom-Up apoiada pelos gerentes de nível médio!',
          visualRule: 'Conversational Agents (Bot) + Agent Assist (Ajuda o Humano) + Insights (Análise)',
          examKeywords: ['Agent Assist', 'Conversational Agents', 'CCaaS', 'Top-down', 'Bottom-up'],
        },
      ],
    },
  },
  {
    id: 'etica_seguranca',
    islandNumber: 7,
    islandName: 'Fortaleza SAIF',
    title: 'IA Responsável, Ética e Segurança',
    shortTitle: 'Ética e Segurança',
    description:
      'IA explicável, mitigação de vieses, auditorias contínuas, framework SAIF e proteção de dados.',
    bossName: 'Sentinela Caixa-Preta',
    bossTitle: 'Juiz Supremo da IA Responsável',
    bossTagline: 'Guarda os segredos de explicabilidade, HITL, equidade e segurança SAIF.',
    accentHex: '#14B8A6',
    mapCoords: { x: 990, y: 245 },
    examSectionNumber: 4,
    examSectionTitle: 'Seção 4: Estratégias de Negócios e IA Segura/Responsável',
    examSectionWeightPercent: 15,
    xpWeightMultiplier: 1.15,
    masterBriefing: {
      masterTitle: 'Lição do Mestre Orion · Seção 4 do Exame (Peso: 15%)',
      animationType: 'saif_shield',
      introQuote:
        'Chegamos à Fortaleza SAIF, o desafio final da Seção 4 (15% da prova)! Aqui derrotaremos a Sentinela Caixa-Preta usando IA Explicável, Human-in-the-Loop e o Framework de IA Segura (SAIF).',
      goldenRules: [
        'IA Explicável (XAI) = Abre a "caixa-preta" para revelar POR QUE o modelo tomou uma decisão (ex: RH, crédito, saúde).',
        'SAIF (Secure AI Framework) = Padrão do Google para proteger pipelines de IA contra envenenamento, roubo e injeção de comando.',
        'HITL (Human-in-the-Loop) + Auditorias Contínuas = Revisão humana e monitoramento constante para evitar viés e degradação.',
      ],
      slides: [
        {
          id: 's7-explainable-bias',
          headline: '1. IA Explicável (XAI), Mitigação de Vieses e Human-in-the-Loop',
          spokenNarration:
            'Na Fortaleza SAIF, o exame testa sua liderança em IA Responsável! Quando um sistema de inteligência artificial rejeita currículos ou aprova crédito e os gestores não entendem o motivo, estamos diante do problema da Caixa-Preta. A solução é a IA Explicável, que traz transparência sobre os fatores que influenciaram a decisão. Para evitar discriminação, aplicamos mitigação de vieses nos dados, auditorias regulares de imparcialidade e supervisão humana, conhecida como Human-in-the-Loop!',
          visualRule: 'Caixa-Preta → Cristal da IA Explicável (XAI) + Human-in-the-Loop (HITL)',
          examKeywords: ['IA explicável', 'Caixa-preta', 'Mitigação de vieses', 'Human-in-the-loop'],
        },
        {
          id: 's7-saif-security',
          headline: '2. Framework de IA Segura (SAIF) e Governança no Ciclo de Vida',
          spokenNarration:
            'Para proteger sistemas de IA contra ataques cibernéticos modernos, como injeção de comando, envenenamento de dados de treino e exfiltração de modelos, o Google criou o SAIF: Framework de IA Segura! Aliado ao controle de acesso IAM, criptografia e monitoramento no Security Command Center, o SAIF garante que a empresa inove com segurança, privacidade e conformidade do início ao fim do ciclo de vida do modelo.',
          visualRule: 'Escudo SAIF = Proteção contra Envenenamento de Dados, Prompt Injection e Vazamentos',
          examKeywords: ['SAIF', 'Framework de IA segura', 'IAM', 'Privacidade', 'Auditorias contínuas'],
        },
      ],
    },
  },
];

export const CATEGORY_MAP: Record<CategoryId, CategoryInfo> = CATEGORIES.reduce(
  (acc, item) => {
    acc[item.id] = item;
    return acc;
  },
  {} as Record<CategoryId, CategoryInfo>
);
