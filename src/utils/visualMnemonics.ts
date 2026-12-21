import { QuizQuestion } from '../types/quiz';
import { MnemonicSoundSignature } from './sound';

export interface VisualMnemonic {
  id: string;
  title: string;
  examTrigger: string;
  mentalImage: string;
  /** Short, rhythmic 3-5 second spoken cue designed to stick in memory on exam day */
  audioHook: string;
  soundSignature: MnemonicSoundSignature;
  accentColor: string;
  glyphType:
    | 'anchor_rag'
    | 'prism_imagen'
    | 'film_veo'
    | 'mirage_hallucination'
    | 'loop_agent'
    | 'gamepad_rl'
    | 'tag_labeled'
    | 'thermometer_temp'
    | 'mask_persona'
    | 'shield_saif'
    | 'glass_explainable'
    | 'scale_fairness'
    | 'gem_crystal'
    | 'notebook_lens'
    | 'tower_vertex'
    | 'chip_tpu'
    | 'code_wand'
    | 'headset_ccaas'
    | 'foundation_pillar'
    | 'enterprise_hub'
    | 'pipeline_ml'
    | 'human_loop';
}

export const ALL_MNEMONIC_ARCHIVE: VisualMnemonic[] = [
  {
    id: 'explainable_ai',
    title: 'Cristal Transparente (IA Explicável)',
    examTrigger: 'Falta de transparência ou não saber POR QUE a IA excluiu alguém → IA Explicável',
    mentalImage:
      'Imagine uma caixa-preta opaca se transformando em um cristal de vidro transparente onde você enxerga cada engrenagem da decisão.',
    audioHook:
      'Guarde para a prova: não sabe por que a IA tomou aquela decisão? Abra a caixa-preta com IA Explicável!',
    soundSignature: 'shield_bell',
    accentColor: '#2DD4BF',
    glyphType: 'glass_explainable',
  },
  {
    id: 'hallucination',
    title: 'Miragem no Deserto (Alucinação)',
    examTrigger: 'IA inventa fatos, receitas ou comunicados com total confiança → Alucinação',
    mentalImage:
      'Lembre-se do Dragão Quimera soprando fumaça que forma um castelo falso no ar: parece real, mas não existe!',
    audioHook:
      'Alerta de prova: IA inventou um fato com cara de verdade absoluta? Isso é Alucinação! Combata com Embasamento e RAG.',
    soundSignature: 'mirage_glitch',
    accentColor: '#F472B6',
    glyphType: 'mirage_hallucination',
  },
  {
    id: 'rag_anchor',
    title: 'Gancho Buscador de Livros (RAG)',
    examTrigger: 'Consultar documentação recente SEM retreinar o modelo → RAG',
    mentalImage:
      'Visualize o cérebro da IA lançando um gancho dourado até uma estante de manuais novos antes de responder.',
    audioHook:
      'Regra de ouro da prova: precisa de dados recentes sem gastar retreinando o modelo? Puxe o gancho do RAG!',
    soundSignature: 'anchor_lock',
    accentColor: '#34D399',
    glyphType: 'anchor_rag',
  },
  {
    id: 'grounding',
    title: 'Âncora da Verdade (Embasamento / Grounding)',
    examTrigger: 'Conectar a saída da IA a fontes oficiais verificáveis → Embasamento',
    mentalImage:
      'Imagine uma âncora pesada prendendo o balão da IA diretamente no cofre de documentos oficiais da empresa.',
    audioHook:
      'Lembre na prova: para prender a IA aos fatos reais e documentos oficiais, jogue a âncora do Embasamento, o Grounding!',
    soundSignature: 'anchor_lock',
    accentColor: '#10B981',
    glyphType: 'anchor_rag',
  },
  {
    id: 'imagen_diffusion',
    title: 'Prisma Fotográfico (Imagen & Difusão)',
    examTrigger: 'Gerar imagens fotorrealistas a partir de texto → Imagen (Modelo de Difusão)',
    mentalImage:
      'Imagine uma névoa de pixels coloridos se condensando em uma fotografia de estúdio 8K perfeita.',
    audioHook:
      'Atalho de prova: texto virando foto de estúdio? Imagen com modelo de difusão!',
    soundSignature: 'prism_shimmer',
    accentColor: '#F472B6',
    glyphType: 'prism_imagen',
  },
  {
    id: 'veo_video',
    title: 'Claquete de Cinema (Google Veo)',
    examTrigger: 'Gerar vídeos dinâmicos por prompt (e NÃO painéis de dados ao vivo) → Veo',
    mentalImage:
      'Visualize uma claquete mágica dourada transformando um roteiro de texto em um filme em movimento.',
    audioHook:
      'Dica rápida: Veo é cinema — cria vídeo por prompt, nunca painel de dados em tempo real!',
    soundSignature: 'prism_shimmer',
    accentColor: '#F59E0B',
    glyphType: 'film_veo',
  },
  {
    id: 'reinforcement_learning',
    title: 'Robô com Biscoito & Choque (Reforço)',
    examTrigger: 'Aprender interagindo com o ambiente via feedback/recompensa → Reforço',
    mentalImage:
      'Lembre-se do robô entregador ganhando estrelas douradas (+100) quando acerta a rota e levando um choque vermelho quando atrasa.',
    audioHook:
      'Pense no robô: tentativa, erro, recompensa e penalidade no ambiente? Aprendizado por Reforço!',
    soundSignature: 'neural_spark',
    accentColor: '#38BDF8',
    glyphType: 'gamepad_rl',
  },
  {
    id: 'labeled_data',
    title: 'Carimbo de Etiqueta (Qualidade de Dados)',
    examTrigger: 'E-mails já revisados com categoria = Dados Rotulados; Texto livre = Não Estruturado',
    mentalImage:
      'Imagine envelopes recebendo carimbos neon ("Cobrança", "Suporte") antes de entrar na fornalha do modelo.',
    audioHook:
      'Na prova, lembre do carimbo: tem etiqueta pronta é Dado Rotulado; texto solto, áudio ou PDF é Não Estruturado!',
    soundSignature: 'neural_spark',
    accentColor: '#0EA5E9',
    glyphType: 'tag_labeled',
  },
  {
    id: 'notebooklm',
    title: 'Grimório com Lupa (NotebookLM)',
    examTrigger: 'Cruzar múltiplos relatórios extensos do usuário e gerar sínteses → NotebookLM',
    mentalImage:
      'Visualize um caderno místico onde você joga 10 PDFs e uma lupa holográfica conecta todos os pontos-chave com fios de luz.',
    audioHook:
      'Cruzando vários PDFs e relatórios longos para sintetizar ideias? Abra o NotebookLM!',
    soundSignature: 'anchor_lock',
    accentColor: '#34D399',
    glyphType: 'notebook_lens',
  },
  {
    id: 'temperature',
    title: 'Termômetro de Fogo & Gelo (Temperatura)',
    examTrigger: 'Controlar aleatoriedade e criatividade no AI Studio → Temperatura',
    mentalImage:
      'Frio (0.0) = robô matemático congelado e previsível; Quente (1.0) = chama criativa soltando faíscas poéticas.',
    audioHook:
      'Lembre do termômetro: Temperatura zero é gelo previsível; Temperatura alta é fogo criativo!',
    soundSignature: 'neural_spark',
    accentColor: '#FB923C',
    glyphType: 'thermometer_temp',
  },
  {
    id: 'prompt_persona',
    title: 'Máscara de Teatro & Alvo (Prompts)',
    examTrigger: 'Zero-shot = ZERO exemplos no prompt; Comando de Papel = Máscara de Persona e Tom',
    mentalImage:
      'Imagine a IA vestindo a máscara dourada de um professor motivador ou acertando um alvo de olhos vendados no primeiro tiro (Zero-Shot).',
    audioHook:
      'Grave na mente: Zero-Shot é zero exemplos! Comando de Papel veste a máscara da persona e define o tom!',
    soundSignature: 'prism_shimmer',
    accentColor: '#FBBF24',
    glyphType: 'mask_persona',
  },
  {
    id: 'gems_saved_info',
    title: 'Joias Especialistas (Gems vs. Informações Salvas)',
    examTrigger: 'Vários papéis/estilos diferentes por projeto = Gems; Contexto fixo global = Informações Salvas',
    mentalImage:
      'Visualize um cinto com 3 pedras preciosas (Gems): você toca na safira para virar redator de blog e no rubi para virar social media.',
    audioHook:
      'Diferença clássica de prova: vários especialistas sob medida são Gems; seu contexto fixo em tudo são Informações Salvas!',
    soundSignature: 'prism_shimmer',
    accentColor: '#38BDF8',
    glyphType: 'gem_crystal',
  },
  {
    id: 'gemini_enterprise',
    title: 'Portal Central da Guilda (Gemini Enterprise)',
    examTrigger: 'Funcionários acessando dados espalhados em sistemas internos via agentes → Gemini Enterprise',
    mentalImage:
      'Imagine uma praça central luminosa conectando os túneis de Vendas, Estoque e RH para os funcionários da empresa.',
    audioHook:
      'Funcionários conectando silos internos de vendas, estoque e RH em uma única central de agentes? Gemini Enterprise!',
    soundSignature: 'agent_pulse',
    accentColor: '#60A5FA',
    glyphType: 'enterprise_hub',
  },
  {
    id: 'agent_loop',
    title: 'Engrenagem Viva + Braços Mecânicos (Agentes)',
    examTrigger: 'Agente = Modelo de Fundação (Cérebro) + Loop de Raciocínio + Ferramentas (Mãos)',
    mentalImage:
      'Lembre-se do Arconte Dourado: um cérebro brilhante que gira em loop (Observa → Pensa → Age) usando chaves e engrenagens (Ferramentas/Extensões).',
    audioHook:
      'Ritmo da prova — Agente tem três peças: Cérebro de Fundação, Loop de Raciocínio e Ferramentas nas mãos!',
    soundSignature: 'agent_pulse',
    accentColor: '#F472B6',
    glyphType: 'loop_agent',
  },
  {
    id: 'code_assist',
    title: 'Varinha de Código (Gemini Code Assist)',
    examTrigger: 'Escrever, revisar e depurar código em equipe → Gemini Code Assist / Agente de Código',
    mentalImage:
      'Visualize um mago copiloto ao lado do programador consertando bugs com feixes de código verde.',
    audioHook:
      'Acelerar, revisar e depurar código na IDE da equipe? Gemini Code Assist!',
    soundSignature: 'agent_pulse',
    accentColor: '#38BDF8',
    glyphType: 'code_wand',
  },
  {
    id: 'ccaas',
    title: 'Torre Omnichannel (Google Cloud CCaaS)',
    examTrigger: 'Unificar voz, chat e e-mail em nuvem com escala → Central de Atendimento como Serviço (CCaaS)',
    mentalImage:
      'Imagine três rios (Telefone, E-mail e Chat) se unindo em uma única torre cristalina de atendimento.',
    audioHook:
      'Unificou telefone, chat e e-mail na nuvem com IA? Central de Atendimento como Serviço, o CCaaS!',
    soundSignature: 'cloud_reactor',
    accentColor: '#38BDF8',
    glyphType: 'headset_ccaas',
  },
  {
    id: 'tpu_infra',
    title: 'Reator de Tensores (Camada de Infraestrutura)',
    examTrigger: 'Cálculos de matriz/tensor paralelos e poder bruto = Processadores (GPUs/TPUs) na Infraestrutura',
    mentalImage:
      'Visualize o Colosso Vertex segurando um núcleo elétrico de TPUs que tritura milhares de matrizes ao mesmo tempo.',
    audioHook:
      'Falou em cálculo massivo de tensores e escala de hardware? Camada de Infraestrutura com GPUs e TPUs!',
    soundSignature: 'cloud_reactor',
    accentColor: '#3B82F6',
    glyphType: 'chip_tpu',
  },
  {
    id: 'saif_shield',
    title: 'Escudo Aegis Blindado (SAIF & Segurança)',
    examTrigger: 'Padrões de segurança contra ameaças exclusivas de IA e proteção de treino → SAIF',
    mentalImage:
      'Imagine um cofre de titânio trancando os dados de treinamento e os pesos do modelo com cadeados de luz.',
    audioHook:
      'Segurança feita sob medida contra ameaças próprias de IA? Levante o escudo do Framework SAIF!',
    soundSignature: 'shield_bell',
    accentColor: '#14B8A6',
    glyphType: 'shield_saif',
  },
  {
    id: 'hitl_hand',
    title: 'Mão Humana no Volante (HITL)',
    examTrigger: 'Julgamento crítico, contexto e revisão humana no ciclo → Human-in-the-Loop (HITL)',
    mentalImage:
      'Visualize um piloto humano com a mão firme sobre o comando da nave de IA para aprovar decisões delicadas.',
    audioHook:
      'Decisão sensível que exige supervisão e julgamento crítico? Mantenha o humano no volante: Human-in-the-Loop!',
    soundSignature: 'shield_bell',
    accentColor: '#F59E0B',
    glyphType: 'human_loop',
  },
  {
    id: 'fairness_scale',
    title: 'Balança da Equidade (Mitigação de Viés)',
    examTrigger: 'Evitar injustiças em crédito/RH → Dados diversos no treino + Auditorias regulares',
    mentalImage:
      'Imagine uma balança dourada equilibrando todos os grupos de pessoas sob o olhar constante de um inspetor.',
    audioHook:
      'Para vencer o viés em crédito ou RH na prova: dados diversos no treino e auditorias regulares!',
    soundSignature: 'shield_bell',
    accentColor: '#2DD4BF',
    glyphType: 'scale_fairness',
  },
  {
    id: 'ml_pipeline',
    title: 'Esteira Alquímica (Ciclo de ML & MLOps)',
    examTrigger: 'Ordem sagrada: 1. Ingestão/Preparação → 2. Treinamento → 3. Implantação → 4. Gerenciamento',
    mentalImage:
      'Imagine minério bruto sendo lavado (Preparação), fundido em espada (Treino), entregue ao herói (Implantação) e afiado sempre (Gerenciamento).',
    audioHook:
      'Decore a sequência do ciclo de ML: primeiro Ingestão e Preparação, depois Treino, Implantação e Gerenciamento!',
    soundSignature: 'cloud_reactor',
    accentColor: '#38BDF8',
    glyphType: 'pipeline_ml',
  },
  {
    id: 'vertex_platform',
    title: 'Jardim & Cidadela Vertex AI',
    examTrigger: 'Model Garden = Descobrir/Personalizar/Implantar; AutoML = Treinar sem código; Vertex AI = Plataforma unificada',
    mentalImage:
      'Visualize uma cidadela com um jardim de árvores mágicas (Model Garden) onde você colhe modelos prontos e os personaliza.',
    audioHook:
      'Mapa do Google Cloud: plataforma unificada é Vertex AI, catálogo de modelos é Model Garden e sem código é AutoML!',
    soundSignature: 'cloud_reactor',
    accentColor: '#60A5FA',
    glyphType: 'tower_vertex',
  },
  {
    id: 'foundation_core',
    title: 'Pilar dos Modelos de Fundação (GAIL)',
    examTrigger: 'Modelos de Fundação / LLMs = Treinados em dados massivos e diversos, adaptáveis a múltiplas tarefas',
    mentalImage:
      'Imagine um pilar colossal que sustenta dezenas de templos diferentes (texto, código, tradução, resumo) ao mesmo tempo.',
    audioHook:
      'Base da prova: Modelo de Fundação aprende em dados massivos e se adapta a múltiplas tarefas sem começar do zero!',
    soundSignature: 'neural_spark',
    accentColor: '#F59E0B',
    glyphType: 'foundation_pillar',
  },
];

