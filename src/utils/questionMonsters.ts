import { QuizQuestion } from '../types/quiz';

export type MonsterArchetype =
  | 'blackbox_mimic'
  | 'mirage_jester'
  | 'outdated_golem'
  | 'silo_hydra'
  | 'bias_gargoyle'
  | 'tensor_behemoth'
  | 'chimera_boss'
  | 'archon_boss'
  | 'colossus_boss'
  | 'oracle_boss'
  | 'specter_boss'
  | 'sentinel_boss'
  | 'golem_boss';

export type FinisherEffectType =
  | 'crystal_laser'
  | 'golden_anchor'
  | 'prism_flash'
  | 'clockwork_slash'
  | 'thunder_tensor'
  | 'justice_hammer'
  | 'thermal_nova';

export interface QuestionMonster {
  questionId: string;
  numberLabel: string;
  name: string;
  epithet: string;
  problemPersonified: string;
  finisherMoveName: string;
  deathQuote: string;
  imagePath: string;
  accentHex: string;
  finisherType: FinisherEffectType;
}

const ARCHETYPE_IMAGES: Record<MonsterArchetype, string> = {
  blackbox_mimic: '/src/assets/images/monster_blackbox_mimic_1796240465040.jpg',
  mirage_jester: '/src/assets/images/monster_mirage_phantom_1796240466022.jpg',
  outdated_golem: '/src/assets/images/monster_outdated_zombie_1796240467207.jpg',
  silo_hydra: '/src/assets/images/monster_silo_hydra_1796240467516.jpg',
  bias_gargoyle: '/src/assets/images/monster_bias_gargoyle_1796240468094.jpg',
  tensor_behemoth: '/src/assets/images/monster_latency_slime_1796240469090.jpg',
  chimera_boss: '/src/assets/images/gail_boss_chimera_1796239380399.jpg',
  archon_boss: '/src/assets/images/gail_boss_agent_archon_1796239380563.jpg',
  colossus_boss: '/src/assets/images/gail_boss_vertex_colossus_1796239381166.jpg',
  oracle_boss: '/src/assets/images/gail_boss_zeroshot_oracle_1796239916487.jpg',
  specter_boss: '/src/assets/images/gail_boss_rag_specter_1796239916560.jpg',
  sentinel_boss: '/src/assets/images/gail_boss_saif_sentinel_1796239917517.jpg',
  golem_boss: '/src/assets/images/gail_boss_data_golem_1796239915292.jpg',
};

const SPECIFIC_MONSTER_NAMES: Record<
  string,
  {
    name: string;
    epithet: string;
    problemPersonified: string;
    finisherMoveName: string;
    deathQuote: string;
    archetype: MonsterArchetype;
    finisherType: FinisherEffectType;
    accentHex: string;
  }
