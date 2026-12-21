import { QuizQuestion } from '../types/quiz';

export const QUESTIONS_PART_2: QuizQuestion[] = [
  {
    id: 'q45',
    category: 'rag_embasamento',
    prompt: 'Quais técnicas podem ser usadas para superar as limitações do desempenho do modelo de fundação?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Embasamento, engenharia de comando, ajuste de detalhes e human in the loop (HITL).',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'Algoritmos avançados e estruturas de dados.',
        isCorrect: false,
        wrongReason:
          'Algoritmos clássicos e estruturas de dados fazem parte da computação tradicional, mas não tratam limitações específicas de modelos de fundação como alucinações ou falta de contexto.',
      },
      {
        id: 'c',
        text: 'Evitar alucinações restringindo o acesso do modelo de IA a fontes de conhecimento externas.',
        isCorrect: false,
        wrongReason:
          'Restringir acesso a fontes externas na verdade piora as alucinações; o embasamento (grounding) faz justamente o oposto ao conectar o modelo a fontes verificáveis.',
      },
      {
        id: 'd',
        text: 'Mais capacidade de processamento e hardware mais rápido.',
        isCorrect: false,
        wrongReason:
          'Hardware mais rápido acelera a execução, mas não corrige informações desatualizadas nem melhora o alinhamento do modelo ao domínio.',
      },
    ],
    pedagogicalExplanation:
      'Para elevar precisão e confiabilidade, combinamos engenharia de comando (orientação), embasamento/RAG (fontes externas verificáveis), ajuste de detalhes (especialização) e HITL (supervisão humana).',
    hint: 'Quais são as quatro estratégias práticas usadas sobre um modelo de fundação para torná-lo confiável?',
  },
  {
    id: 'q46',
    category: 'rag_embasamento',
    prompt: 'Qual é o objetivo principal do embasamento na IA generativa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Melhorar a capacidade da IA de gerar conteúdo criativo.',
        isCorrect: false,
        wrongReason:
          'O embasamento busca precisão factual e rastreabilidade em fontes reais, não aumentar liberdade criativa.',
      },
      {
        id: 'b',
        text: 'Conectar a saída da IA a fontes de informações verificáveis.',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Aumentar a velocidade e a eficiência do treinamento de modelos de IA.',
        isCorrect: false,
        wrongReason:
          'Velocidade de treino depende de hardware (GPUs/TPUs) e pipelines de dados, não de embasamento.',
      },
      {
        id: 'd',
        text: 'Reduzir o custo de implantação de aplicativos de IA.',
        isCorrect: false,
        wrongReason:
          'O propósito central do embasamento é confiabilidade e mitigação de alucinações, não corte direto de custos de infraestrutura.',
      },
    ],
    pedagogicalExplanation:
      'O objetivo do embasamento (grounding) é ancorar as respostas do modelo em fatos e documentos verificáveis da realidade, reduzindo alucinações.',
    hint: 'Pense em "ter os pés no chão": ancorar respostas em evidências reais.',
  },
  {
    id: 'q47',
    category: 'modelos',
    prompt: 'Por que o ajuste de detalhes e a personalização são fatores importantes na escolha de um modelo?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Aumentar a janela de contexto do modelo.',
        isCorrect: false,
        wrongReason:
          'A janela de contexto é uma propriedade arquitetural de quantos tokens o modelo processa por vez, não o propósito principal do fine-tuning.',
      },
      {
        id: 'b',
        text: 'Permitir que o modelo seja adaptado para tarefas ou domínios específicos.',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Reduzir o custo de uso do modelo.',
        isCorrect: false,
        wrongReason:
          'Personalizar um modelo envolve investimento adicional de dados e treino para ganhar especialização e qualidade, não é apenas uma medida de redução de custo.',
      },
      {
        id: 'd',
        text: 'Garantir que o modelo esteja sempre disponível.',
        isCorrect: false,
        wrongReason:
          'Disponibilidade (uptime) é garantida pela infraestrutura de hospedagem e escalonamento em nuvem, não pelo ajuste de detalhes.',
      },
    ],
    pedagogicalExplanation:
      'Embora modelos de fundação sejam generalistas, o ajuste de detalhes (fine-tuning) adapta seu vocabulário, formato e comportamento às necessidades especializadas de um setor ou empresa.',
    hint: 'Como transformar um modelo generalista em um especialista no jargão e nas tarefas da sua empresa?',
  },
  {
    id: 'q48',
    category: 'etica_seguranca',
    prompt: 'Qual é a função principal do human in the loop (HITL) no machine learning?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Eliminar a necessidade de coleta de dados e treinamento de modelos.',
        isCorrect: false,
        wrongReason:
          'O HITL complementa o ciclo de ML com revisão humana; ele não elimina a necessidade de dados nem de treinamento.',
      },
      {
        id: 'b',
        text: 'Substituir completamente os algoritmos de IA.',
        isCorrect: false,
        wrongReason:
          'A proposta do HITL é colaboração humano + IA, aproveitando o melhor dos dois lados em vez de descartar os algoritmos.',
      },
      {
        id: 'c',
        text: 'Integrar a experiência humana ao processo de ML, especialmente em tarefas que exigem julgamento ou contexto.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Automatizar todos os processos de tomada de decisão.',
        isCorrect: false,
        wrongReason:
          'HITL significa literalmente manter uma pessoa no ciclo de decisão — exatamente o oposto de automatizar 100% sem supervisão.',
      },
    ],
    pedagogicalExplanation:
      'O Human-in-the-Loop incorpora especialistas humanos para validar decisões críticas, rotular casos ambíguos e fornecer feedback que aprimora continuamente o sistema.',
    hint: 'Traduza literalmente: "humano no ciclo". Em que momentos a presença humana é indispensável?',
  },
  {
    id: 'q49',
    category: 'modelos',
    prompt: 'Qual tipo de modelo de fundação é criado especificamente para entender e gerar linguagem humana?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Modelo de difusão',
        isCorrect: false,
        wrongReason:
          'Modelos de difusão são especializados na geração de conteúdo visual (imagens) ou áudio, não em processamento textual.',
      },
      {
        id: 'b',
        text: 'Modelo de linguagem grande (LLM)',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Modelo multimodal',
        isCorrect: false,
        wrongReason:
          'Modelos multimodais abrangem vários formatos (imagem, áudio, vídeo e texto), enquanto o modelo focado especificamente em linguagem humana é o LLM.',
      },
      {
        id: 'd',
        text: 'Modelo preditivo',
        isCorrect: false,
        wrongReason:
          'Modelos preditivos tradicionais estimam valores numéricos ou classes em dados tabulares, sem foco em geração de linguagem natural.',
      },
    ],
    pedagogicalExplanation:
      'Os LLMs (Large Language Models) são modelos de fundação treinados massivamente em texto para compreender contexto, raciocinar sobre instruções e gerar linguagem humana natural.',
    hint: 'A sigla em inglês começa com "Large Language...".',
  },
  {
    id: 'q50',
    category: 'etica_seguranca',
    prompt: 'Qual é o objetivo principal do desenvolvimento de IA responsável?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Promover a transparência e a responsabilidade nos sistemas de IA.',
        isCorrect: false,
        wrongReason:
          'Transparência e responsabilidade são princípios importantes dentro da IA responsável, mas o objetivo maior que os guia é evitar danos e garantir uso ético e seguro.',
      },
      {
        id: 'b',
        text: 'Cumprir todos os requisitos legais e regulamentares.',
        isCorrect: false,
        wrongReason:
          'Conformidade legal é um requisito mínimo, enquanto a IA responsável vai além da lei para prevenir impactos negativos na sociedade.',
      },
      {
        id: 'c',
        text: 'Maximizar os recursos de IA independentemente do impacto na sociedade.',
        isCorrect: false,
        wrongReason:
          'Ignorar o impacto social vai diretamente contra a ética e a responsabilidade no desenvolvimento de IA.',
      },
      {
        id: 'd',
        text: 'Garantir que os sistemas de IA sejam usados de forma responsável e não causem danos.',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'A IA responsável orienta todo o ciclo de concepção e implantação para que os sistemas beneficiem pessoas e negócios de forma segura, justa e sem causar danos.',
    hint: 'Qual opção expressa a meta ética central de proteção às pessoas e à sociedade?',
  },
  {
    id: 'q51',
    category: 'etica_seguranca',
    prompt: 'Qual é a meta principal do framework de IA segura (SAIF)?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Restringir o desenvolvimento e a implantação de IA devido a preocupações com possíveis riscos de segurança.',
        isCorrect: false,
        wrongReason:
          'O SAIF não existe para frear ou proibir a IA, mas para viabilizar seu desenvolvimento e implantação com padrões robustos de segurança.',
      },
      {
        id: 'b',
        text: 'Promover a inovação e acelerar o desenvolvimento da IA sem considerar os riscos de segurança.',
        isCorrect: false,
        wrongReason:
          'Acelerar inovação ignorando riscos contradiz o próprio propósito de um framework de segurança.',
      },
      {
        id: 'c',
        text: 'Estabelecer padrões de segurança para criar e implantar IA com responsabilidade, abordando os desafios e ameaças próprios do cenário de IA.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Concentrar-se apenas em evitar ataques externos aos sistemas de IA.',
        isCorrect: false,
        wrongReason:
          'Além de ataques externos, sistemas de IA enfrentam riscos internos como envenenamento de dados, vazamento de modelo, injeção de prompt e falhas de governança.',
      },
    ],
    pedagogicalExplanation:
      'O Secure AI Framework (SAIF) do Google estabelece práticas abrangentes de cibersegurança adaptadas às ameaças únicas da IA, cobrindo dados, modelos, infraestrutura e monitoramento.',
    hint: 'SAIF = Secure AI Framework: padrões abrangentes de segurança específicos para o ciclo da IA.',
  },
  {
    id: 'q52',
    category: 'etica_seguranca',
    prompt:
      'Você está desenvolvendo um sistema de avaliação de solicitações de empréstimo com tecnologia de IA. Quais etapas você seguiria para garantir que seu sistema seja desenvolvido de forma responsável? Selecione duas opções.',
    requiredSelections: 2,
    options: [
      {
        id: 'a',
        text: 'Treinar o modelo em um conjunto de dados que inclui uma ampla variedade de candidatos, garantindo a representação de diferentes grupos demográficos e origens socioeconômicas.',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'Priorizar a velocidade e a eficiência em vez da imparcialidade e da transparência, já que esses fatores são mais importantes para o sucesso dos negócios.',
        isCorrect: false,
        wrongReason:
          'Sacrificar imparcialidade e transparência em decisões financeiras gera discriminação, riscos regulatórios e perda de confiança.',
      },
      {
        id: 'c',
        text: 'Implantar o modelo sem supervisão humana, confiando na capacidade dele de tomar decisões justas e imparciais.',
        isCorrect: false,
        wrongReason:
          'Decisões sensíveis como concessão de crédito exigem supervisão humana (HITL) e verificação contínua — nunca confiança cega.',
      },
      {
        id: 'd',
        text: 'Fazer auditorias regulares do desempenho do modelo para identificar e mitigar os vieses que podem surgir com o tempo.',
        isCorrect: true,
      },
      {
        id: 'e',
        text: 'Usar um modelo complexo de "caixa-preta" que faz previsões de alta acurácia, mesmo que o processo de tomada de decisão seja difícil de entender.',
        isCorrect: false,
        wrongReason:
          'Modelos de caixa-preta sem explicabilidade impedem justificar por que um empréstimo foi negado e dificultam detectar injustiças.',
      },
    ],
    pedagogicalExplanation:
      'Equidade em crédito exige duas frentes contínuas: dados de treinamento representativos para evitar vieses iniciais e auditorias regulares pós-implantação para detectar desvios ao longo do tempo.',
    hint: 'Pense em uma ação preventiva na fase de dados e em uma ação contínua após o modelo entrar em produção.',
  },
  {
    id: 'q53',
    category: 'etica_seguranca',
    prompt: 'Qual é a possível consequência de usar dados imprecisos ou incompletos no treinamento de IA?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Isso elimina a necessidade de ajustes e treinamentos adicionais de modelos.',
        isCorrect: false,
        wrongReason:
          'Dados ruins tornam o modelo pior e exigem ainda mais correção e retreinamento, nunca menos.',
      },
      {
        id: 'b',
        text: 'Isso resulta em ineficiência no armazenamento de dados.',
        isCorrect: false,
        wrongReason:
          'Imprecisão ou falta de representatividade afeta a justiça e qualidade das decisões do modelo, não o espaço físico em disco.',
      },
      {
        id: 'c',
        text: 'Isso resulta em uma interface do usuário ineficiente.',
        isCorrect: false,
        wrongReason:
          'A interface é a camada visual da aplicação; dados de treino ruins comprometem o comportamento e as respostas do modelo.',
      },
      {
        id: 'd',
        text: 'Ele introduz resultados tendenciosos e injustos.',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'Dados incompletos, enviesados ou imprecisos propagam e amplificam preconceitos nos pesos do modelo, produzindo decisões discriminatórias e injustas.',
    hint: 'Lembre da regra clássica de dados: "lixo entra, lixo sai" — e em decisões sobre pessoas isso gera injustiça.',
  },
  {
    id: 'q54',
    category: 'etica_seguranca',
    prompt: 'Qual das opções a seguir é um aspecto essencial para proteger a fase de "treinamento de modelo"?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Proteger os dados de treinamento e os parâmetros do modelo contra acesso não autorizado.',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'Otimizar o modelo para um processamento mais rápido.',
        isCorrect: false,
        wrongReason:
          'Otimizar velocidade de processamento é uma questão de desempenho computacional, não de proteção e segurança.',
      },
      {
        id: 'c',
        text: 'Minimizar a quantidade de dados de treinamento usados.',
        isCorrect: false,
        wrongReason:
          'Reduzir dados arbitrariamente prejudica a qualidade do modelo e não protege contra ataques ou vazamentos.',
      },
      {
        id: 'd',
        text: 'Garantir que a saída do modelo seja visualmente atraente.',
        isCorrect: false,
        wrongReason:
          'Aparência visual da saída não tem relação com segurança da fase de treinamento.',
      },
    ],
    pedagogicalExplanation:
      'Na fase de treinamento, controles de acesso, criptografia e proteção dos datasets e pesos evitam vazamento de dados sensíveis e adulteração (envenenamento) do modelo.',
    hint: 'O que um invasor poderia roubar ou corromper durante o treinamento?',
  },
  {
    id: 'q55',
    category: 'agentes',
    prompt: 'Quais são os dois elementos principais que distinguem agentes de IA de modelos de IA independentes?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Processamento de linguagem natural e machine learning.',
        isCorrect: false,
        wrongReason:
          'NLP e machine learning já fazem parte dos modelos de IA independentes (como um LLM isolado).',
      },
      {
        id: 'b',
        text: 'Automação e personalização.',
        isCorrect: false,
        wrongReason:
          'São benefícios possíveis de sistemas com IA, mas não os dois componentes estruturais que transformam um modelo em agente.',
      },
      {
        id: 'c',
        text: 'Acesso aos dados e interface do usuário.',
        isCorrect: false,
        wrongReason:
          'Uma interface conectada a um banco de dados ainda é apenas um aplicativo de consulta se não houver ciclo autônomo de decisão e ação.',
      },
      {
        id: 'd',
        text: 'Loop de raciocínio e ferramentas.',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'Um modelo independente apenas responde a uma entrada única. Um agente de IA acrescenta um loop de raciocínio (planejar, observar, decidir) e ferramentas (APIs, bancos, extensões) para agir no mundo.',
    hint: 'Um modelo sozinho só gera texto; o que permite que ele pense em etapas e execute ações externas?',
  },
  {
    id: 'q56',
    category: 'agentes',
    prompt:
      'Um desenvolvedor de jogos quer criar personagens não jogáveis (NPCs) mais realistas e interativos. Qual camada do cenário de IA generativa seria MAIS crucial para definir os comportamentos e recursos desses NPCs com tecnologia de IA?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Plataformas',
        isCorrect: false,
        wrongReason:
          'Plataformas (como a Vertex AI) fornecem ferramentas para construir e gerenciar modelos e agentes, mas não são a camada que define os comportamentos e metas dos NPCs.',
      },
      {
        id: 'b',
        text: 'Agentes',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Modelos',
        isCorrect: false,
        wrongReason:
          'Os modelos fornecem inteligência e geração de linguagem, mas quem define as ações, reações ao ambiente e objetivos dos NPCs é a camada de agentes.',
      },
      {
        id: 'd',
        text: 'Infraestrutura',
        isCorrect: false,
        wrongReason:
          'A infraestrutura provê hardware, rede e armazenamento, não a lógica comportamental dos personagens.',
      },
    ],
    pedagogicalExplanation:
      'Na arquitetura em camadas da IA generativa, a camada de Agentes define metas, comportamentos, uso de ferramentas e reações dinâmicas a eventos.',
    hint: 'Qual camada do stack de IA é responsável por definir ações, metas e comportamentos autônomos?',
  },
  {
    id: 'q57',
    category: 'agentes',
    prompt:
      'Uma empresa de notícias quer desenvolver um agente de IA que entregue notícias personalizadas para cada usuário. Como a camada de "agentes" contribuiria para a funcionalidade desse aplicativo personalizado de leitura de notícias?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'A camada de agentes define as tarefas específicas que a IA executa, como filtrar artigos, resumir informações e fazer recomendações.',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'A camada de agentes forneceria a infraestrutura para armazenar e processar os dados de notícias.',
        isCorrect: false,
        wrongReason:
          'Armazenar e processar grandes volumes de dados é papel da camada de infraestrutura, não da camada de agentes.',
      },
      {
        id: 'c',
        text: 'A camada de agentes projetaria a interface do usuário do aplicativo de leitura de notícias.',
        isCorrect: false,
        wrongReason:
          'A interface voltada ao usuário final pertence à camada de aplicativos, não à de agentes.',
      },
      {
        id: 'd',
        text: 'A camada de agentes fornece os modelos de IA subjacentes para processamento e compreensão de linguagem natural.',
        isCorrect: false,
        wrongReason:
          'Os modelos subjacentes residem na camada de modelos; a camada de agentes orquestra esses modelos para cumprir tarefas específicas.',
      },
    ],
    pedagogicalExplanation:
      'A camada de agentes orquestra as ações e metas do sistema inteligente — decidindo quais artigos filtrar, como resumir e o que recomendar a cada perfil.',
    hint: 'Diferencie: Infraestrutura (hardware) · Modelos (inteligência) · Agentes (tarefas/ações) · Aplicativos (tela do usuário).',
  },
  {
    id: 'q58',
    category: 'agentes',
    prompt:
      'Uma equipe de ciência de dados está treinando um novo modelo de IA generativa em um conjunto de dados enorme de imagens. Eles precisam de acesso a recursos de hardware e software potentes para lidar com o processo de treinamento de uso intensivo de computação. Qual camada do cenário de IA generativa forneceria o poder computacional e o armazenamento necessários?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Agentes',
        isCorrect: false,
        wrongReason:
          'A camada de agentes define comportamentos e uso de ferramentas, não provê GPUs, TPUs nem armazenamento em larga escala.',
      },
      {
        id: 'b',
        text: 'Infraestrutura',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Aplicativos',
        isCorrect: false,
        wrongReason:
          'Aplicativos representam os produtos finais com os quais o usuário interage, não a base computacional de treinamento.',
      },
      {
        id: 'd',
        text: 'Plataformas',
        isCorrect: false,
        wrongReason:
          'As plataformas facilitam o fluxo de desenvolvimento e MLOps acima do hardware, mas o poder bruto de processamento e armazenamento vem da camada de infraestrutura.',
      },
    ],
    pedagogicalExplanation:
      'A camada de Infraestrutura forma a base física e virtual de todo o ecossistema de IA generativa: computação paralela (GPUs/TPUs), rede e armazenamento de alto desempenho.',
    hint: 'Poder computacional, hardware potente e armazenamento pertencem à base da pirâmide.',
  },
  {
    id: 'q59',
    category: 'agentes',
    prompt:
      'Uma agência de viagens quer usar um agente de IA para ajudar os clientes a planejar as férias. Como a camada de "agentes" e a de "aplicativos" trabalhariam juntas para criar essa experiência?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'A camada de aplicativos determina as tarefas específicas que o agente de IA pode realizar, como pesquisar voos ou reservar hotéis.',
        isCorrect: false,
        wrongReason:
          'Quem define a lógica, o raciocínio e a execução das tarefas (pesquisar voos, reservar hotéis) é a camada de agentes, não a de aplicativos.',
      },
      {
        id: 'b',
        text: 'A camada de agentes definiria os recursos da IA (pesquisar, reservar, recomendar), enquanto a camada de aplicativos forneceria a ferramenta voltada ao usuário (site ou app) para interagir com o agente.',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'A camada de agentes fornece a interface do usuário para o aplicativo de planejamento de viagens.',
        isCorrect: false,
        wrongReason:
          'A interface voltada ao viajante é responsabilidade da camada de aplicativos.',
      },
      {
        id: 'd',
        text: 'A camada de aplicativos forneceria os recursos computacionais para o agente de IA operar.',
        isCorrect: false,
        wrongReason:
          'Recursos computacionais vêm da camada de infraestrutura, não da camada de aplicativos.',
      },
    ],
    pedagogicalExplanation:
      'A camada de agentes encapsula a inteligência operacional (buscar voos, comparar hotéis, recomendar roteiros), enquanto a camada de aplicativos entrega o site ou app onde o cliente conversa e confirma.',
    hint: 'Lógica e ações = Agentes. Experiência visual/site para o cliente = Aplicativos.',
  },
  {
    id: 'q60',
    category: 'cloud_mlops',
    prompt: 'Qual é o papel das MLOps na Agent Platform?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Fornecer o hardware físico para sistemas de IA.',
        isCorrect: false,
        wrongReason:
          'Hardware físico pertence à infraestrutura; MLOps é um conjunto de práticas e ferramentas de engenharia e operação.',
      },
      {
        id: 'b',
        text: 'Automatizar, padronizar e gerenciar o ciclo de vida do projeto de ML.',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Permitir que os usuários interajam com os recursos de IA.',
        isCorrect: false,
        wrongReason:
          'Permitir interação do usuário final é função das interfaces e aplicativos, não das ferramentas de MLOps.',
      },
      {
        id: 'd',
        text: 'Aprender a alcançar uma meta com base em entradas e ferramentas.',
        isCorrect: false,
        wrongReason:
          'Aprender a alcançar metas via interação com o ambiente descreve agentes ou aprendizado por reforço, não MLOps.',
      },
    ],
    pedagogicalExplanation:
      'MLOps na Agent Platform automatiza pipelines, padroniza testes, versiona modelos e garante monitoramento e melhoria contínua em colaboração entre equipes.',
    hint: 'Assim como DevOps no software, o que "ML + Ops" faz pelo ciclo de vida dos modelos?',
  },
  {
    id: 'q61',
    category: 'cloud_mlops',
    prompt: 'Por que o armazenamento de alto desempenho é importante para a IA generativa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Serve para garantir o uso responsável de sistemas de IA.',
        isCorrect: false,
        wrongReason:
          'Uso responsável é garantido por governança, auditorias e políticas éticas, não pela velocidade de leitura do armazenamento.',
      },
      {
        id: 'b',
        text: 'Serve para automatizar a implantação e o gerenciamento de modelos de IA.',
        isCorrect: false,
        wrongReason:
          'Automação de implantação e gerenciamento é função de MLOps, não do subsistema de armazenamento.',
      },
      {
        id: 'c',
        text: 'Serve para armazenar e acessar de maneira eficiente os conjuntos de dados enormes usados no treinamento de IA.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Serve para fornecer uma interface fácil de usar para interagir com modelos de IA.',
        isCorrect: false,
        wrongReason:
          'Armazenamento atua na camada de dados e infraestrutura, sem relação com usabilidade da interface.',
      },
    ],
    pedagogicalExplanation:
      'Modelos de IA generativa exigem terabytes ou petabytes de texto, imagem e vídeo; se o armazenamento for lento, as GPUs/TPUs ficam ociosas esperando dados.',
    hint: 'Modelos gigantes treinam com conjuntos de dados gigantes — o que evita gargalos de leitura?',
  },
  {
    id: 'q62',
    category: 'cloud_mlops',
    prompt:
      'Uma equipe de machine learning da Altostrat está provisionando recursos de computação para acelerar cálculos de matriz e operações de tensor multidimensional durante o treinamento de modelos de aprendizado profundo. Quais componentes de computação ela deve selecionar para computação paralela?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Protocolos de rede para conectar sistemas distribuídos.',
        isCorrect: false,
        wrongReason:
          'Protocolos de rede interligam nós distribuídos, mas não executam os cálculos paralelos de matrizes e tensores.',
      },
      {
        id: 'b',
        text: 'Aplicativos de software para gerenciar modelos de machine learning.',
        isCorrect: false,
        wrongReason:
          'Softwares de gestão coordenam experimentos, mas não fornecem aceleração física para operações matemáticas de tensores.',
      },
      {
        id: 'c',
        text: 'Processadores de hardware especializados para computação paralela.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Dispositivos de armazenamento para guardar grandes conjuntos de dados de treinamento.',
        isCorrect: false,
        wrongReason:
          'Dispositivos de armazenamento guardam arquivos, enquanto o cálculo matricial paralelo depende de aceleradores de processamento.',
      },
    ],
    pedagogicalExplanation:
      'GPUs e TPUs são processadores especializados projetados para executar milhares de multiplicações de matrizes e tensores em paralelo, acelerando drasticamente treino e inferência.',
    hint: 'Pense em GPUs e TPUs — que categoria de hardware eles representam?',
  },
  {
    id: 'q63',
    category: 'cloud_mlops',
    prompt: 'Qual das seguintes afirmações melhor descreve o Model Garden na Agent Platform?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Uma plataforma para gerenciar e monitorar a infraestrutura de IA.',
        isCorrect: false,
        wrongReason:
          'O foco do Model Garden é o catálogo de modelos disponíveis, não a gestão de servidores ou infraestrutura física.',
      },
      {
        id: 'b',
        text: 'Um serviço criado para encontrar e implantar modelos de IA pré-treinados.',
        isCorrect: false,
        wrongReason:
          'Embora chegue perto, essa descrição omite uma capacidade fundamental do Model Garden: além de encontrar e implantar, ele também permite personalizar os modelos.',
      },
      {
        id: 'c',
        text: 'Um serviço para descobrir, personalizar e implantar modelos de IA.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Uma plataforma para desenvolver modelos de IA do zero e fazer mais experimentos.',
        isCorrect: false,
        wrongReason:
          'O objetivo do Model Garden é justamente acelerar projetos aproveitando modelos existentes do Google e parceiros, sem partir do zero.',
      },
    ],
    pedagogicalExplanation:
      'O Model Garden funciona como um catálogo unificado onde equipes descobrem modelos próprios, abertos e de parceiros, personalizam conforme seu caso e os implantam facilmente.',
    hint: 'Procure a opção mais completa que inclui descobrir, personalizar e implantar.',
  },
  {
    id: 'q64',
    category: 'cloud_mlops',
    prompt: 'Qual é a finalidade do AutoML da Agent Platform?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Automatizar todo o fluxo de trabalho de ML, desde a preparação de dados até a implantação.',
        isCorrect: false,
        wrongReason:
          'Embora automatize boa parte da modelagem, a preparação estratégica de dados e decisões de negócio ainda exigem supervisão; o propósito definidor do AutoML é a acessibilidade técnica.',
      },
      {
        id: 'b',
        text: 'Permitir que os usuários criem e treinem modelos de IA com o mínimo de conhecimento técnico.',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Fornecer modelos pré-treinados para vários casos de uso.',
        isCorrect: false,
        wrongReason:
          'Fornecer modelos pré-treinados prontos é a função do Model Garden, não do AutoML.',
      },
      {
        id: 'd',
        text: 'Gerenciar e monitorar o desempenho de modelos de IA implantados.',
        isCorrect: false,
        wrongReason:
          'Gerenciar e monitorar modelos em produção é função das ferramentas de MLOps e monitoramento de modelos.',
      },
    ],
    pedagogicalExplanation:
      'O AutoML simplifica a seleção de arquitetura e o treinamento de modelos personalizados, democratizando o ML para usuários sem experiência profunda em programação.',
    hint: 'Como o AutoML ajuda a democratizar a criação de modelos personalizados?',
  },
  {
    id: 'q65',
    category: 'prompts_workspace',
    prompt:
      'Você está criando um app de ensino de idiomas e quer incorporar um professor de IA que possa fornecer feedback personalizado aos estudantes que praticam as habilidades de conversação. Qual comando de papel seria mais eficaz para orientar as interações da IA com os estudantes?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: '"Você é um professor prestativo e motivador que dá feedback construtivo sobre exercícios de aprendizado de idiomas."',
        isCorrect: true,
      },
      {
        id: 'b',
        text: '"Você é um robô programado para avaliar a proficiência em linguagem."',
        isCorrect: false,
        wrongReason:
          'Atribuir a persona fria de "robô que avalia" gera respostas distantes e rígidas, sem o acolhimento motivador necessário para incentivar estudantes.',
      },
      {
        id: 'c',
        text: '"Fornecer feedback personalizado aos estudantes que praticam habilidades de conversação."',
        isCorrect: false,
        wrongReason:
          'Isso é apenas uma instrução de tarefa genérica, não um comando de papel (persona) que define postura, tom e perfil do interlocutor.',
      },
      {
        id: 'd',
        text: '"Você é um modelo de linguagem criado para ajudar estudantes a aprender um novo idioma."',
        isCorrect: false,
        wrongReason:
          'Dizer à IA que ela é "um modelo de linguagem" não orienta o estilo pedagógico nem o tom construtivo esperado nas conversas.',
      },
    ],
    pedagogicalExplanation:
      'Um bom comando de papel (role prompting) define claramente quem a IA deve personificar ("professor prestativo e motivador") e o estilo de interação esperado ("feedback construtivo").',
    hint: 'Qual opção define uma persona humana acolhedora e o tom exato das respostas?',
  },
  {
    id: 'q66',
    category: 'prompts_workspace',
    prompt: 'Qual técnica de comando depende inteiramente do conhecimento preexistente do modelo de fundação, sem exemplos fornecidos?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Comandos de poucos disparos',
        isCorrect: false,
        wrongReason:
          'Comandos de poucos disparos (few-shot) incluem vários exemplos de entrada/saída dentro do próprio prompt.',
      },
      {
        id: 'b',
        text: 'Comando zero-shot',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Comando de vários disparos',
        isCorrect: false,
        wrongReason:
          'Vários disparos (many-shot) fornecem diversos exemplos prévios no contexto antes da pergunta final.',
      },
      {
        id: 'd',
        text: 'Comando one-shot',
        isCorrect: false,
        wrongReason:
          'Comandos one-shot fornecem exatamente um exemplo de referência para guiar o modelo.',
      },
    ],
    pedagogicalExplanation:
      'Em um comando zero-shot ("zero exemplos"), o modelo recebe apenas a instrução direta e resolve a tarefa usando exclusivamente seu conhecimento pré-treinado.',
    hint: '"Sem exemplos fornecidos" = zero exemplos = zero-...',
  },
  {
    id: 'q67',
    category: 'prompts_workspace',
    prompt: 'Qual é a principal vantagem de usar comandos de papel?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Permite que o modelo de IA aprenda com alguns exemplos.',
        isCorrect: false,
        wrongReason:
          'Aprender por meio de alguns exemplos no prompt é a técnica few-shot, não comando de papel.',
      },
      {
        id: 'b',
        text: 'Eles ajudam com tarefas complexas, como planejar uma viagem de negócios.',
        isCorrect: false,
        wrongReason:
          'Embora possam ajudar indiretamente, o benefício direto e específico de atribuir um papel é moldar o tom, estilo e ponto de vista da resposta.',
      },
      {
        id: 'c',
        text: 'Influencia o estilo, o tom e o foco das respostas da IA ao atribuir uma persona específica.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Melhora a capacidade do modelo de IA de entender perguntas complexas.',
        isCorrect: false,
        wrongReason:
          'Para raciocínio passo a passo em problemas complexos usam-se técnicas como cadeia de pensamento (Chain-of-Thought); comandos de papel moldam persona e tom.',
      },
    ],
    pedagogicalExplanation:
      'Atribuir uma persona ("aja como um revisor jurídico sênior" ou "como um tutor paciente") alinha o vocabulário, a profundidade e o tom da resposta ao público desejado.',
    hint: 'Quando um ator assume um papel, o que muda na sua fala?',
  },
  {
    id: 'q68',
    category: 'prompts_workspace',
    prompt:
      'Você está liderando uma reunião virtual da equipe no Google Meet com colegas em diferentes fusos horários. Alguns participantes estão com dificuldade para entender a discussão devido a barreiras linguísticas. Como o Gemini pode ajudar a tornar essa videoconferência do Google Meet mais acessível para todos os participantes?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'O Gemini pode fornecer resumos traduzidos da conversa falada no chat da reunião.',
        isCorrect: false,
        wrongReason:
          'Resumos no chat após a fala não permitem acompanhar em tempo real quem está falando e o que está sendo dito durante a discussão ao vivo.',
      },
      {
        id: 'b',
        text: 'O Gemini pode ajustar automaticamente o volume de cada falante para garantir que todos sejam ouvidos igualmente.',
        isCorrect: false,
        wrongReason:
          'Ajustar o volume de microfone não resolve barreiras entre idiomas diferentes.',
      },
      {
        id: 'c',
        text: 'O Gemini pode gerar legendas traduzidas em tempo real com a identificação do falante, facilitando o acompanhamento de todos, independentemente das diferenças de idioma ou sotaque.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'O Gemini pode resumir automaticamente a discussão para quem perdeu a reunião.',
        isCorrect: false,
        wrongReason:
          'Resumos pós-reunião ajudam ausentes, mas a pergunta trata da acessibilidade em tempo real para quem está participando da chamada.',
      },
    ],
    pedagogicalExplanation:
      'As legendas traduzidas ao vivo no Google Meet com identificação de quem fala derrubam barreiras de idioma e sotaque no momento exato em que a reunião acontece.',
    hint: 'Como ajudar participantes a entenderem a conversa AO VIVO mesmo falando idiomas diferentes?',
  },
  {
    id: 'q69',
    category: 'prompts_workspace',
    prompt:
      'Você está elaborando uma proposta para um novo cliente e quer garantir que seu texto seja claro, conciso e persuasivo. Como o Gemini nos Documentos Google pode ajudar você nessa tarefa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'O Gemini nos Documentos pode prever a resposta do cliente à sua proposta com base nas interações anteriores.',
        isCorrect: false,
        wrongReason:
          'Prever comportamentos futuros do cliente não é a função do assistente de escrita nos Documentos Google.',
      },
      {
        id: 'b',
        text: 'O Gemini nos Documentos pode oferecer sugestões para melhorar seu estilo de escrita, gramática e tom, e até mesmo gerar opções de frases diferentes para melhorar sua mensagem.',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'O Gemini nos Documentos Google pode atribuir tarefas automaticamente aos membros da equipe com base nos papéis deles no projeto do cliente.',
        isCorrect: false,
        wrongReason:
          'O objetivo da pergunta é tornar o texto claro, conciso e persuasivo, não delegar tarefas.',
      },
      {
        id: 'd',
        text: 'O Gemini nos Documentos Google pode analisar o conteúdo da sua proposta e gerar automaticamente recursos visuais relevantes, como tabelas e gráficos, para melhorar o impacto.',
        isCorrect: false,
        wrongReason:
          'O desafio pedido é refinar clareza, concisão e persuasão textual da escrita.',
      },
    ],
    pedagogicalExplanation:
      'Nos Documentos Google, o Gemini atua como editor de texto inteligente: revisa gramática, ajusta o tom (mais formal ou persuasivo) e propõe reescritas mais claras.',
    hint: 'Foque nos atributos do texto citados no enunciado: claro, conciso e persuasivo.',
  },
  {
    id: 'q70',
    category: 'rag_embasamento',
    prompt:
      'Você é gerente de produtos e está se preparando para uma reunião sobre o lançamento de um novo produto. Você tem relatórios de pesquisa de mercado, análises de concorrentes e pesquisas com o feedback do cliente armazenados no Google Drive. Como o NotebookLM pode ajudar você a se preparar para essa reunião?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'O NotebookLM pode enviar convites automáticos da agenda para todos os participantes da reunião com uma pauta sugerida.',
        isCorrect: false,
        wrongReason:
          'O NotebookLM é uma ferramenta de análise e síntese de documentos, não de envio de convites no Google Agenda.',
      },
      {
        id: 'b',
        text: 'O NotebookLM pode gerar automaticamente uma apresentação com slides e pontos de discussão para sua reunião.',
        isCorrect: false,
        wrongReason:
          'A geração automática completa de arquivos de apresentação em slides não é o foco principal do NotebookLM frente à síntese direta das fontes.',
      },
      {
        id: 'c',
        text: 'O NotebookLM pode prever as perguntas que sua equipe vai fazer com base nos diferentes tipos de personalidade e preparar respostas com antecedência.',
        isCorrect: false,
        wrongReason:
          'Ele não faz perfilamento psicológico de personalidade dos colegas, mas sim análise fundamentada dos documentos carregados.',
      },
      {
        id: 'd',
        text: 'O NotebookLM pode resumir os principais pontos dos seus documentos, identificar possíveis desafios e fornecer pontos de discussão para ajudar você a liderar uma reunião produtiva.',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'O NotebookLM sintetiza relatórios, pesquisas e análises de concorrentes carregados como fontes, extraindo pontos-chave, riscos e tópicos de pauta ancorados nos seus dados.',
    hint: 'Qual opção descreve síntese e insights extraídos diretamente dos seus documentos?',
  },
  {
    id: 'q71',
    category: 'rag_embasamento',
    prompt: 'Qual é a principal vantagem de usar o NotebookLM Enterprise para projetos em equipe?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'O Google tem controle sobre seus dados no NotebookLM Enterprise.',
        isCorrect: false,
        wrongReason:
          'Na versão corporativa, os dados permanecem sob controle e governança da organização cliente, não do Google.',
      },
      {
        id: 'b',
        text: 'É possível gerenciar o acesso a notebooks usando papéis predefinidos de gerenciamento de identidade e acesso (IAM) no NotebookLM Enterprise.',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'O NotebookLM Enterprise é igual ao produto pessoal do NotebookLM.',
        isCorrect: false,
        wrongReason:
          'A edição Enterprise acrescenta recursos essenciais de segurança corporativa, conformidade e controle de acesso IAM.',
      },
      {
        id: 'd',
        text: 'O Google tem acesso a todos os seus dados no NotebookLM Enterprise.',
        isCorrect: false,
        wrongReason:
          'Pelo contrário: o ambiente corporativo protege dados confidenciais contra acesso não autorizado e respeita o isolamento do cliente.',
      },
    ],
    pedagogicalExplanation:
      'O NotebookLM Enterprise foi projetado para organizações e equipes, permitindo governar quem pode visualizar ou editar cada notebook por meio de papéis de IAM.',
    hint: 'O que torna uma ferramenta segura para compartilhar documentos sensíveis em equipe?',
  },
  {
    id: 'q72',
    category: 'rag_embasamento',
    prompt: 'Como o embasamento melhora a confiabilidade de um Gem no Gemini?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Ele conecta a saída do Gem a fontes de informações específicas e verificáveis.',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'Permite que o Gem acesse e processe informações de qualquer site na Internet.',
        isCorrect: false,
        wrongReason:
          'Confiabilidade exige fontes selecionadas e verificáveis, não vasculhar indiscriminadamente qualquer página da internet.',
      },
      {
        id: 'c',
        text: 'Evita que o Gem gere respostas imprecisas.',
        isCorrect: false,
        wrongReason:
          'Embora reduza muito as alucinações, nenhuma técnica elimina 100% de erro de forma absoluta; o mecanismo real do embasamento é ancorar as saídas em fontes verificáveis.',
      },
      {
        id: 'd',
        text: 'Permite que o Gem aprenda com as interações do usuário e melhore as respostas ao longo do tempo.',
        isCorrect: false,
        wrongReason:
          'Embasamento não é aprendizado contínuo por histórico de conversas, e sim consulta a fontes confiáveis específicas.',
      },
    ],
    pedagogicalExplanation:
      'Ao embasar um Gem em arquivos e referências confiáveis específicas, você garante que suas respostas sejam baseadas nesses materiais verificáveis em vez de suposições.',
    hint: 'Qual alternativa explica O MODO como o embasamento torna o Gem confiável?',
  },
  {
    id: 'q73',
    category: 'prompts_workspace',
    prompt:
      'Qual é a principal vantagem de usar as informações salvas no Gemini se compararmos com a reutilização de comandos copiando e colando de um documento?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Com as informações salvas, você armazena comandos com uma formatação mais avançada, como negrito e marcadores.',
        isCorrect: false,
        wrongReason:
          'O benefício não é estética de formatação, e sim contexto persistente aplicado automaticamente.',
      },
      {
        id: 'b',
        text: 'As informações salvas armazenam suas senhas do Gemini.',
        isCorrect: false,
        wrongReason:
          'Informações salvas guardam preferências e contexto profissional/pessoal para orientar respostas, nunca senhas.',
      },
      {
        id: 'c',
        text: 'As informações salvas garantem que dados específicos, como sua função ou detalhes da empresa, sejam aplicados de forma consistente em todas as suas interações no Gemini.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'As informações salvas são compartilhadas automaticamente com todos os seus colegas, promovendo a colaboração.',
        isCorrect: false,
        wrongReason:
          'As informações salvas são preferências da sua conta pessoal para consistência nas suas conversas, não compartilhadas automaticamente com terceiros.',
      },
    ],
    pedagogicalExplanation:
      'As informações salvas fornecem uma memória de contexto permanente (seu cargo, preferências, contexto da empresa), evitando que você precise repetir ou colar instruções em toda nova conversa.',
    hint: 'Qual opção destaca contexto permanente e consistente sem precisar repetir prompts?',
  },
  {
    id: 'q74',
    category: 'rag_embasamento',
    prompt: 'Qual é a função principal da geração aumentada de recuperação (RAG) em modelos de IA?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Substituir a intervenção humana no processo de geração de saídas do modelo de IA.',
        isCorrect: false,
        wrongReason:
          'RAG enriquece o modelo com conhecimento externo atualizado; ela não tem como objetivo substituir supervisão humana.',
      },
      {
        id: 'b',
        text: 'Melhorar a capacidade do modelo de IA de memorizar grandes quantidades de informações.',
        isCorrect: false,
        wrongReason:
          'Pelo contrário: em vez de forçar o modelo a memorizar tudo nos pesos, a RAG busca informações sob demanda fora dele.',
      },
      {
        id: 'c',
        text: 'Permitir que o modelo de IA acesse e utilize fontes de conhecimento externas para gerar saídas.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Restringir a saída do modelo de IA a um conjunto predefinido de respostas.',
        isCorrect: false,
        wrongReason:
          'O modelo continua gerando linguagem natural livre e adaptada, porém fundamentada nos dados externos recuperados.',
      },
    ],
    pedagogicalExplanation:
      'A RAG conecta o modelo a repositórios externos atualizados (documentos, manuais, bases internas) além dos dados originais de treino, produzindo respostas mais precisas e atuais.',
    hint: 'Observe as palavras "Recuperação" + "Aumentada": recuperar dados externos para enriquecer a geração.',
  },
  {
    id: 'q75',
    category: 'prompts_workspace',
    prompt:
      'Você é um escritor freelancer especializado na criação de diferentes tipos de conteúdo, incluindo postagens de blog, legendas para redes sociais e textos para sites. Você muda frequentemente entre diferentes estilos e tons de escrita, dependendo do projeto. Você quer simplificar seu fluxo de trabalho e garantir a consistência da sua escrita em vários formatos. Qual recurso do Gemini atende melhor às suas necessidades?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Deep Research do Gemini',
        isCorrect: false,
        wrongReason:
          'O Deep Research serve para investigar tópicos aprofundados na web e compilar relatórios de pesquisa, não para alternar entre personas editoriais reutilizáveis.',
      },
      {
        id: 'b',
        text: 'Gems',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Informações salvas pelo Gemini',
        isCorrect: false,
        wrongReason:
          'Informações salvas aplicam um contexto único global para todas as conversas, enquanto você precisa alternar rapidamente entre múltiplos estilos diferentes por projeto.',
      },
      {
        id: 'd',
        text: 'Gemini para Google Cloud',
        isCorrect: false,
        wrongReason:
          'Gemini para Google Cloud é voltado a equipes de engenharia, dados e nuvem, não à criação de assistentes editoriais personalizados para um escritor.',
      },
    ],
    pedagogicalExplanation:
      'Com os Gems, você cria versões personalizadas do Gemini — por exemplo, um Gem "Redator de Blog", outro "Social Media" e outro "Copy de Landing Page" — mantendo consistência ao alternar entre projetos.',
    hint: 'Qual recurso permite criar vários "mini-especialistas" personalizados para alternar rapidamente?',
  },
  {
    id: 'q76',
    category: 'cloud_mlops',
    prompt:
      'Uma equipe de desenvolvedores quer melhorar a eficiência e a colaboração na programação. Qual ferramenta do Gemini para Google Cloud seria mais benéfica para eles?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Gemini Code Assist',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'Gemini no Security Command Center',
        isCorrect: false,
        wrongReason:
          'Essa ferramenta auxilia analistas de segurança a investigar vulnerabilidades e ameaças em nuvem, não programadores escrevendo código.',
      },
      {
        id: 'c',
        text: 'Gemini em bancos de dados',
        isCorrect: false,
        wrongReason:
          'Auxilia administração e consultas de bancos de dados (como SQL e otimização), sendo mais restrito que um assistente completo de engenharia de software.',
      },
      {
        id: 'd',
        text: 'Gemini Cloud Assist',
        isCorrect: false,
        wrongReason:
          'O Gemini Cloud Assist foca na arquitetura, implantação e operação de infraestrutura na nuvem, não na escrita colaborativa de código na IDE.',
      },
    ],
    pedagogicalExplanation:
      'O Gemini Code Assist atua como um programador em par com IA dentro do ambiente de desenvolvimento, gerando, completando, explicando e revisando código de forma colaborativa.',
    hint: 'A equipe quer programar com mais eficiência — procure a ferramenta com "Code" no nome.',
  },
  {
    id: 'q77',
    category: 'etica_seguranca',
    prompt: 'Qual das seguintes afirmações sobre o modelo de segurança corporativa do Gemini para Google Cloud é verdadeira?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Os dados do cliente são compartilhados com desenvolvedores de terceiros.',
        isCorrect: false,
        wrongReason:
          'Dados corporativos do cliente são privados e não são compartilhados com terceiros nem usados para treinar modelos públicos.',
      },
      {
        id: 'b',
        text: 'O Google controla o acesso e as permissões aos dados do cliente.',
        isCorrect: false,
        wrongReason:
          'Quem controla as políticas de acesso, permissões e chaves é a organização cliente, por meio das ferramentas de IAM do Google Cloud.',
      },
      {
        id: 'c',
        text: 'Os dados do cliente estão incluídos em conjuntos de dados acessíveis publicamente.',
        isCorrect: false,
        wrongReason:
          'Informações corporativas permanecem isoladas no ambiente seguro do cliente, jamais expostas em datasets públicos.',
      },
      {
        id: 'd',
        text: 'Os dados do cliente são criptografados e os controles de acesso estão em vigor.',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'O modelo de segurança corporativa do Gemini para Google Cloud garante criptografia em repouso e em trânsito, além de controles granulares de acesso (IAM) para proteger confidencialidade e privacidade.',
    hint: 'Pense nos pilares básicos de proteção de dados corporativos na nuvem.',
  },
  {
    id: 'q78',
    category: 'prompts_workspace',
    prompt: 'Qual parâmetro no Google AI Studio você ajustaria para controlar a aleatoriedade e a criatividade da saída do Gemini?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Configurações de segurança',
        isCorrect: false,
        wrongReason:
          'As configurações de segurança controlam limiares de bloqueio para conteúdo nocivo, não o grau de criatividade do texto.',
      },
      {
        id: 'b',
        text: 'Contagem de tokens',
        isCorrect: false,
        wrongReason:
          'A contagem ou limite de tokens controla o comprimento máximo da entrada/saída, não a aleatoriedade das escolhas de palavras.',
      },
      {
        id: 'c',
        text: 'Temperatura',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Comprimento da saída',
        isCorrect: false,
        wrongReason:
          'O comprimento máximo de saída limita quantos tokens o modelo pode escrever, sem alterar o nível de previsibilidade ou criatividade.',
      },
    ],
    pedagogicalExplanation:
      'A Temperatura regula o quão previsível ou criativa será a seleção dos próximos tokens: valores próximos de 0 produzem respostas diretas e determinísticas; valores mais altos aumentam diversidade e criatividade.',
    hint: 'Qual parâmetro tem nome emprestado da termodinâmica para medir "agitação/aleatoriedade"?',
  },
  {
    id: 'q79',
    category: 'cloud_mlops',
    prompt: 'Qual é a principal diferença entre o Google AI Studio e o Vertex AI Studio em termos de usuários-alvo?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'O Google AI Studio exige experiência em programação, enquanto o Vertex AI Studio oferece uma interface sem código para interagir com modelos.',
        isCorrect: false,
        wrongReason:
          'Os papéis estão invertidos quanto à complexidade: o Google AI Studio é a porta de entrada mais rápida e simples para prototipagem, enquanto o Vertex AI Studio atende fluxos empresariais avançados.',
      },
      {
        id: 'b',
        text: 'O Google AI Studio serve para criar modelos personalizados, enquanto o Vertex AI Studio serve para usar modelos pré-treinados.',
        isCorrect: false,
        wrongReason:
          'Na verdade, o Vertex AI Studio inclui recursos completos de ajuste, governança e implantação corporativa em escala.',
      },
      {
        id: 'c',
        text: 'O Google AI Studio é destinado a iniciantes e experimentos, enquanto o Vertex AI Studio atende profissionais e projetos de grande escala.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'O Google AI Studio serve para acessar modelos de geração de imagens, enquanto o Vertex AI Studio serve para modelos baseados em texto.',
        isCorrect: false,
        wrongReason:
          'Ambos suportam capacidades multimodais; a diferença chave está no perfil de uso (prototipagem rápida vs. produção empresarial escalável).',
      },
    ],
    pedagogicalExplanation:
      'O Google AI Studio prioriza agilidade, facilidade de uso e experimentação rápida de prompts, enquanto o Vertex AI Studio integra governança, MLOps, ajuste avançado e escala corporativa.',
    hint: 'Compare prototipagem ágil/experimentação versus escala e governança de produção corporativa.',
  },
  {
    id: 'q80',
    category: 'agentes',
    prompt: 'Qual destas afirmações descreve melhor a função do "raciocínio de repetição" em um agente de IA generativa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Estabelece um conjunto único de instruções para o agente seguir sem desvios.',
        isCorrect: false,
        wrongReason:
          'Um conjunto rígido sem desvios descreve automação determinística estática, não um ciclo adaptativo de observação e raciocínio.',
      },
      {
        id: 'b',
        text: 'Permite que o agente interaja com os usuários de maneira conversacional, respondendo a comandos e perguntas.',
        isCorrect: false,
        wrongReason:
          'Responder perguntas em formato de diálogo é capacidade conversacional do LLM, não o mecanismo iterativo de resolução de problemas.',
      },
      {
        id: 'c',
        text: 'Orienta o agente por um processo iterativo de observação, raciocínio interno e tomada de decisão para resolver tarefas.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Restringe as ações do agente a um conjunto predefinido de respostas, garantindo um comportamento previsível.',
        isCorrect: false,
        wrongReason:
          'Restringir respostas a scripts fixos elimina a autonomia adaptativa que o loop de raciocínio proporciona.',
      },
    ],
    pedagogicalExplanation:
      'O loop de raciocínio (raciocínio de repetição) permite que o agente observe o resultado de cada etapa, reflita sobre o que falta, escolha a próxima ferramenta e ajuste o plano até atingir a meta.',
    hint: 'Por que se chama raciocínio "de repetição" (loop)? Porque o agente observa → pensa → age em ciclos.',
  },
  {
    id: 'q81',
    category: 'agentes',
    prompt: 'Qual dos seguintes cenários ilustra melhor o conceito de um sistema multiagente no contexto da IA generativa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Um único agente de IA capaz de realizar várias tarefas, como escrever e-mails e resumir documentos.',
        isCorrect: false,
        wrongReason:
          'Um único agente realizando múltiplas tarefas ainda é um sistema monoagente.',
      },
      {
        id: 'b',
        text: 'Um agente de IA que usa várias ferramentas, como um banco de dados e uma API de pesquisa na Web, para concluir uma tarefa.',
        isCorrect: false,
        wrongReason:
          'Um agente conectado a várias ferramentas continua sendo um único agente — "multiagente" exige múltiplos agentes distintos colaborando.',
      },
      {
        id: 'c',
        text: 'Um sistema em que vários agentes de IA especializados colaboram para alcançar uma meta complexa, como reservar uma viagem.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Um agente de IA que pode ser personalizado com diferentes parâmetros para se adaptar a diferentes tarefas.',
        isCorrect: false,
        wrongReason:
          'Ajustar parâmetros de um único agente não forma uma arquitetura multiagente colaborativa.',
      },
    ],
    pedagogicalExplanation:
      'Em sistemas multiagentes, diferentes agentes especializados (ex.: um para voos, outro para hotéis, outro para orçamento) trocam informações e colaboram para concluir objetivos complexos.',
    hint: 'A palavra "multiagente" exige mais de um agente especializado trabalhando em equipe.',
  },
  {
    id: 'q82',
    category: 'agentes',
    prompt:
      'Imagine um agente de IA com a tarefa de programar uma reunião de equipe. Ele precisa acessar a agenda dos membros da equipe, propor horários adequados e enviar convites. Qual combinação de ferramentas de agentes seria mais essencial para essa tarefa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Funções e bancos de dados.',
        isCorrect: false,
        wrongReason:
          'Bancos de dados passivos não oferecem integração direta com serviços externos de agenda em tempo real e disparo de convites como APIs dedicadas.',
      },
      {
        id: 'b',
        text: 'Funções e repositórios de dados.',
        isCorrect: false,
        wrongReason:
          'Repositórios de dados servem para recuperar documentos/informações internas (como em RAG), não para acionar ações em APIs de calendário e convites.',
      },
      {
        id: 'c',
        text: 'Plug-ins e repositórios de dados.',
        isCorrect: false,
        wrongReason:
          'Um repositório de dados estático não consulta disponibilidade ao vivo no Google Agenda nem envia convites de reunião.',
      },
      {
        id: 'd',
        text: 'Extensões e plug-ins.',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'Extensões conectam o agente diretamente a APIs externas em tempo real (como o Google Agenda), enquanto plug-ins fornecem ações especializadas para agendar horários e disparar convites.',
    hint: 'Para ler agendas ao vivo e enviar convites em serviços externos, o agente precisa se conectar a APIs e módulos de ação.',
  },
  {
    id: 'q83',
    category: 'rag_embasamento',
    prompt:
      'De acordo com as arquiteturas de IA generativa, como um modelo de linguagem grande (LLM) interage com os repositórios de dados em um fluxo de trabalho de geração aumentada de recuperação (RAG)?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'O LLM recebe passivamente informações de armazenamentos de dados, aguardando que atualizações sejam enviadas a ele.',
        isCorrect: false,
        wrongReason:
          'Na RAG, a consulta acontece sob demanda quando o usuário faz uma pergunta — o LLM não fica aguardando atualizações passivas.',
      },
      {
        id: 'b',
        text: 'O LLM usa armazenamentos de dados para expandir permanentemente seu conhecimento básico e parâmetros.',
        isCorrect: false,
        wrongReason:
          'A RAG não altera nem expande permanentemente os pesos/parâmetros do LLM; os dados ficam no repositório externo e são consultados a cada solicitação.',
      },
      {
        id: 'c',
        text: 'O LLM consulta os repositórios de dados para recuperar informações relevantes para a solicitação de um usuário, enriquecendo a resposta.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'O LLM depende exclusivamente de repositórios de dados para gerar respostas, ignorando o conhecimento interno.',
        isCorrect: false,
        wrongReason:
          'O LLM continua usando sua compreensão de linguagem e raciocínio internos para interpretar a pergunta e redigir a resposta combinando o contexto recuperado.',
      },
    ],
    pedagogicalExplanation:
      'Em um fluxo RAG, o sistema consulta o repositório de dados com base na pergunta do usuário, recupera os trechos mais relevantes e os injeta no contexto para o LLM formular uma resposta informada.',
    hint: 'A interação acontece dinamicamente no momento da consulta do usuário.',
  },
  {
    id: 'q84',
    category: 'cloud_mlops',
    prompt: 'Quais são as principais etapas do planejamento de impacto na implementação de soluções de IA generativa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Coletar e analisar dados com foco em metas de curto prazo no início.',
        isCorrect: false,
        wrongReason:
          'Focar apenas em curto prazo sem definir métricas claras nem prever um ciclo contínuo de melhoria limita o impacto sustentável.',
      },
      {
        id: 'b',
        text: 'Priorizar os recursos de IA sem considerar as implicações éticas.',
        isCorrect: false,
        wrongReason:
          'Ignorar implicações éticas gera riscos graves de viés, privacidade e rejeição pelos usuários.',
      },
      {
        id: 'c',
        text: 'Definir as principais métricas, coletar e analisar dados e iterar e melhorar.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Focar na adoção de tecnologia e assumir que o impacto positivo vai acontecer.',
        isCorrect: false,
        wrongReason:
          'Implantar tecnologia sem medir resultados ou analisar dados não garante retorno nem permite corrigir falhas.',
      },
    ],
    pedagogicalExplanation:
      'Um planejamento de impacto eficaz define métricas de sucesso desde o início, coleta e analisa evidências reais de uso e estabelece ciclos contínuos de iteração e melhoria.',
    hint: 'Pense em um ciclo contínuo de gestão: medir → analisar → aprimorar.',
  },
  {
    id: 'q85',
    category: 'agentes',
    prompt: 'Qual das opções a seguir identifica melhor os principais componentes de um agente de IA?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Conexões de API, funções do Cloud e um banco de dados sofisticado.',
        isCorrect: false,
        wrongReason:
          'Esses elementos formam um backend tradicional; falta o núcleo inteligente (modelo de fundação) e o ciclo autônomo de raciocínio.',
      },
      {
        id: 'b',
        text: 'Um algoritmo complexo, uma interface do usuário e um sistema de armazenamento de dados.',
        isCorrect: false,
        wrongReason:
          'Uma interface e um banco com algoritmo não configuram um agente capaz de planejar e usar ferramentas autonomamente.',
      },
      {
        id: 'c',
        text: 'Raciocínio de repetição, ferramentas e um modelo de fundação.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Um manual do usuário detalhado, chatbots de atendimento ao cliente e técnicas avançadas de marketing.',
        isCorrect: false,
        wrongReason:
          'Manuais e técnicas de marketing não são componentes arquiteturais de um agente de IA.',
      },
    ],
    pedagogicalExplanation:
      'A tríade essencial de um agente de IA generativa é: Modelo de Fundação (cérebro/linguagem), Raciocínio de Repetição (loop de decisão) e Ferramentas (mãos para interagir com sistemas externos).',
    hint: 'Lembre da fórmula: Cérebro (modelo) + Processo iterativo + Mãos (ferramentas).',
  },
  {
    id: 'q86',
    category: 'rag_embasamento',
    prompt:
      'Qual recurso principal da Vertex AI para Pesquisa ajuda a mitigar o problema de alucinações na IA generativa, garantindo que os resultados da pesquisa sejam baseados em informações confiáveis?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Embasamento',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'Pesquisa multimodal',
        isCorrect: false,
        wrongReason:
          'Pesquisa multimodal permite buscar usando texto e imagens juntos, mas o mecanismo que ancora as respostas em fatos confiáveis para evitar invenções é o embasamento.',
      },
      {
        id: 'c',
        text: 'Controles de acesso granulares',
        isCorrect: false,
        wrongReason:
          'Controles de acesso definem quem pode ver determinados documentos (segurança), não impedem o modelo de fabricar fatos.',
      },
      {
        id: 'd',
        text: 'Análises avançadas',
        isCorrect: false,
        wrongReason:
          'Análises avançadas medem métricas de uso e cliques na busca, não ancoram respostas generativas contra alucinações.',
      },
    ],
    pedagogicalExplanation:
      'O embasamento (grounding) na Vertex AI para Pesquisa vincula as respostas sintetizadas a documentos e fontes factuais verificadas, reduzindo drasticamente alucinações.',
    hint: 'Qual técnica ancora respostas generativas em dados reais verificáveis?',
  },
  {
    id: 'q87',
    category: 'agentes',
    prompt:
      'Qual é uma das principais vantagens de usar uma abordagem híbrida (combinando IA determinista e generativa) ao criar agentes de conversação com o Pacote de engajamento do cliente do Google Cloud?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Permite um controle estrito sobre o comportamento do agente, aproveitando a flexibilidade da IA generativa.',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'Permite que os agentes lidem apenas com consultas de clientes simples e previsíveis.',
        isCorrect: false,
        wrongReason:
          'Fluxos estritamente simples já são cobertos por regras deterministas; a parte generativa serve justamente para ampliar a flexibilidade em perguntas abertas.',
      },
      {
        id: 'c',
        text: 'Elimina a necessidade de agentes humanos nas interações com o cliente.',
        isCorrect: false,
        wrongReason:
          'Atendentes humanos continuam necessários para casos complexos, sensíveis ou escalonamentos.',
      },
      {
        id: 'd',
        text: 'Restringe as respostas do agente a scripts predefinidos, garantindo consistência.',
        isCorrect: false,
        wrongReason:
          'Se ficasse restrito apenas a scripts fixos, o agente perderia os benefícios da IA generativa.',
      },
    ],
    pedagogicalExplanation:
      'A abordagem híbrida une fluxos deterministas (regras rígidas para passos críticos como pagamentos ou conformidade) com a fluidez e flexibilidade da IA generativa em conversas naturais.',
    hint: 'Por que juntar regras previsíveis (deterministas) com criatividade controlada (generativa)?',
  },
  {
    id: 'q88',
    category: 'agentes',
    prompt: 'Qual é o objetivo principal do Google Gemini Enterprise dentro de uma organização?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Fornecer uma plataforma centralizada para organizar e acessar agentes de IA que podem usar os dados da empresa para auxiliar os funcionários.',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'Fornecer uma interface voltada ao cliente para interagir com chatbots com tecnologia de IA.',
        isCorrect: false,
        wrongReason:
          'O Gemini Enterprise é focado na produtividade interna dos colaboradores da organização, não no atendimento externo ao consumidor.',
      },
      {
        id: 'c',
        text: 'Melhorar as defesas de cibersegurança da organização detectando e evitando violações de dados.',
        isCorrect: false,
        wrongReason:
          'Detecção e resposta a ameaças cibernéticas pertencem a ferramentas como Security Command Center e SecOps, não ao Gemini Enterprise.',
      },
      {
        id: 'd',
        text: 'Criar um repositório centralizado para armazenar e gerenciar todos os dados da empresa.',
        isCorrect: false,
        wrongReason:
          'Ele se conecta aos repositórios existentes onde os dados já vivem, sem obrigar a migrar todos os dados corporativos para um único novo banco.',
      },
    ],
    pedagogicalExplanation:
      'O Gemini Enterprise centraliza a criação, descoberta e o uso seguro de agentes corporativos pelos funcionários, conectando-se às múltiplas fontes de dados da empresa.',
    hint: 'Lembre-se do público-alvo principal do Gemini Enterprise: os funcionários dentro da organização.',
  },
];
