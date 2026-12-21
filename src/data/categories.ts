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
            'Comandante! Na Ilha da Gênese, domine os três caminhos do Machine Learning: dados com rótulo são Supervisionado; sem rótulo, Não Supervisionado; e tentativa, erro e recompensa... é Aprendizado por Reforço!',
          visualRule: 'Etiqueta = Supervisionado | Lupa de Grupos = Não Supervisionado | Troféu de Recompensa = Reforço',
          examKeywords: ['Dados rotulados', 'Supervisionado', 'Não supervisionado', 'Aprendizado por reforço'],
        },
        {
          id: 's1-data-quality',
          headline: '2. Dados Estruturados vs. Não Estruturados e Ciclo de ML',
          spokenNarration:
            'Lembre-se do ciclo sagrado do Machine Learning: tudo começa na ingestão e preparação dos dados! Só depois vêm o treinamento, a implantação em produção e o gerenciamento contínuo.',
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
            'Conheça o quarteto de fundação do Google: Gemini é multimodal; Gemma traz pesos abertos; Imagen cria fotos fotorrealistas por difusão; e Veo gera vídeos cinematográficos!',
          visualRule: 'Gemini (Multimodal) · Gemma (Aberto) · Imagen (Foto/Difusão) · Veo (Cinema/Vídeo)',
          examKeywords: ['Gemini', 'Gemma', 'Imagen', 'Veo', 'Modelos de difusão'],
        },
        {
          id: 's2-limitations',
          headline: '2. Alucinações, Limite de Conhecimento e Janela de Contexto',
          spokenNarration:
            'Cuidado com a Quimera! Quando a IA inventa fatos ou citações com total convicção, isso é Alucinação. E sem fontes externas, ela fica presa ao limite de conhecimento do treino!',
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
            'No Oráculo dos Prompts, a temperatura comanda o destino: perto de zero é gelo previsível; alta é fogo criativo! E lembre: Zero-Shot significa zero exemplos no comando.',
          visualRule: '0 exemplos = Zero-Shot | N exemplos = Few-Shot | Termômetro Frio = Preciso / Quente = Criativo',
          examKeywords: ['Zero-shot', 'Few-shot', 'Persona', 'Temperatura', 'Top-p'],
        },
        {
          id: 's3-workspace-gems',
          headline: '2. Gems, Informações Salvas e Gemini para Google Workspace',
          spokenNarration:
            'Para tarefas recorrentes, crie um especialista chamado Gem! Já as Informações Salvas guardam suas preferências fixas, enquanto o Gemini no Workspace acelera Docs, Gmail, Planilhas e Meet.',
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
            'A arma definitiva contra alucinações chegou! Quando precisar de dados novos da empresa sem gastar retreinando o modelo... lance a âncora dourada do RAG e do embasamento!',
          visualRule: 'Pergunta → Busca na Base da Empresa → Injeta Contexto → Resposta Verificável Sem Retreinar',
          examKeywords: ['RAG', 'Geração aumentada por recuperação', 'Embasamento', 'Grounding'],
        },
        {
          id: 's4-notebooklm',
          headline: '2. NotebookLM e Vertex AI Search (Agent Platform para Pesquisa)',
          spokenNarration:
            'Diante de dezenas de relatórios e PDFs extensos, abra o NotebookLM! Ele conecta suas fontes carregadas, cria sínteses precisas com citações rastreáveis e gera até resumos em áudio.',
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
            'Grave a torre das cinco camadas da IA generativa, da base ao topo: Infraestrutura, Modelos, Plataformas, Agentes e, lá no alto, os Aplicativos finais!',
          visualRule: '1. Infraestrutura → 2. Modelos → 3. Plataformas → 4. Agentes → 5. Aplicativos',
          examKeywords: ['Infraestrutura', 'Modelos', 'Plataformas', 'Agentes', 'Aplicativos'],
        },
        {
          id: 's5-agent-loop',
          headline: '2. Loop de Raciocínio, Ferramentas e Sistemas Multiagentes',
          spokenNarration:
            'Entramos na Seção Dois — trinta e cinco por cento da prova! Um Agente de IA une três forças: modelo de fundação, loop de raciocínio e ferramentas para agir com autonomia!',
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
            'Na Cidadela Vertex AI você unifica treino, implantação e monitoramento! Dentro dela, o Model Garden reúne os modelos, o AutoML dispensa código complexo, e as TPUs aceleram tensores em paralelo.',
          visualRule: 'Vertex AI (Plataforma) · Model Garden (Catálogo) · AutoML (Sem Código) · TPU (Hardware IA)',
          examKeywords: ['Vertex AI', 'Model Garden', 'AutoML', 'TPU', 'Google AI Studio'],
        },
        {
          id: 's6-ccaas-strategy',
          headline: '2. Atendimento ao Cliente (CCaaS) e Estratégia Top-Down + Bottom-Up',
          spokenNarration:
            'No atendimento ao cliente, combine Conversational Agents para autoatendimento, Agent Assist apoiando o humano e Insights nas análises — unindo visão Top-Down com experimentação Bottom-Up!',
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
            'Na Fortaleza SAIF, transparência é lei! Se a IA exclui candidatos sem explicar o porquê, aplique IA Explicável, dados diversos, auditorias contínuas e supervisão humana, o Human-in-the-Loop!',
          visualRule: 'Caixa-Preta → Cristal da IA Explicável (XAI) + Human-in-the-Loop (HITL)',
          examKeywords: ['IA explicável', 'Caixa-preta', 'Mitigação de vieses', 'Human-in-the-loop'],
        },
        {
          id: 's7-saif-security',
          headline: '2. Framework de IA Segura (SAIF) e Governança no Ciclo de Vida',
          spokenNarration:
            'Ergam o Escudo SAIF! O Framework de IA Segura do Google protege seus pipelines contra injeção de comando, envenenamento de dados e vazamentos do início ao fim do ciclo!',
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