> = {
  q1: {
    name: 'Mímico da Caixa-Preta do RH',
    epithet: 'Engolidor de Currículos Sem Explicação',
    problemPersonified: 'Esconde os critérios de triagem e exclui candidatos no escuro.',
    finisherMoveName: 'Raio de Cristal da IA Explicável',
    deathQuote: '“NÃÃÃO! Meus critérios ocultos ficaram 100% transparentes!”',
    archetype: 'blackbox_mimic',
    finisherType: 'crystal_laser',
    accentHex: '#2DD4BF',
  },
  q2: {
    name: 'Devorador de Vocabulário Restrito',
    epithet: 'Inimigo da Generalização',
    problemPersonified: 'Duvida do poder de treino massivo e adaptável dos LLMs.',
    finisherMoveName: 'Impacto Colossal de Fundação',
    deathQuote: '“Impossível! Esse LLM domina dados massivos e qualquer tarefa!”',
    archetype: 'chimera_boss',
    finisherType: 'prism_flash',
    accentHex: '#A855F7',
  },
  q3: {
    name: 'Sabotador de Rotas Cegas',
    epithet: 'Ladrão de Entregas Urbanas',
    problemPersonified: 'Quer impedir o robô de aprender com avaliações positivas e negativas.',
    finisherMoveName: 'Choque de Recompensa por Reforço',
    deathQuote: '“Maldito feedback! O robô aprendeu a rota perfeita!”',
    archetype: 'golem_boss',
    finisherType: 'thunder_tensor',
    accentHex: '#38BDF8',
  },
  q4: {
    name: 'Autômato Passivo Sem Ação',
    epithet: 'Estátua da Inércia',
    problemPersonified: 'Acha que IA é só tela ou banco de dados, incapaz de usar ferramentas e decidir.',
    finisherMoveName: 'Lâmina do Agente Autônomo',
    deathQuote: '“Ele analisa, usa ferramentas e decide sozinho?! Fui destruído!”',
    archetype: 'archon_boss',
    finisherType: 'clockwork_slash',
    accentHex: '#EC4899',
  },
  q5: {
    name: 'Barão do Estúdio Fotográfico Lento',
    epithet: 'Cobrador de Ensaios Caríssimos',
    problemPersonified: 'Trava campanhas publicitárias com sessões de fotos demoradas.',
    finisherMoveName: 'Flash Fotorrealista do Imagen',
    deathQuote: '“Minhas lentes antigas! O Imagen gerou fotos perfeitas só com texto!”',
    archetype: 'mirage_jester',
    finisherType: 'prism_flash',
    accentHex: '#F472B6',
  },
  q6: {
    name: 'Carcereiro do Fornecedor Único',
    epithet: 'Senhor das Correntes do Lock-in',
    problemPersonified: 'Tenta prender a empresa a uma única tecnologia fechada.',
    finisherMoveName: 'Quebra-Correntes da Abordagem Aberta',
    deathQuote: '“Minhas travas proprietárias se partiram com o ecossistema aberto!”',
    archetype: 'blackbox_mimic',
    finisherType: 'justice_hammer',
    accentHex: '#38BDF8',
  },
  q7: {
    name: 'Monstro da Pilha de Relatórios',
    epithet: 'Soterrador de Consultores',
    problemPersonified: 'Esconde tendências em dezenas de documentos longos e desconexos.',
    finisherMoveName: 'Feixe Sintetizador do Gemini Notebook',
    deathQuote: '“Meus relatórios gigantes foram conectados e resumidos em segundos!”',
    archetype: 'outdated_golem',
    finisherType: 'golden_anchor',
    accentHex: '#10B981',
  },
  q8: {
    name: 'Hidra dos Silos do Supermercado',
    epithet: 'Emaranhado de Vendas, Estoque e Marketing',
    problemPersonified: 'Faz funcionários perderem horas caçando dados em sistemas separados.',
    finisherMoveName: 'Corte Unificador do Gemini Enterprise',
    deathQuote: '“Meus silos foram centralizados! Os funcionários enxergam tudo agora!”',
    archetype: 'silo_hydra',
    finisherType: 'clockwork_slash',
    accentHex: '#60A5FA',
  },
  q9: {
    name: 'Quimera das Ferramentas Fragmentadas',
    epithet: 'Gerador de Retrabalho em ML',
    problemPersonified: 'Separa equipes de tecnologia em ferramentas incompatíveis sem escala.',
    finisherMoveName: 'Trovão Unificado da Vertex AI',
    deathQuote: '“Desenvolvimento, implantação e monitoramento em uma só plataforma?! Adeus!”',
    archetype: 'colossus_boss',
    finisherType: 'thunder_tensor',
    accentHex: '#3B82F6',
  },
  q10: {
    name: 'Golem do Manual Desatualizado',
    epithet: 'Congelado no Treinamento Original',
    problemPersonified: 'Não sabe responder sobre recursos recém-lançados do software.',
    finisherMoveName: 'Arpão Dourado da RAG',
    deathQuote: '“A RAG buscou a documentação nova sem nem precisar me retreinar!”',
    archetype: 'outdated_golem',
    finisherType: 'golden_anchor',
    accentHex: '#34D399',
  },
  q11: {
    name: 'Bobo da Miragem Financeira',
    epithet: 'Falsificador de Comunicados de Imprensa',
    problemPersonified: 'Inventa receitas trimestrais e notícias que nunca existiram com total convicção.',
    finisherMoveName: 'Dissipador de Alucinações',
    deathQuote: '“Minha receita inventada da startup virou fumaça! Era pura Alucinação!”',
    archetype: 'mirage_jester',
    finisherType: 'prism_flash',
    accentHex: '#C084FC',
  },
  q12: {
    name: 'Fantasma das Políticas Antigas',
    epithet: 'Semeador de Confusão no RH',
    problemPersonified: 'Entrega regras internas velhas e imprecisas aos colaboradores.',
    finisherMoveName: 'Âncora Suprema de Embasamento',
    deathQuote: '“Fui preso aos documentos oficiais mais recentes pelo Embasamento!”',
    archetype: 'specter_boss',
    finisherType: 'golden_anchor',
    accentHex: '#10B981',
  },
  q13: {
    name: 'Espectro da Apresentação Estática',
    epithet: 'Inimigo do Vídeo Personalizado',
    problemPersonified: 'Impede a equipe de vendas de transformar briefings em vídeos dinâmicos.',
    finisherMoveName: 'Projeção Cinematográfica do Veo',
    deathQuote: '“O Google Veo transformou os dados dos clientes em vídeo dinâmico!”',
    archetype: 'oracle_boss',
    finisherType: 'thermal_nova',
    accentHex: '#F59E0B',
  },
  q14: {
    name: 'Hidra do Atendimento Fragmentado',
    epithet: 'Caos de Telefone, E-mail e Chat',
    problemPersonified: 'Deixa o suporte do varejista desconectado e sem escala na nuvem.',
    finisherMoveName: 'Convergência Omnichannel CCaaS',
    deathQuote: '“Todos os canais foram unificados na Central de Atendimento do Google Cloud!”',
    archetype: 'silo_hydra',
    finisherType: 'thunder_tensor',
    accentHex: '#38BDF8',
  },
};

