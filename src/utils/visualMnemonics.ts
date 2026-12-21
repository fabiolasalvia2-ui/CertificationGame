import { QuizQuestion } from '../types/quiz';

export interface VisualMnemonic {
  id: string;
  title: string;
  examTrigger: string;
  mentalImage: string;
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
    return {
      id: 'explainable_ai',
      title: 'Cristal Transparente (IA Explicável)',
      examTrigger: 'Falta de transparência ou não saber POR QUE a IA excluiu alguém → IA Explicável',
      mentalImage:
        'Imagine uma caixa-preta opaca se transformando em um cristal de vidro transparente onde você enxerga cada engrenagem da decisão.',
      accentColor: '#2DD4BF',
      glyphType: 'glass_explainable',
    };
  }

  if (correctTexts.includes('alucinaç') || fullText.includes('comunicado de imprensa')) {
    return {
      id: 'hallucination',
      title: 'Miragem no Deserto (Alucinação)',
      examTrigger: 'IA inventa fatos, receitas ou comunicados com total confiança → Alucinação',
      mentalImage:
        'Lembre-se do Dragão Quimera soprando fumaça roxa que forma um castelo falso no ar: parece real, mas não existe!',
      accentColor: '#C084FC',
      glyphType: 'mirage_hallucination',
    };
  }

  if (
    correctTexts.includes('geração aumentada') ||
    correctTexts.includes('(rag)') ||
    fullText.includes('fluxo de trabalho de geração aumentada')
  ) {
    return {
      id: 'rag_anchor',
      title: 'Gancho Buscador de Livros (RAG)',
      examTrigger: 'Consultar documentação recente SEM retreinar o modelo → RAG',
      mentalImage:
        'Visualize o cérebro da IA lançando um gancho dourado até uma estante de manuais novos antes de responder.',
      accentColor: '#34D399',
      glyphType: 'anchor_rag',
    };
  }

  if (correctTexts.includes('embasamento') || fullText.includes('técnicas de embasamento')) {
    return {
      id: 'grounding',
      title: 'Âncora da Verdade (Embasamento / Grounding)',
      examTrigger: 'Conectar a saída da IA a fontes oficiais verificáveis → Embasamento',
      mentalImage:
        'Imagine uma âncora pesada prendendo o balão da IA diretamente no cofre de documentos oficiais da empresa.',
      accentColor: '#10B981',
      glyphType: 'anchor_rag',
    };
  }

  if (correctTexts.includes('imagen') || correctTexts.includes('modelo de difusão')) {
    return {
      id: 'imagen_diffusion',
      title: 'Prisma Fotográfico (Imagen & Difusão)',
      examTrigger: 'Gerar imagens fotorrealistas a partir de texto → Imagen (Modelo de Difusão)',
      mentalImage:
        'Imagine uma névoa de pixels coloridos se condensando em uma fotografia de estúdio 8K perfeita.',
      accentColor: '#F472B6',
      glyphType: 'prism_imagen',
    };
  }

  if (
    correctTexts.includes('veo') ||
    question.prompt.toLowerCase().includes('usar o veo')
  ) {
    return {
      id: 'veo_video',
      title: 'Claquete de Cinema (Google Veo)',
      examTrigger: 'Gerar vídeos dinâmicos por prompt (e NÃO painéis de dados ao vivo) → Veo',
      mentalImage:
        'Visualize uma claquete mágica dourada transformando um roteiro de texto em um filme em movimento.',
      accentColor: '#F59E0B',
      glyphType: 'film_veo',
    };
  }

  if (
    correctTexts.includes('reforço') ||
    question.prompt.toLowerCase().includes('aprendizado por reforço')
  ) {
    return {
      id: 'reinforcement_learning',
      title: 'Robô com Biscoito & Choque (Reforço)',
      examTrigger: 'Aprender interagindo com o ambiente via feedback/recompensa → Reforço',
      mentalImage:
        'Lembre-se do robô entregador ganhando estrelas douradas (+100) quando acerta a rota e levando um choque vermelho quando atrasa.',
      accentColor: '#38BDF8',
      glyphType: 'gamepad_rl',
    };
  }

  if (
    correctTexts.includes('dados rotulados') ||
    correctTexts.includes('dados não estruturados') ||
    correctTexts.includes('consistência')
  ) {
    return {
      id: 'labeled_data',
      title: 'Carimbo de Etiqueta (Qualidade de Dados)',
      examTrigger: 'E-mails já revisados com categoria = Dados Rotulados; Texto livre = Não Estruturado',
      mentalImage:
        'Imagine envelopes recebendo carimbos neon ("Cobrança", "Suporte") antes de entrar na fornalha do modelo.',
      accentColor: '#0EA5E9',
      glyphType: 'tag_labeled',
    };
  }

  if (
    correctTexts.includes('notebook') ||
    question.prompt.toLowerCase().includes('notebooklm')
  ) {
    return {
      id: 'notebooklm',
      title: 'Grimório com Lupa (NotebookLM)',
      examTrigger: 'Cruzar múltiplos relatórios extensos do usuário e gerar sínteses → NotebookLM',
      mentalImage:
        'Visualize um caderno místico onde você joga 10 PDFs e uma lupa holográfica conecta todos os pontos-chave com fios de luz.',
      accentColor: '#34D399',
      glyphType: 'notebook_lens',
    };
  }

  if (correctTexts.includes('temperatura')) {
    return {
      id: 'temperature',
      title: 'Termômetro deFogo & Gelo (Temperatura)',
      examTrigger: 'Controlar aleatoriedade e criatividade no AI Studio → Temperatura',
      mentalImage:
        'Frio (0.0) = robô matemático congelado e previsível; Quente (1.0) = chama criativa soltando faíscas poéticas.',
      accentColor: '#FB923C',
      glyphType: 'thermometer_temp',
    };
  }

  if (
    correctTexts.includes('zero-shot') ||
    correctTexts.includes('professor prestativo') ||
    correctTexts.includes('persona') ||
    question.prompt.toLowerCase().includes('comandos de papel')
  ) {
    return {
      id: 'prompt_persona',
      title: 'Máscara de Teatro & Alvo (Prompts)',
      examTrigger: 'Zero-shot = ZERO exemplos no prompt; Comando de Papel = Máscara de Persona e Tom',
      mentalImage:
        'Imagine a IA vestindo a máscara dourada de um professor motivador ou acertando um alvo de olhos vendados no primeiro tiro (Zero-Shot).',
      accentColor: '#FBBF24',
      glyphType: 'mask_persona',
    };
  }

  if (
    correctTexts.includes('gems') ||
    correctTexts.includes('informações salvas') ||
    question.prompt.toLowerCase().includes('gem ')
  ) {
    return {
      id: 'gems_saved_info',
      title: 'Joias Especialistas (Gems vs. Informações Salvas)',
      examTrigger: 'Vários papéis/estilos diferentes por projeto = Gems; Contexto fixo global = Informações Salvas',
      mentalImage:
        'Visualize um cinto com 3 pedras preciosas (Gems): você toca na safira para virar redator de blog e no rubi para virar social media.',
      accentColor: '#A855F7',
      glyphType: 'gem_crystal',
    };
  }

  if (
    correctTexts.includes('gemini enterprise') ||
    question.prompt.toLowerCase().includes('gemini enterprise')
  ) {
    return {
      id: 'gemini_enterprise',
      title: 'Portal Central da Guilda (Gemini Enterprise)',
      examTrigger: 'Funcionários acessando dados espalhados em sistemas internos via agentes → Gemini Enterprise',
      mentalImage:
        'Imagine uma praça central luminosa conectando os túneis de Vendas, Estoque e RH para os funcionários da empresa.',
      accentColor: '#60A5FA',
      glyphType: 'enterprise_hub',
    };
  }

  if (
    correctTexts.includes('loop de raciocínio') ||
    correctTexts.includes('raciocínio de repetição') ||
    correctTexts.includes('multiagente') ||
    correctTexts.includes('extensões e plug-ins') ||
    question.category === 'agentes'
  ) {
    return {
      id: 'agent_loop',
      title: 'Engrenagem Viva + Braços Mecânicos (Agentes)',
      examTrigger: 'Agente = Modelo de Fundação (Cérebro) + Loop de Raciocínio + Ferramentas (Mãos)',
      mentalImage:
        'Lembre-se do Arconte Dourado: um cérebro brilhante que gira em loop (Observa → Pensa → Age) usando chaves e engrenagens (Ferramentas/Extensões).',
      accentColor: '#F472B6',
      glyphType: 'loop_agent',
    };
  }

  if (correctTexts.includes('code assist') || correctTexts.includes('agente de código')) {
    return {
      id: 'code_assist',
      title: 'Varinha de Código (Gemini Code Assist)',
      examTrigger: 'Escrever, revisar e depurar código em equipe → Gemini Code Assist / Agente de Código',
      mentalImage:
        'Visualize um mago copiloto ao lado do programador consertando bugs com feixes de código verde.',
      accentColor: '#38BDF8',
      glyphType: 'code_wand',
    };
  }

  if (correctTexts.includes('central de atendimento') || correctTexts.includes('híbrida')) {
    return {
      id: 'ccaas',
      title: 'Torre Omnichannel (Google Cloud CCaaS)',
      examTrigger: 'Unificar voz, chat e e-mail em nuvem com escala → Central de Atendimento como Serviço (CCaaS)',
      mentalImage:
        'Imagine três rios (Telefone, E-mail e Chat) se unindo em uma única torre cristalina de atendimento.',
      accentColor: '#38BDF8',
      glyphType: 'headset_ccaas',
    };
  }

  if (
    correctTexts.includes('processadores de hardware') ||
    correctTexts.includes('armazenamento de alto desempenho') ||
    fullText.includes('infraestrutura')
  ) {
    return {
      id: 'tpu_infra',
      title: 'Reator de Tensores (Camada de Infraestrutura)',
      examTrigger: 'Cálculos de matriz/tensor paralelos e poder bruto = Processadores (GPUs/TPUs) na Infraestrutura',
      mentalImage:
        'Visualize o Colosso Vertex segurando um núcleo elétrico de TPUs que tritura milhares de matrizes ao mesmo tempo.',
      accentColor: '#3B82F6',
      glyphType: 'chip_tpu',
    };
  }

  if (
    correctTexts.includes('saif') ||
    correctTexts.includes('criptografados') ||
    correctTexts.includes('proteger os dados de treinamento')
  ) {
    return {
      id: 'saif_shield',
      title: 'Escudo Aegis Blindado (SAIF & Segurança)',
      examTrigger: 'Padrões de segurança contra ameaças exclusivas de IA e proteção de treino → SAIF',
      mentalImage:
        'Imagine um cofre de titânio trancando os dados de treinamento e os pesos do modelo com cadeados de luz.',
      accentColor: '#14B8A6',
      glyphType: 'shield_saif',
    };
  }

  if (
    correctTexts.includes('human in the loop') ||
    correctTexts.includes('integrar a experiência humana')
  ) {
    return {
      id: 'hitl_hand',
      title: 'Mão Humana no Volante (HITL)',
      examTrigger: 'Julgamento crítico, contexto e revisão humana no ciclo → Human-in-the-Loop (HITL)',
      mentalImage:
        'Visualize um piloto humano com a mão firme sobre o comando da nave de IA para aprovar decisões delicadas.',
      accentColor: '#F59E0B',
      glyphType: 'human_loop',
    };
  }

  if (
    correctTexts.includes('auditorias regulares') ||
    correctTexts.includes('resultados tendenciosos')
  ) {
    return {
      id: 'fairness_scale',
      title: 'Balança da Equidade (Mitigação de Viés)',
      examTrigger: 'Evitar injustiças em crédito/RH → Dados diversos no treino + Auditorias regulares',
      mentalImage:
        'Imagine uma balança dourada equilibrando todos os grupos de pessoas sob o olhar constante de um inspetor.',
      accentColor: '#2DD4BF',
      glyphType: 'scale_fairness',
    };
  }

  if (
    correctTexts.includes('ingestão e preparação') ||
    correctTexts.includes('coletar, limpar e transformar') ||
    correctTexts.includes('mlops')
  ) {
    return {
      id: 'ml_pipeline',
      title: 'Esteira Alquímica (Ciclo de ML & MLOps)',
      examTrigger: 'Ordem sagrada: 1. Ingestão/Preparação → 2. Treinamento → 3. Implantação → 4. Gerenciamento',
      mentalImage:
        'Imagine minério bruto sendo lavado (Preparação), fundido em espada (Treino), entregue ao herói (Implantação) e afiado sempre (Gerenciamento).',
      accentColor: '#38BDF8',
      glyphType: 'pipeline_ml',
    };
  }

  if (
    correctTexts.includes('vertex ai') ||
    correctTexts.includes('model garden') ||
    correctTexts.includes('automl')
  ) {
    return {
      id: 'vertex_platform',
      title: 'Jardim & Cidadela Vertex AI',
      examTrigger: 'Model Garden = Descobrir/Personalizar/Implantar; AutoML = Treinar sem código; Vertex AI = Plataforma unificada',
      mentalImage:
        'Visualize uma cidadela com um jardim de árvores mágicas (Model Garden) onde você colhe modelos prontos e os personaliza.',
      accentColor: '#60A5FA',
      glyphType: 'tower_vertex',
    };
  }

  return {
    id: 'foundation_core',
    title: 'Pilar dos Modelos de Fundação (GAIL)',
    examTrigger: 'Modelos de Fundação / LLMs = Treinados em dados massivos e diversos, adaptáveis a múltiplas tarefas',
    mentalImage:
      'Imagine um pilar colossal que sustenta dezenas de templos diferentes (texto, código, tradução, resumo) ao mesmo tempo.',
    accentColor: '#F59E0B',
    glyphType: 'foundation_pillar',
  };
}