const MNEMONIC_BY_ID: Record<string, VisualMnemonic> = ALL_MNEMONIC_ARCHIVE.reduce(
  (acc, item) => {
    acc[item.id] = item;
    return acc;
  },
  {} as Record<string, VisualMnemonic>
);

export function getVisualMnemonicForQuestion(question: QuizQuestion): VisualMnemonic {
  const correctTexts = question.options
    .filter((o) => o.isCorrect)
    .map((o) => o.text.toLowerCase())
    .join(' ');
  const fullText = `${question.prompt.toLowerCase()} ${correctTexts} ${question.pedagogicalExplanation.toLowerCase()}`;

  if (
    correctTexts.includes('explicáve') ||
    fullText.includes('falta de transparência') ||
    fullText.includes('ia explicável')
  ) {
    return MNEMONIC_BY_ID.explainable_ai;
  }

  if (correctTexts.includes('alucinaç') || fullText.includes('comunicado de imprensa')) {
    return MNEMONIC_BY_ID.hallucination;
  }

  if (
    correctTexts.includes('geração aumentada') ||
    correctTexts.includes('(rag)') ||
    fullText.includes('fluxo de trabalho de geração aumentada')
  ) {
    return MNEMONIC_BY_ID.rag_anchor;
  }

  if (correctTexts.includes('embasamento') || fullText.includes('técnicas de embasamento')) {
    return MNEMONIC_BY_ID.grounding;
  }

  if (correctTexts.includes('imagen') || correctTexts.includes('modelo de difusão')) {
    return MNEMONIC_BY_ID.imagen_diffusion;
  }

  if (
    correctTexts.includes('veo') ||
    question.prompt.toLowerCase().includes('usar o veo')
  ) {
    return MNEMONIC_BY_ID.veo_video;
  }

  if (
    correctTexts.includes('reforço') ||
    question.prompt.toLowerCase().includes('aprendizado por reforço')
  ) {
    return MNEMONIC_BY_ID.reinforcement_learning;
  }

  if (
    correctTexts.includes('dados rotulados') ||
    correctTexts.includes('dados não estruturados') ||
    correctTexts.includes('consistência')
  ) {
    return MNEMONIC_BY_ID.labeled_data;
  }

  if (
    correctTexts.includes('notebook') ||
    question.prompt.toLowerCase().includes('notebooklm')
  ) {
    return MNEMONIC_BY_ID.notebooklm;
  }

  if (correctTexts.includes('temperatura')) {
    return MNEMONIC_BY_ID.temperature;
  }

  if (
    correctTexts.includes('zero-shot') ||
    correctTexts.includes('professor prestativo') ||
    correctTexts.includes('persona') ||
    question.prompt.toLowerCase().includes('comandos de papel')
  ) {
    return MNEMONIC_BY_ID.prompt_persona;
  }

  if (
    correctTexts.includes('gems') ||
    correctTexts.includes('informações salvas') ||
    /\bgems?\b/i.test(question.prompt)
  ) {
    return MNEMONIC_BY_ID.gems_saved_info;
  }

  if (correctTexts.includes('code assist') || correctTexts.includes('agente de código')) {
    return MNEMONIC_BY_ID.code_assist;
  }

  if (
    correctTexts.includes('gemini enterprise') ||
    question.prompt.toLowerCase().includes('gemini enterprise')
  ) {
    return MNEMONIC_BY_ID.gemini_enterprise;
  }

  if (
    correctTexts.includes('loop de raciocínio') ||
    correctTexts.includes('raciocínio de repetição') ||
    correctTexts.includes('multiagente') ||
    correctTexts.includes('extensões e plug-ins') ||
    question.category === 'agentes'
  ) {
    return MNEMONIC_BY_ID.agent_loop;
  }

  if (correctTexts.includes('central de atendimento') || correctTexts.includes('híbrida')) {
    return MNEMONIC_BY_ID.ccaas;
  }

  if (
    correctTexts.includes('processadores de hardware') ||
    correctTexts.includes('armazenamento de alto desempenho') ||
    fullText.includes('infraestrutura')
  ) {
    return MNEMONIC_BY_ID.tpu_infra;
  }

  if (
    correctTexts.includes('saif') ||
    correctTexts.includes('criptografados') ||
    correctTexts.includes('proteger os dados de treinamento')
  ) {
    return MNEMONIC_BY_ID.saif_shield;
  }

  if (
    correctTexts.includes('human in the loop') ||
    correctTexts.includes('integrar a experiência humana')
  ) {
    return MNEMONIC_BY_ID.hitl_hand;
  }

  if (
    correctTexts.includes('auditorias regulares') ||
    correctTexts.includes('resultados tendenciosos')
  ) {
    return MNEMONIC_BY_ID.fairness_scale;
  }

  if (
    correctTexts.includes('ingestão e preparação') ||
    correctTexts.includes('coletar, limpar e transformar') ||
    correctTexts.includes('mlops')
  ) {
    return MNEMONIC_BY_ID.ml_pipeline;
  }

  if (
    correctTexts.includes('vertex ai') ||
    correctTexts.includes('model garden') ||
    correctTexts.includes('automl')
  ) {
    return MNEMONIC_BY_ID.vertex_platform;
  }

  return MNEMONIC_BY_ID.foundation_core;
}