export function getMonsterForQuestion(question: QuizQuestion, index: number): QuestionMonster {
  const numStr = `#${String(index + 1).padStart(2, '0')}`;
  const specific = SPECIFIC_MONSTER_NAMES[question.id];

  if (specific) {
    return {
      questionId: question.id,
      numberLabel: numStr,
      name: specific.name,
      epithet: specific.epithet,
      problemPersonified: specific.problemPersonified,
      finisherMoveName: specific.finisherMoveName,
      deathQuote: specific.deathQuote,
      imagePath: ARCHETYPE_IMAGES[specific.archetype],
      accentHex: specific.accentHex,
      finisherType: specific.finisherType,
    };
  }

  const correctTexts = question.options
    .filter((o) => o.isCorrect)
    .map((o) => o.text.toLowerCase())
    .join(' ');
  const promptLower = question.prompt.toLowerCase();

  // Dynamic creature synthesis for questions q15..q88 based on exact topic
  if (correctTexts.includes('alucinaç') || promptLower.includes('veo') || correctTexts.includes('imagen') || correctTexts.includes('difusão')) {
    return {
      questionId: question.id,
      numberLabel: numStr,
      name: `Ilusionista Multimodal ${numStr}`,
      epithet: 'Distorcedor de Mídia e Fatos',
      problemPersonified: 'Tenta confundir você sobre modelos de imagem (Imagen), vídeo (Veo) e alucinações.',
      finisherMoveName: 'Ruptura Prismática Multimodal',
      deathQuote: '“Minhas ilusões visuais se estilhaçaram diante do modelo certo!”',
      imagePath: ARCHETYPE_IMAGES.mirage_jester,
      accentHex: '#C084FC',
      finisherType: 'prism_flash',
    };
  }

  if (
    correctTexts.includes('embasamento') ||
    correctTexts.includes('recuperação') ||
    correctTexts.includes('notebook') ||
    question.category === 'rag_embasamento'
  ) {
    return {
      questionId: question.id,
      numberLabel: numStr,
      name: `Golem Desancorado ${numStr}`,
      epithet: 'Guardião dos Pergaminhos Sem Fonte',
      problemPersonified: 'Bloqueia o acesso a fontes externas verificáveis, RAG e NotebookLM.',
      finisherMoveName: 'Impacto da Âncora Dourada (RAG & Grounding)',
      deathQuote: '“A âncora da verdade verificável despedaçou minha armadura de pedra!”',
      imagePath: ARCHETYPE_IMAGES.outdated_golem,
      accentHex: '#10B981',
      finisherType: 'golden_anchor',
    };
  }

  if (
    correctTexts.includes('viés') ||
    correctTexts.includes('vieses') ||
    correctTexts.includes('tendenciosos') ||
    correctTexts.includes('auditorias') ||
    correctTexts.includes('saif') ||
    correctTexts.includes('criptografados') ||
    correctTexts.includes('proteger os dados') ||
    question.category === 'etica_seguranca'
  ) {
    const isBias =
      correctTexts.includes('auditorias') ||
      correctTexts.includes('tendenciosos') ||
      promptLower.includes('empréstimo');
    return {
      questionId: question.id,
      numberLabel: numStr,
      name: isBias ? `Gárgula da Balança Viciada ${numStr}` : `Mímico da Brecha Oculta ${numStr}`,
      epithet: isBias ? 'Amplificador de Desigualdades' : 'Ameaça ao Treinamento Seguro',
      problemPersonified: isBias
        ? 'Inclina decisões com dados incompletos e foge de auditorias regulares.'
        : 'Tenta violar dados de treinamento, parâmetros e padrões SAIF.',
      finisherMoveName: isBias ? 'Martelo Dourado da Equidade' : 'Julgamento Blindado SAIF',
      deathQuote: '“A transparência, a criptografia e a justiça me pulverizaram!”',
      imagePath: isBias ? ARCHETYPE_IMAGES.bias_gargoyle : ARCHETYPE_IMAGES.blackbox_mimic,
      accentHex: '#14B8A6',
      finisherType: 'justice_hammer',
    };
  }

  if (question.category === 'agentes') {
    const isSilo =
      correctTexts.includes('gemini enterprise') ||
      promptLower.includes('gemini enterprise') ||
      promptLower.includes('espalhadas');
    return {
      questionId: question.id,
      numberLabel: numStr,
      name: isSilo ? `Hidra dos Dados Espalhados ${numStr}` : `Sentinela do Loop Quebrado ${numStr}`,
      epithet: isSilo ? 'Bloqueadora da Produtividade Interna' : 'Desafiante da Arquitetura de Agentes',
      problemPersonified: isSilo
        ? 'Esconde informações corporativas em múltiplos sistemas desconectados.'
        : 'Testa seu domínio sobre Loop de Raciocínio, Ferramentas, Extensões e Camadas.',
      finisherMoveName: 'Tempestade de Engrenagens Multiagente',
      deathQuote: '“O Loop de Raciocínio e as Ferramentas cortaram todos os meus cabos!”',
      imagePath: isSilo ? ARCHETYPE_IMAGES.silo_hydra : ARCHETYPE_IMAGES.archon_boss,
      accentHex: '#EC4899',
      finisherType: 'clockwork_slash',
    };
  }

  if (question.category === 'prompts_workspace') {
    return {
      questionId: question.id,
      numberLabel: numStr,
      name: `Feiticeiro do Comando Ambíguo ${numStr}`,
      epithet: 'Mestre da Temperatura Instável',
      problemPersonified: 'Confunde técnicas Zero-Shot, Personas, Gems, Informações Salvas e Temperatura.',
      finisherMoveName: 'Supernova Térmica do Oráculo',
      deathQuote: '“Seu comando foi tão preciso que desintegrou minha máscara!”',
      imagePath: ARCHETYPE_IMAGES.oracle_boss,
      accentHex: '#F59E0B',
      finisherType: 'thermal_nova',
    };
  }

  if (question.category === 'cloud_mlops') {
    return {
      questionId: question.id,
      numberLabel: numStr,
      name: `Behemoth do Gargalo de Tensores ${numStr}`,
      epithet: 'Esmagador de Chips e Pipelines',
      problemPersonified: 'Trava o ciclo de MLOps, GPUs/TPUs, Model Garden, AutoML e escala corporativa.',
      finisherMoveName: 'Sobrecarga Paralela de TPUs Vertex',
      deathQuote: '“O processamento paralelo do Google Cloud derreteu minha couraça!”',
      imagePath: ARCHETYPE_IMAGES.tensor_behemoth,
      accentHex: '#3B82F6',
      finisherType: 'thunder_tensor',
    };
  }

  return {
    questionId: question.id,
    numberLabel: numStr,
    name: `Colosso de Dados Brutos ${numStr}`,
    epithet: 'Guardião dos Fundamentos de ML',
    problemPersonified: 'Desafia sua base sobre dados rotulados, não estruturados, reforço e ciclo de ML.',
    finisherMoveName: 'Golpe Alquímico de Machine Learning',
    deathQuote: '“Meus blocos de dados brutos foram limpos, rotulados e derrotados!”',
    imagePath: ARCHETYPE_IMAGES.golem_boss,
    accentHex: '#0EA5E9',
    finisherType: 'crystal_laser',
  };
}
