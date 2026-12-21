import { QuizQuestion } from '../types/quiz';

export const QUESTIONS_PART_1: QuizQuestion[] = [
  {
    id: 'q1',
    category: 'etica_seguranca',
    prompt:
      'Um departamento de recursos humanos implementa um modelo de IA generativa para analisar currículos e fornecer uma lista selecionada de candidatos. Os recrutadores percebem que a IA ignora de forma sistemática alguns candidatos aparentemente qualificados, mas não fornece nenhuma explicação para as classificações ou exclusões. A empresa precisa resolver essa falta de transparência. O que deve ser feito?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Coletar um conjunto de dados maior e mais diversificado para o modelo de IA generativa',
        isCorrect: false,
        wrongReason:
          'Embora um conjunto de dados maior e mais diversificado possa melhorar a acurácia e reduzir vieses, isso não torna o processo de seleção transparente. Os recrutadores continuariam sem saber por que determinados candidatos foram selecionados ou excluídos.',
      },
      {
        id: 'b',
        text: 'Ajustar o modelo de IA generativa',
        isCorrect: false,
        wrongReason:
          'O ajuste (fine-tuning) otimiza o desempenho do modelo na tarefa de triagem, mas não revela como ele toma decisões. Mesmo com uma lista melhor, o raciocínio por trás dos critérios de seleção continuaria opaco.',
      },
      {
        id: 'c',
        text: 'Implementar políticas de IA generativa explicáveis',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Desenvolver avaliações de equidade para o modelo de IA generativa',
        isCorrect: false,
        wrongReason:
          'Avaliações de imparcialidade ajudam a identificar vieses discriminatórios, mas não explicam o raciocínio específico por trás da classificação ou exclusão de cada candidato.',
      },
    ],
    pedagogicalExplanation:
      'A IA explicável torna os processos de tomada de decisão dos modelos transparentes e compreensíveis, permitindo que o RH entenda quais fatores foram usados para classificar ou excluir candidatos — um pilar essencial para confiança e uso ético.',
    hint: 'O problema central citado no cenário é a falta de transparência e explicação sobre como o modelo chega às suas decisões.',
  },
  {
    id: 'q2',
    category: 'modelos',
    prompt:
      'Uma empresa está avaliando o uso de modelos de linguagem grande (LLMs) para aprimorar as operações e as interações com os clientes. Qual é a principal característica dos LLMs?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Os LLMs se destacam em tarefas técnicas altamente específicas que exigem conhecimento profundo de uma área.',
        isCorrect: false,
        wrongReason:
          'Embora possam ser aplicados a tarefas específicas, a principal força dos LLMs é a compreensão geral da linguagem derivada de treinamento amplo, permitindo versatilidade em múltiplas aplicações.',
      },
      {
        id: 'b',
        text: 'Os LLMs aprendem e generalizam de forma eficaz utilizando pequenos conjuntos de dados para aplicações específicas.',
        isCorrect: false,
        wrongReason:
          'Pelo contrário: os LLMs exigem enormes volumes de dados no treinamento para desenvolver competências amplas. Conjuntos limitados só funcionam em ajustes pontuais após o pré-treinamento.',
      },
      {
        id: 'c',
        text: 'Os LLMs têm forte raciocínio lógico inato e habilidades de resolução de problemas sem a necessidade de comandos adicionais.',
        isCorrect: false,
        wrongReason:
          'Capacidades de raciocínio avançado exigem boa engenharia de comando (como cadeia de pensamento) e orientação, além de estarem sujeitas a limitações como alucinações.',
      },
      {
        id: 'd',
        text: 'Os LLMs são treinados com grandes conjuntos de dados e têm ampla compreensão da linguagem e do contexto, além de adaptabilidade a diversas tarefas.',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'Como modelos de fundação, os LLMs são treinados com quantidades massivas de dados diversos (texto, código, etc.). Isso gera uma compreensão profunda de linguagem e contexto, conferindo flexibilidade para múltiplos casos de uso.',
    hint: 'Pense no significado da palavra "Grande" em Large Language Models: volume de dados e amplitude de uso.',
  },
  {
    id: 'q3',
    category: 'fundamentos',
    prompt:
      'Um robô com inteligência artificial aprende as rotas ideais para a entrega de encomendas em uma cidade. A empresa recebe avaliações positivas por entregas rápidas dentro do prazo e negativas por atrasos ou falhas. Com esse feedback, o robô aprimora a navegação. Que tipo de machine learning está sendo usado para treinar o robô?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Aprendizado supervisionado',
        isCorrect: false,
        wrongReason:
          'O aprendizado supervisionado exige dados previamente rotulados com a saída correta para cada entrada. Aqui não há rotas pré-rotuladas: o robô descobre as melhores rotas por tentativa e erro.',
      },
      {
        id: 'b',
        text: 'Aprendizado profundo',
        isCorrect: false,
        wrongReason:
          'O aprendizado profundo (redes neurais multicamadas) pode ser usado como técnica interna, mas o paradigma de aprendizado descrito — baseado em recompensas e penalidades — é outro.',
      },
      {
        id: 'c',
        text: 'Aprendizado não supervisionado',
        isCorrect: false,
        wrongReason:
          'O aprendizado não supervisionado busca padrões em dados sem rótulos e sem feedback ou objetivo direcionado. O robô tem uma meta clara e aprende diretamente com avaliações.',
      },
      {
        id: 'd',
        text: 'Aprendizado por reforço',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'No aprendizado por reforço, um agente interage com o ambiente e recebe recompensas (avaliações positivas) e penalidades (avaliações negativas), ajustando suas ações para maximizar recompensas ao longo do tempo.',
    hint: 'Observe o mecanismo de "avaliações positivas e negativas" guiando o comportamento por tentativa e erro.',
  },
  {
    id: 'q4',
    category: 'agentes',
    prompt:
      'Uma empresa quer usar IA generativa para automatizar fluxos de trabalho complexos e melhorar a tomada de decisões em diversos departamentos. Para isso, está considerando a implementação de agentes de IA como um dos pilares da estratégia. Qual é a principal função de um agente de IA em um sistema de IA generativa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Fornecer a capacidade computacional necessária para o treinamento e a execução de modelos de IA avançados',
        isCorrect: false,
        wrongReason:
          'Fornecer recursos computacionais (GPUs, TPUs, servidores) é o papel da camada de infraestrutura, não do agente de tomada de decisão.',
      },
      {
        id: 'b',
        text: 'Servir como interface do usuário para a interação com modelos de IA',
        isCorrect: false,
        wrongReason:
          'Interfaces permitem ao usuário conversar com modelos, mas a essência de um agente é raciocinar e agir de forma autônoma, indo muito além de ser apenas uma tela.',
      },
      {
        id: 'c',
        text: 'Ser um sistema inteligente capaz de analisar, usar ferramentas e tomar decisões para atingir objetivos',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Servir como um local central de armazenamento para os dados utilizados pelos modelos de IA',
        isCorrect: false,
        wrongReason:
          'O armazenamento é função de repositórios e bancos de dados. Os agentes utilizam essas bases como ferramentas, mas seu papel principal é raciocinar e agir.',
      },
    ],
    pedagogicalExplanation:
      'Agentes de IA generativa combinam modelos de fundação, loop de raciocínio e ferramentas para observar o ambiente, analisar informações e executar ações autônomas em direção a uma meta.',
    hint: 'Diferente de um modelo passivo ou de um banco de dados, um agente "observa, raciocina e age".',
  },
  {
    id: 'q5',
    category: 'modelos',
    prompt:
      'Uma agência de publicidade precisa criar rapidamente diversas imagens fotorrealistas a partir de textos para campanhas de clientes porque as sessões de fotos tradicionais são muito lentas e caras. O objetivo da agência é gerar recursos visuais de alta qualidade com base em texto para acelerar o processo e reduzir custos. Qual modelo de fundação do Google ela deve usar?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Gemini',
        isCorrect: false,
        wrongReason:
          'Embora o Gemini seja multimodal e compreenda imagens e texto, ele não é o modelo especializado exclusivamente na geração fotorrealista de imagens a partir de texto.',
      },
      {
        id: 'b',
        text: 'Gemma',
        isCorrect: false,
        wrongReason:
          'Gemma é uma família de modelos leves e abertos voltados principalmente para geração de texto e código, não para criação de imagens fotorrealistas.',
      },
      {
        id: 'c',
        text: 'Veo',
        isCorrect: false,
        wrongReason:
          'O Veo é o modelo de geração de vídeo do Google a partir de texto ou imagens estáticas, não para gerar fotografias estáticas.',
      },
      {
        id: 'd',
        text: 'Imagen',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'O Imagen é o modelo avançado de difusão texto-para-imagem do Google, projetado especificamente para gerar imagens fotorrealistas e visuais de alta fidelidade a partir de descrições textuais.',
    hint: 'Associe cada modelo do Google à sua mídia principal: Veo = vídeo, Gemma = texto aberto, e qual é focado em imagem?',
  },
  {
    id: 'q6',
    category: 'cloud_mlops',
    prompt:
      'Uma empresa planeja integrar IA generativa às operações, mas não quer ficar dependente de um único fornecedor de tecnologia. A empresa prioriza a capacidade de escolher e integrar diferentes ferramentas e plataformas de IA à medida que as necessidades evoluem. Qual característica do Google Cloud acabaria com essa preocupação?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'A ênfase do Google Cloud em uma abordagem aberta nas soluções de IA',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'O compromisso do Google Cloud com soluções de IA próprias e altamente integradas',
        isCorrect: false,
        wrongReason:
          'Depender apenas de tecnologias proprietárias fechadas aumentaria o risco de aprisionamento tecnológico (vendor lock-in), indo contra a flexibilidade desejada.',
      },
      {
        id: 'c',
        text: 'A estratégia do Google Cloud com priorização de serviços de IA totalmente gerenciados que simplificam a experiência do usuário',
        isCorrect: false,
        wrongReason:
          'Serviços totalmente gerenciados oferecem conveniência, mas não respondem diretamente à preocupação de portabilidade e liberdade de escolha entre fornecedores.',
      },
      {
        id: 'd',
        text: 'O foco do Google Cloud em automação de fluxos de trabalho de IA',
        isCorrect: false,
        wrongReason:
          'A automação agiliza processos operacionais, mas não resolve a dependência de fornecedor único nem garante padrões abertos de interoperabilidade.',
      },
    ],
    pedagogicalExplanation:
      'A abordagem aberta do Google Cloud (com suporte a modelos abertos, frameworks diversos e padrões interoperáveis) permite escolher a melhor tecnologia para cada caso e evita a dependência de um único fornecedor.',
    hint: 'Qual alternativa trata diretamente de evitar o aprisionamento (lock-in) e manter liberdade de escolha?',
  },
  {
    id: 'q7',
    category: 'rag_embasamento',
    prompt:
      'A equipe de pesquisa de uma empresa de consultoria precisa analisar diversos relatórios e documentos extensos para identificar tendências importantes e fazer recomendações aos clientes. A equipe precisa de um método para entender rapidamente as principais conclusões de cada documento, conectar informações de diferentes fontes e organizar as ideias para o relatório. Qual produto do Google Cloud deve ser usado?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Gemini Notebook',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'App do Gemini',
        isCorrect: false,
        wrongReason:
          'O App do Gemini é um assistente conversacional de propósito geral, mas não foi projetado especificamente para gerenciar múltiplas fontes carregadas, gerar notas rastreáveis e cruzar documentos de pesquisa.',
      },
      {
        id: 'c',
        text: 'Vertex AI para Pesquisa',
        isCorrect: false,
        wrongReason:
          'O Vertex AI para Pesquisa serve para construir mecanismos de busca em aplicativos corporativos, não oferecendo a experiência interativa de caderno de pesquisa com resumos e notas por documento.',
      },
      {
        id: 'd',
        text: 'Gemini para Google Workspace',
        isCorrect: false,
        wrongReason:
          'Embora auxilie na produtividade dentro do Docs e Drive, não oferece o ambiente dedicado de análise cruzada de múltiplos documentos extensos e organização de insights em notas.',
      },
    ],
    pedagogicalExplanation:
      'O Gemini Notebook (NotebookLM) é um caderno assistido por IA fundamentado nas fontes carregadas pelo usuário, ideal para sintetizar relatórios extensos, conectar insights e manter rastreabilidade das citações.',
    hint: 'A equipe precisa carregar vários relatórios, fazer perguntas baseadas neles e organizar notas de pesquisa.',
  },
  {
    id: 'q8',
    category: 'agentes',
    prompt:
      'Uma rede de supermercados tem dados em diversos sistemas internos, como vendas, estoque e marketing. Os funcionários perdem tempo procurando informações sobre desempenho de produtos, estoque e eficácia de campanhas. Eles precisam de uma maneira centralizada de acessar e compreender dados facilmente em todos esses sistemas para tomar decisões melhores e aumentar a eficiência. Qual produto do Google Cloud deve ser usado?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Gemini para Google Workspace',
        isCorrect: false,
        wrongReason:
          'O Gemini para Google Workspace melhora o trabalho em Gmail, Docs e Planilhas, mas não centraliza agentes personalizados conectados a múltiplos sistemas internos distintos como ERP, estoque e vendas.',
      },
      {
        id: 'b',
        text: 'Gemini Enterprise',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Vertex AI para Pesquisa',
        isCorrect: false,
        wrongReason:
          'Embora ajude a indexar e pesquisar dados, o Vertex AI para Pesquisa não entrega a plataforma completa de agentes personalizados que automatizam recuperação e insights proativos para equipes.',
      },
      {
        id: 'd',
        text: 'Conversational Agents',
        isCorrect: false,
        wrongReason:
          'Agentes de conversação são voltados principalmente a chatbots de atendimento ao cliente, não a centralizar o acesso interno dos funcionários aos sistemas corporativos.',
      },
    ],
    pedagogicalExplanation:
      'O Gemini Enterprise permite criar e organizar agentes de IA personalizados para funcionários acessarem, cruzarem e compreenderem dados armazenados em diferentes sistemas corporativos de forma centralizada.',
    hint: 'Pense na plataforma centralizada voltada para capacitar colaboradores internos com agentes conectados aos dados da empresa.',
  },
  {
    id: 'q9',
    category: 'cloud_mlops',
    prompt:
      'Uma empresa de tecnologia tem equipes separadas que usam diferentes ferramentas para projetos de machine learning, o que gera retrabalho e problemas de escalabilidade. A empresa precisa de uma plataforma central para gerenciar o desenvolvimento, a implantação e o monitoramento da IA de forma eficiente. Qual produto do Google Cloud deve ser usado?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Cloud Functions',
        isCorrect: false,
        wrongReason:
          'Cloud Functions executa código serverless orientado a eventos. Pode compor um fluxo, mas não gerencia o ciclo de vida completo de machine learning (dados, treino, avaliação e monitoramento).',
      },
      {
        id: 'b',
        text: 'Vertex AI',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Gemini Enterprise',
        isCorrect: false,
        wrongReason:
          'O Gemini Enterprise foca em disponibilizar agentes corporativos para colaboradores acessarem dados da empresa, e não em ser a plataforma de engenharia para treinar e monitorar modelos de ML.',
      },
      {
        id: 'd',
        text: 'BigQuery',
        isCorrect: false,
        wrongReason:
          'O BigQuery é um data warehouse analítico serverless. Ele armazena e analisa dados usados por modelos, mas não gerencia todo o pipeline de desenvolvimento e implantação de ML.',
      },
    ],
    pedagogicalExplanation:
      'A Vertex AI é a plataforma unificada de ML e IA generativa do Google Cloud, reunindo preparação de dados, treinamento, avaliação, implantação e monitoramento em um só lugar.',
    hint: 'Qual é a plataforma unificada de ponta a ponta para times de Ciência de Dados e ML no Google Cloud?',
  },
  {
    id: 'q10',
    category: 'rag_embasamento',
    prompt:
      'O chatbot de IA de uma empresa de software tem dificuldades para responder às perguntas dos clientes sobre recursos lançados recentemente porque essas informações não constam nos dados de treinamento originais. A empresa quer que o chatbot use a documentação mais recente do produto para fornecer respostas precisas e atualizadas, sem a necessidade de treinar o modelo novamente. Qual técnica deve ser usada?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Ajuste de detalhes',
        isCorrect: false,
        wrongReason:
          'O ajuste de detalhes (fine-tuning) exige retreinar o modelo com novos dados, o que é mais lento, custoso e contraria o requisito explícito de não treinar o modelo novamente.',
      },
      {
        id: 'b',
        text: 'Engenharia de comando',
        isCorrect: false,
        wrongReason:
          'Apenas ajustar o prompt não injeta conhecimento novo que não existe nos pesos do modelo sem uma fonte de dados recuperada dinamicamente.',
      },
      {
        id: 'c',
        text: 'Geração aumentada por recuperação (RAG)',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Human-in-the-loop (HITL)',
        isCorrect: false,
        wrongReason:
          'HITL envolve revisão ou intervenção humana no fluxo, mas não conecta automaticamente o chatbot à documentação mais recente do produto.',
      },
    ],
    pedagogicalExplanation:
      'A RAG permite que o modelo consulte uma base externa (como a documentação atualizada) no momento da pergunta e use esses trechos recuperados para responder com precisão, sem precisar de retreinamento.',
    hint: 'A chave está em buscar informações em uma fonte externa atualizada antes de gerar a resposta.',
  },
  {
    id: 'q11',
    category: 'modelos',
    prompt:
      'Um analista de negócios consulta um modelo de IA generativa para saber a receita trimestral de uma pequena startup que entrou recentemente no mercado. O modelo apresenta com segurança um valor específico de receita e até menciona um suposto comunicado de imprensa detalhando o sucesso da empresa. No entanto, após uma investigação mais aprofundada, o analista descobre que a startup ainda não divulgou um relatório financeiro e não existe tal comunicado. Isso é exemplo de qual limitação?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Viés',
        isCorrect: false,
        wrongReason:
          'Viés refere-se à reprodução de desequilíbrios ou preconceitos dos dados de treinamento, não à invenção de fatos, números e documentos inexistentes.',
      },
      {
        id: 'b',
        text: 'Limite de conhecimento',
        isCorrect: false,
        wrongReason:
          'Limite de conhecimento explica quando o modelo não foi treinado sobre eventos recentes (e deveria dizer que não sabe). Aqui o problema específico é fabricar fatos plausíveis com confiança.',
      },
      {
        id: 'c',
        text: 'Dependência de dados',
        isCorrect: false,
        wrongReason:
          'Dependência de dados trata de como a qualidade do conjunto de treino impacta o desempenho geral, mas não nomeia o fenômeno de inventar citações e valores falsos.',
      },
      {
        id: 'd',
        text: 'Alucinações',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'Alucinações ocorrem quando modelos geram afirmações convincentes e gramaticalmente plausíveis, porém factualmente falsas ou inteiramente inventadas por falta de verificação em fontes reais.',
    hint: 'Como chamamos quando a IA "inventa" com convicção um dado ou uma referência que não existe?',
  },
  {
    id: 'q12',
    category: 'rag_embasamento',
    prompt:
      'Uma ferramenta de IA generativa que responde a perguntas sobre políticas para funcionários está fornecendo informações desatualizadas e imprecisas, causando confusão. A empresa precisa que a ferramenta gere respostas confiáveis com base nos documentos oficiais mais recentes. O que deve ser feito?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Aperfeiçoar o modelo de linguagem com um conjunto de dados mais amplo de conhecimento geral',
        isCorrect: false,
        wrongReason:
          'Mais conhecimento geral não garante que a IA siga as políticas internas específicas e recém-atualizadas da empresa.',
      },
      {
        id: 'b',
        text: 'Aumentar a configuração de temperatura do modelo de linguagem',
        isCorrect: false,
        wrongReason:
          'Aumentar a temperatura eleva a aleatoriedade e a criatividade das respostas, o que tende a gerar ainda mais imprecisões factuais.',
      },
      {
        id: 'c',
        text: 'Implementar técnicas de embasamento',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Reduzir o parâmetro de contagem de tokens',
        isCorrect: false,
        wrongReason:
          'Reduzir o limite de tokens apenas encurta o tamanho máximo da resposta, sem corrigir a veracidade ou atualização do conteúdo.',
      },
    ],
    pedagogicalExplanation:
      'O embasamento (grounding) conecta as respostas do modelo a fontes de dados verificáveis — como os documentos oficiais mais recentes da empresa — reduzindo alucinações e garantindo confiabilidade.',
    hint: 'Precisamos ancorar as respostas do modelo em documentos oficiais verificáveis.',
  },
  {
    id: 'q13',
    category: 'modelos',
    prompt:
      'Uma equipe de vendas quer criar apresentações em vídeo dinâmicas e personalizadas para clientes em potencial. A equipe recebe informações de clientes em vários formatos e precisa de um modelo de IA que transforme esses dados em conteúdo de vídeo envolvente e adaptado às necessidades e aos desafios de cada cliente. Qual modelo do Google deve ser usado?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Gemma',
        isCorrect: false,
        wrongReason:
          'Gemma é uma família de modelos abertos e leves voltada para desenvolvimento personalizado de texto, não para geração de vídeos.',
      },
      {
        id: 'b',
        text: 'Gemini',
        isCorrect: false,
        wrongReason:
          'O Gemini compreende e processa texto, imagem, áudio e vídeo de forma multimodal, mas não é o modelo especializado do Google para sintetizar conteúdo em vídeo.',
      },
      {
        id: 'c',
        text: 'Imagen',
        isCorrect: false,
        wrongReason:
          'O Imagen é especializado na geração de imagens estáticas de alta qualidade a partir de texto, não vídeos.',
      },
      {
        id: 'd',
        text: 'Veo',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'O Veo é o modelo de fundação do Google voltado para geração de vídeo de alta qualidade a partir de prompts de texto ou imagens estáticas.',
    hint: 'A equipe quer produzir apresentações em VÍDEO dinâmicas.',
  },
  {
    id: 'q14',
    category: 'cloud_mlops',
    prompt:
      'Uma empresa varejista em crescimento, com suporte fragmentado por telefone, e-mail e chat básico no site, precisa de uma solução unificada em nuvem. A empresa precisa de canais de comunicação integrados, experiências consistentes para os clientes e suporte escalonável que garanta segurança e privacidade. Qual produto do Google Cloud deve ser usado?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Plataforma Vertex AI',
        isCorrect: false,
        wrongReason:
          'A Vertex AI serve para criar e gerenciar modelos de ML, mas não entrega uma solução pronta de central de atendimento omnichannel com roteamento de agentes e telefonia.',
      },
      {
        id: 'b',
        text: 'Central de atendimento como serviço do Google Cloud',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'IA de conversação',
        isCorrect: false,
        wrongReason:
          'IA de conversação é um conceito/tecnologia mais ampla para chatbots, não a infraestrutura completa de contact center com integração de telefone, SMS, e-mail e CRM.',
      },
      {
        id: 'd',
        text: 'Vertex AI para Pesquisa',
        isCorrect: false,
        wrongReason:
          'Vertex AI para Pesquisa melhora a busca em documentos e autoatendimento, mas não gerencia canais integrados nem filas de atendentes.',
      },
    ],
    pedagogicalExplanation:
      'A Central de atendimento como serviço do Google Cloud (CCaaS) unifica canais (voz, chat, e-mail, SMS), oferece suporte omnichannel, integra-se a CRMs e escala com segurança gerenciada.',
    hint: 'A varejista precisa unificar atendimento telefônico, e-mail e chat em uma única solução de contact center na nuvem.',
  },
  {
    id: 'q15',
    category: 'agentes',
    prompt:
      'Uma organização quer melhorar a forma como os funcionários acessam e usam informações internas espalhadas em diversos sistemas. Ela quer disponibilizar ferramentas que compreendam e aproveitem esses dados para aprimorar a produtividade e a tomada de decisões. Qual é o principal benefício de usar o Gemini Enterprise nesse cenário?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'O foco do Gemini Enterprise é aprimorar o engajamento dos clientes externos usando chatbots com tecnologia de IA.',
        isCorrect: false,
        wrongReason:
          'O Gemini Enterprise foi criado especificamente para colaboradores internos usarem o conhecimento corporativo, não para chatbots voltados a consumidores externos.',
      },
      {
        id: 'b',
        text: 'O Gemini Enterprise gerencia a infraestrutura e o hardware necessários para o treinamento de modelos de IA.',
        isCorrect: false,
        wrongReason:
          'Ele opera sobre a infraestrutura do Google Cloud; seu foco não é gerenciar hardware diretamente, mas criar e implantar agentes para o trabalho intelectual.',
      },
      {
        id: 'c',
        text: 'Com o Gemini Enterprise, os funcionários podem encontrar e usar informações internas com mais facilidade, criando agentes de IA personalizados que acessam e compreendem dados de diversas fontes corporativas.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'O Gemini Enterprise foi desenvolvido principalmente para criar e implantar modelos personalizados de machine learning para análise preditiva.',
        isCorrect: false,
        wrongReason:
          'Criar modelos de ML personalizados do zero é papel da Vertex AI Platform; o Gemini Enterprise foca em agentes conectados aos dados corporativos.',
      },
    ],
    pedagogicalExplanation:
      'O Gemini Enterprise conecta agentes de IA personalizados às fontes corporativas distribuídas, permitindo que equipes pesquisem, sintetizem informações e automatizem tarefas com segurança.',
    hint: 'Relacione a necessidade de funcionários acessarem dados espalhados internamente com agentes personalizados.',
  },
  {
    id: 'q16',
    category: 'fundamentos',
    prompt: 'O que é aprendizado por reforço?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Aprendizado que usa dados rotulados com pares de saída corretos',
        isCorrect: false,
        wrongReason:
          'Essa é a definição exata de aprendizado supervisionado, onde cada exemplo de entrada vem acompanhado da resposta esperada.',
      },
      {
        id: 'b',
        text: 'Aprendizado com identificação de padrões em dados não rotulados',
        isCorrect: false,
        wrongReason:
          'Essa é a definição de aprendizado não supervisionado, como agrupamento (clustering) sem rótulos prévios.',
      },
      {
        id: 'c',
        text: 'Aprendizado com base em interação e feedback',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Aprendizado com treinamento utilizando grandes volumes de dados para gerar conteúdo',
        isCorrect: false,
        wrongReason:
          'Isso descreve o treinamento de modelos de IA generativa, não o mecanismo de recompensas e penalidades do aprendizado por reforço.',
      },
    ],
    pedagogicalExplanation:
      'No aprendizado por reforço, um agente aprende interagindo com um ambiente e recebendo feedback contínuo na forma de recompensas ou penalidades por suas escolhas.',
    hint: 'Pense em tentativa, erro, recompensa e penalidade.',
  },
  {
    id: 'q17',
    category: 'fundamentos',
    prompt:
      'Uma empresa está desenvolvendo um sistema para categorizar automaticamente os e-mails de suporte ao cliente. A empresa tem milhares de e-mails antigos, e cada e-mail foi revisado manualmente e categorizado como "Consulta de cobrança", "Suporte técnico" ou "Solicitação de recurso". Que tipo de dados são esses?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Dados não rotulados',
        isCorrect: false,
        wrongReason:
          'Dados não rotulados são informações sem etiquetas ou classificações atribuídas. Como cada e-mail já foi revisado e categorizado manualmente, eles possuem rótulos.',
      },
      {
        id: 'b',
        text: 'Dados rotulados',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Dados estruturados',
        isCorrect: false,
        wrongReason:
          'Dados estruturados são organizados estritamente em tabelas com linhas e colunas fixas. O corpo textual livre dos e-mails é não estruturado; o que define o par e-mail + categoria aqui é o rótulo.',
      },
      {
        id: 'd',
        text: 'Dados brutos',
        isCorrect: false,
        wrongReason:
          'Os e-mails originais eram dados brutos antes da triagem, mas a revisão manual e atribuição de categorias adicionou processamento e significado.',
      },
    ],
    pedagogicalExplanation:
      'Quando cada entrada (e-mail) recebe uma saída correspondente atribuída ("Suporte técnico", etc.), formam-se pares entrada-saída chamados dados rotulados — a base do aprendizado supervisionado.',
    hint: 'Cada e-mail recebeu manualmente uma categoria ("etiqueta") que indica a resposta correta.',
  },
  {
    id: 'q18',
    category: 'fundamentos',
    prompt: 'Qual é a definição de um modelo de IA generativa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Um dispositivo físico que abriga os componentes de hardware de um sistema de IA generativa.',
        isCorrect: false,
        wrongReason:
          'Um modelo de IA é software/matemática (pesos e algoritmos), nunca um dispositivo físico ou gabinete de hardware.',
      },
      {
        id: 'b',
        text: 'Um algoritmo complexo treinado com grandes quantidades de dados para aprender padrões e relações',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Uma interface do usuário para interagir com um sistema de IA generativa',
        isCorrect: false,
        wrongReason:
          'Uma interface (como uma janela de chat) é apenas o meio pelo qual o humano conversa com o modelo; o modelo em si é o algoritmo treinado por trás dela.',
      },
      {
        id: 'd',
        text: 'Um conjunto de regras e diretrizes que regem o desenvolvimento e o uso responsáveis da IA generativa.',
        isCorrect: false,
        wrongReason:
          'Regras e diretrizes compõem políticas de governança e IA responsável, não a arquitetura matemática do modelo.',
      },
    ],
    pedagogicalExplanation:
      'Um modelo de IA generativa é um algoritmo complexo treinado em grandes volumes de dados para capturar padrões estatísticos e gerar novos conteúdos (texto, imagem, áudio, código) coerentes com esses padrões.',
    hint: 'Não confunda o modelo (o algoritmo treinado) com a interface de chat ou com o hardware.',
  },
  {
    id: 'q19',
    category: 'agentes',
    prompt:
      'Uma empresa de videogames criou um jogo de realidade virtual com personagens que podem interagir com os usuários de uma forma mais natural e intuitiva usando gestos e expressões faciais. Que tipo de agente é esse?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Agente de criação',
        isCorrect: false,
        wrongReason:
          'Embora existam agentes criativos para gerar ativos de jogos, a função central descrita aqui é a interação e diálogo natural com o jogador.',
      },
      {
        id: 'b',
        text: 'Agente de fluxo de trabalho',
        isCorrect: false,
        wrongReason:
          'Agentes de fluxo de trabalho automatizam tarefas e processos de negócio em bastidores, não diálogos naturais com usuários.',
      },
      {
        id: 'c',
        text: 'Agente de assistente virtual',
        isCorrect: false,
        wrongReason:
          'Assistentes virtuais concentram-se em suporte e entrega de informações utilitárias, não na interação comunicativa natural por gestos e expressões.',
      },
      {
        id: 'd',
        text: 'Agente de conversação',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'Agentes de conversação são projetados para compreender intenções e responder de forma natural e contextualizada — inclusive combinando fala, gestos e expressões em experiências interativas.',
    hint: 'Qual tipo de agente é especializado em manter uma comunicação natural e responsiva com pessoas?',
  },
  {
    id: 'q20',
    category: 'agentes',
    prompt:
      'Uma empresa de software tem desenvolvedores que precisam escrever, revisar, depurar e gerar código utilizando descrições em linguagem natural usando IA generativa. Que tipo de agente é esse?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Agente de análise de dados',
        isCorrect: false,
        wrongReason:
          'Um agente de análise de dados foca em consultar bancos, cruzar métricas e extrair insights numéricos, não em depurar ou gerar código-fonte.',
      },
      {
        id: 'b',
        text: 'Agente de fluxo de trabalho',
        isCorrect: false,
        wrongReason:
          'Agentes de fluxo de trabalho orquestram automações empresariais entre sistemas, não oferecendo assistência direta de programação.',
      },
      {
        id: 'c',
        text: 'Agente de dados',
        isCorrect: false,
        wrongReason:
          'Agentes de dados trabalham sobre conjuntos de dados corporativos para identificar tendências, não sobre código-fonte.',
      },
      {
        id: 'd',
        text: 'Agente de código',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'Agentes de código auxiliam desenvolvedores em todo o ciclo de programação: escrever funções, revisar pull requests, depurar erros e explicar trechos a partir de linguagem natural.',
    hint: 'Observe as quatro ações do enunciado: escrever, revisar, depurar e gerar código.',
  },
  {
    id: 'q21',
    category: 'modelos',
    prompt:
      'Um pesquisador científico quer usar o Veo para visualizar fluxos de dados e variáveis em um painel de controle em tempo real. Por que o Veo não seria indicado para essa tarefa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'O Veo gera vídeos utilizando entradas estáticas, como texto ou imagens, e não processa nem visualiza dados em tempo real de forma dinâmica.',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'O Veo pode não ter os estilos específicos de visualização científica necessários para uma representação precisa dos dados.',
        isCorrect: false,
        wrongReason:
          'Mesmo que estilos gráficos importem, a limitação fundamental não é estética, e sim arquitetural: o Veo não processa fluxos dinâmicos de telemetria em tempo real.',
      },
      {
        id: 'c',
        text: 'O uso do Veo neste cenário exigiria muitos recursos computacionais.',
        isCorrect: false,
        wrongReason:
          'A questão central não é custo de computação, mas sim a incompatibilidade funcional entre um gerador de vídeo e um painel analítico em tempo real.',
      },
      {
        id: 'd',
        text: 'O Veo foi desenvolvido para criar vídeos de curta duração, não para longas exibições de dados em tempo real de forma dinâmica.',
        isCorrect: false,
        wrongReason:
          'O gargalo crítico não é a duração do clipe gerado, e sim o fato de o Veo não ingerir nem renderizar variáveis dinâmicas ao vivo.',
      },
    ],
    pedagogicalExplanation:
      'O Veo é um modelo generativo de vídeo baseado em prompts estáticos (texto/imagem). Para dashboards científicos ao vivo, são necessárias ferramentas de visualização e streaming de dados.',
    hint: 'Compare a natureza de um gerador de vídeo por prompt com um painel de telemetria ao vivo.',
  },
  {
    id: 'q22',
    category: 'modelos',
    prompt:
      'Uma empresa tem um site que vende capas de smartphone personalizadas. Como o Imagen seria melhor aproveitado nesse cenário?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Gerando imagens realistas de capas de smartphone em dispositivos utilizando descrições textuais dos modelos',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'Analisando o feedback dos clientes e identificando as tendências mais populares em modelo de capas de smartphone',
        isCorrect: false,
        wrongReason:
          'Análise de texto e sentimento em avaliações é tarefa para modelos de linguagem como o Gemini, não para o Imagen.',
      },
      {
        id: 'c',
        text: 'Prevendo a demanda por diferentes modelos de capas de smartphone com base em dados de vendas',
        isCorrect: false,
        wrongReason:
          'Previsão de demanda com séries históricas de vendas usa modelos preditivos/tabulares tradicionais de ML, não um modelo de difusão visual.',
      },
      {
        id: 'd',
        text: 'Transcrevendo o feedback de áudio dos clientes sobre protótipos de modelos de capas de smartphone',
        isCorrect: false,
        wrongReason:
          'Transcrição de fala em texto é feita por modelos de áudio/voz como o Chirp, não pelo Imagen.',
      },
    ],
    pedagogicalExplanation:
      'O Imagen transforma descrições textuais em imagens fotorrealistas de alta qualidade, permitindo visualizar protótipos e capas personalizadas em vitrines de e-commerce sem fotografia manual.',
    hint: 'Lembre-se da especialidade exclusiva do Imagen: texto → imagem.',
  },
  {
    id: 'q23',
    category: 'cloud_mlops',
    prompt:
      'Uma empresa precisa de funcionários com muita experiência em machine learning e inteligência artificial. Como o Google Cloud democratiza a IA?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Oferecendo acesso exclusivo aos modelos de IA mais avançados a clientes com alto poder aquisitivo',
        isCorrect: false,
        wrongReason:
          'Restringir acesso apenas a grandes orçamentos é o oposto de democratizar a tecnologia.',
      },
      {
        id: 'b',
        text: 'Fornecendo soluções de IA totalmente automatizadas que não exigem intervenção técnica do usuário',
        isCorrect: false,
        wrongReason:
          'O Google Cloud oferece diferentes níveis de abstração (sem código, pouco código e código completo), mas a intervenção e o julgamento humano continuam essenciais.',
      },
      {
        id: 'c',
        text: 'Fornecendo uma plataforma de IA abrangente que inclui ferramentas com pouco código/sem código, modelos pré-treinados e APIs fáceis de usar',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Oferecendo desenvolvimento e implementação sem custo financeiro de soluções de IA personalizadas para todas as empresas',
        isCorrect: false,
        wrongReason:
          'Democratizar significa reduzir barreiras técnicas de entrada com ferramentas acessíveis, não prometer desenvolvimento gratuito ilimitado.',
      },
    ],
    pedagogicalExplanation:
      'Ao oferecer AutoML (sem código/pouco código), modelos pré-treinados no Model Garden e APIs prontas, o Google Cloud permite que profissionais sem doutorado em ML construam soluções de IA.',
    hint: 'Como permitir que equipes com diferentes níveis de experiência técnica criem soluções com IA?',
  },
  {
    id: 'q24',
    category: 'prompts_workspace',
    prompt:
      'Uma equipe de marketing está discutindo ideias criativas para uma nova campanha nas redes sociais e quer gerar rapidamente vários slogans e rascunhos de posts para testar opções de mensagens. Eles precisam de uma ferramenta pré-criada no Google Cloud, sem necessidade de configuração adicional, para criação e experimentação rápidas. O que deve ser feito?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Usar o Gemini Notebook para fazer upload de campanhas anteriores com bons resultados e analisar os principais elementos',
        isCorrect: false,
        wrongReason:
          'O Gemini Notebook é focado em analisar documentos carregados e extrair sínteses baseadas em fontes, não em brainstorming aberto e rápido de slogans.',
      },
      {
        id: 'b',
        text: 'Usar o Gemini para Google Workspace no Google Slides para criar uma apresentação que descreva a estratégia da campanha',
        isCorrect: false,
        wrongReason:
          'O Slides ajuda a estruturar e apresentar a estratégia depois, mas não é o espaço mais ágil para iterar dezenas de slogans e rascunhos iniciais.',
      },
      {
        id: 'c',
        text: 'Usar o app do Gemini para criar slogans e rascunhos de posts para redes sociais que estejam alinhados com os objetivos da campanha e o público-alvo',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Criar um Gem personalizado no Gemini Advanced com diretrizes de marca específicas e perfis de público-alvo',
        isCorrect: false,
        wrongReason:
          'Um Gem personalizado exige configuração prévia e é ótimo para consistência recorrente, mas o cenário pede experimentação imediata sem configuração adicional.',
      },
    ],
    pedagogicalExplanation:
      'O App do Gemini oferece interação imediata baseada em comandos, sem configuração prévia — perfeito para sessões rápidas de ideação de slogans e variações de copy.',
    hint: 'Atenção ao requisito: "sem necessidade de configuração adicional, para criação e experimentação rápidas".',
  },
  {
    id: 'q25',
    category: 'fundamentos',
    prompt:
      'Um CEO está hesitante em investir em IA generativa porque acredita que ela é apenas uma tecnologia para criar chatbots. Qual das seguintes afirmações mostra da MELHOR forma como a IA generativa pode oferecer muito mais à empresa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Dar respostas genéricas a todas as perguntas dos clientes, independentemente do problema específico.',
        isCorrect: false,
        wrongReason:
          'Além de ainda descrever um chatbot, respostas genéricas reduzem a qualidade do atendimento em vez de demonstrar o valor amplo da IA generativa.',
      },
      {
        id: 'b',
        text: 'Agendar reuniões e gerenciar agendas para ajudar os funcionários a melhorar a gestão do tempo.',
        isCorrect: false,
        wrongReason:
          'Automação simples de agenda é um recurso tradicional de software/assistente e não evidencia o poder criativo e multimodal da IA generativa.',
      },
      {
        id: 'c',
        text: 'Criar imagens fotorrealistas de novos protótipos de produtos com base em descrições de texto.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Contar o número de visitantes do site e os locais deles.',
        isCorrect: false,
        wrongReason:
          'Contar acessos e geolocalização é tarefa de web analytics tradicional, não de IA generativa.',
      },
    ],
    pedagogicalExplanation:
      'A IA generativa vai muito além de chatbots de texto: ela cria protótipos visuais, código, áudio, vídeo e documentos inéditos a partir de descrições simples.',
    hint: 'Qual opção mostra criação de conteúdo inédito fora do formato de chat?',
  },
  {
    id: 'q26',
    category: 'fundamentos',
    prompt: 'Qual das opções a seguir descreve um aplicativo de IA generativa multimodal?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Usar o Imagen para criar uma imagem para um site.',
        isCorrect: false,
        wrongReason:
          'Aqui há foco em gerar um único formato de saída visual a partir de texto, não em combinar múltiplas modalidades complexas de entrada para raciocínio integrado.',
      },
      {
        id: 'b',
        text: 'Usar a IA generativa para analisar o sentimento do cliente em depoimentos em vídeo e dados de pesquisas.',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Usar o Gemini no Gmail para escrever um e-mail.',
        isCorrect: false,
        wrongReason:
          'Escrever um e-mail a partir de instruções textuais envolve apenas uma modalidade: texto.',
      },
      {
        id: 'd',
        text: 'Usar o Gemini Notebook para resumir um relatório financeiro.',
        isCorrect: false,
        wrongReason:
          'Resumir um relatório textual é uma tarefa unimodal centrada em texto.',
      },
    ],
    pedagogicalExplanation:
      'Aplicativos multimodais processam e combinam diferentes tipos de mídia ao mesmo tempo — neste caso, vídeo (imagem + áudio) junto com dados textuais de pesquisas para extrair sentimento.',
    hint: '"Multimodal" significa trabalhar com múltiplos formatos de mídia simultaneamente (ex.: vídeo + áudio + texto).',
  },
  {
    id: 'q27',
    category: 'fundamentos',
    prompt: 'Qual das opções a seguir MELHOR define a IA generativa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Um aplicativo específico, como um chatbot, que utiliza tecnologia de IA.',
        isCorrect: false,
        wrongReason:
          'Um chatbot é apenas um exemplo de aplicativo que pode usar IA, não a definição do campo da IA generativa.',
      },
      {
        id: 'b',
        text: 'Um tipo de inteligência artificial que analisa dados para identificar padrões e fazer previsões.',
        isCorrect: false,
        wrongReason:
          'Isso descreve a IA preditiva ou machine learning tradicional (classificação/regressão), não a geração de conteúdo novo.',
      },
      {
        id: 'c',
        text: 'Um tipo de inteligência artificial capaz de criar conteúdo novo, incluindo imagens, textos e músicas.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Um tipo de inteligência artificial que se concentra em automatizar tarefas repetitivas e melhorar a eficiência.',
        isCorrect: false,
        wrongReason:
          'Automação de tarefas repetitivas é um benefício amplo de RPA e automação, mas não define o caráter criador da IA generativa.',
      },
    ],
    pedagogicalExplanation:
      'Enquanto a IA tradicional analisa e prevê com base em dados existentes, a IA generativa vai além e produz conteúdo original — como texto, imagens, código, áudio e vídeo.',
    hint: 'A própria palavra "generativa" vem de gerar/criar algo novo.',
  },
  {
    id: 'q28',
    category: 'modelos',
    prompt: 'Qual das seguintes afirmações descreve o Gemini? Selecione duas opções.',
    requiredSelections: 2,
    options: [
      {
        id: 'a',
        text: 'O Gemini é um modelo de IA generativa (ou família de modelos) desenvolvido pelo Google.',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'O Gemini é um chatbot que pode responder a perguntas e gerar conteúdo criativo.',
        isCorrect: false,
        wrongReason:
          'Reduzir o Gemini apenas a "um chatbot" é incompleto: ele é uma família de modelos multimodais e um assistente abrangente integrado a diversos produtos.',
      },
      {
        id: 'c',
        text: 'O Gemini é um tipo de IA generativa desenvolvida especificamente para gerar imagens.',
        isCorrect: false,
        wrongReason:
          'O modelo do Google especializado especificamente em gerar imagens é o Imagen, não o Gemini.',
      },
      {
        id: 'd',
        text: 'O Gemini é um tipo de inteligência artificial que pode criar conteúdo novo, incluindo texto, imagens, música e até código.',
        isCorrect: false,
        wrongReason:
          'Essa frase define a IA generativa como categoria geral, mas não descreve especificamente o papel do Gemini no ecossistema do Google.',
      },
      {
        id: 'e',
        text: 'O Gemini é um assistente de IA que ajuda a turbinar sua criatividade e eficiência.',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'O Gemini representa tanto a família de modelos multimodais de IA generativa do Google quanto o assistente de IA projetado para potencializar criatividade e produtividade.',
    hint: 'Selecione as duas opções que identificam o Gemini como família de modelos do Google e como assistente de criatividade/eficiência.',
  },
  {
    id: 'q29',
    category: 'prompts_workspace',
    prompt: 'Como os modelos de fundação e a engenharia de comandos trabalham juntos para criar valor na IA generativa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Os modelos de fundação garantem o uso ético da IA generativa, enquanto a engenharia de comandos se concentra em melhorar a qualidade e a criatividade das saídas.',
        isCorrect: false,
        wrongReason:
          'Modelos de fundação não garantem uso ético sozinhos — isso depende de governança, filtros, políticas de IA responsável e auditorias.',
      },
      {
        id: 'b',
        text: 'A engenharia de comandos treina modelos de fundação em tarefas específicas, permitindo que eles gerem insights e conteúdo altamente especializados.',
        isCorrect: false,
        wrongReason:
          'Engenharia de comandos não altera pesos nem treina o modelo; ela apenas orienta o modelo já treinado por meio das instruções de entrada.',
      },
      {
        id: 'c',
        text: 'Os modelos de fundação oferecem uma vasta base de conhecimento, e a engenharia de comandos orienta o modelo a usar esse conhecimento nas respostas.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Os modelos de fundação fornecem a capacidade de computação para a IA generativa, enquanto a engenharia de comandos direciona essa capacidade para concluir tarefas específicas.',
        isCorrect: false,
        wrongReason:
          'Capacidade de computação vem do hardware (GPUs/TPUs), não do modelo de fundação em si.',
      },
    ],
    pedagogicalExplanation:
      'Treinados em imensos volumes de texto e código, os modelos de fundação carregam amplo conhecimento geral; a engenharia de comandos formula instruções precisas para direcionar esse conhecimento à saída desejada.',
    hint: 'O modelo guarda o conhecimento aprendido; o prompt funciona como o direcionamento ou pedido.',
  },
  {
    id: 'q30',
    category: 'modelos',
    prompt: 'Qual das opções a seguir melhor define um modelo de fundação?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Infraestrutura de hardware usada para treinar e implantar modelos de IA.',
        isCorrect: false,
        wrongReason:
          'Hardware (servidores, GPUs, TPUs) é a infraestrutura física onde o modelo roda, não o modelo em si.',
      },
      {
        id: 'b',
        text: 'Algoritmos tradicionais de machine learning que dependem de regras explicitamente definidas.',
        isCorrect: false,
        wrongReason:
          'Sistemas baseados em regras explícitas são programação tradicional, não modelos de fundação treinados em grandes volumes de dados.',
      },
      {
        id: 'c',
        text: 'Modelos de IA pequenos e muito especializados treinados em conjuntos de dados restritos para realizar tarefas específicas.',
        isCorrect: false,
        wrongReason:
          'Essa descrição corresponde a modelos tradicionais de tarefa única, exatamente o oposto de modelos de fundação amplos.',
      },
      {
        id: 'd',
        text: 'Modelos de IA grandes treinados com uma grande quantidade de dados, capazes de se adaptar a diversas tarefas.',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'Modelos de fundação (como os LLMs) são grandes redes treinadas em dados massivos e variados, servindo de base adaptável para múltiplas aplicações.',
    hint: 'Eles se chamam "de fundação" justamente porque servem de base ampla para muitas tarefas diferentes.',
  },
  {
    id: 'q31',
    category: 'prompts_workspace',
    prompt: 'Qual é a finalidade de um comando no contexto dos modelos de fundação?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Treinar o modelo com dados novos.',
        isCorrect: false,
        wrongReason:
          'Um comando (prompt) atua na fase de inferência (uso), não no retreinamento dos parâmetros do modelo.',
      },
      {
        id: 'b',
        text: 'Fornecer entrada ao modelo e acionar uma saída.',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Avaliar o desempenho do modelo.',
        isCorrect: false,
        wrongReason:
          'Avaliar desempenho é papel de benchmarks, métricas e testes de avaliação, não a definição funcional de um comando.',
      },
      {
        id: 'd',
        text: 'Ajustar o modelo para uma tarefa específica.',
        isCorrect: false,
        wrongReason:
          'Ajustar (fine-tuning) modifica o modelo com exemplos de treino; o comando apenas solicita uma resposta no momento da execução.',
      },
    ],
    pedagogicalExplanation:
      'Um comando (prompt) é a instrução ou pergunta enviada como entrada ao modelo de fundação para que ele processe o contexto e gere a saída correspondente.',
    hint: 'Pense no fluxo básico de interação: entrada do usuário → resposta do modelo.',
  },
  {
    id: 'q32',
    category: 'modelos',
    prompt: 'Qual é a principal diferença entre modelos de fundação e modelos de IA tradicionais?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Os modelos de fundação são treinados com dados específicos para uma única tarefa, enquanto os modelos tradicionais são treinados com dados diversos para várias tarefas.',
        isCorrect: false,
        wrongReason:
          'Os papéis estão invertidos nesta alternativa: são os modelos tradicionais que são treinados para uma única tarefa específica.',
      },
      {
        id: 'b',
        text: 'Os modelos de fundação são treinados apenas com dados de texto, enquanto os modelos tradicionais usam imagens e código.',
        isCorrect: false,
        wrongReason:
          'Modelos de fundação modernos são frequentemente multimodais, treinados com texto, código, imagens, áudio e vídeo.',
      },
      {
        id: 'c',
        text: 'Os modelos de fundação são treinados com grandes quantidades de dados diversos para várias tarefas, enquanto os modelos tradicionais são treinados com dados específicos para uma única tarefa.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Os modelos de fundação não podem ser adaptados a novas tarefas, mas os modelos tradicionais podem.',
        isCorrect: false,
        wrongReason:
          'É justamente o contrário: a adaptabilidade a novas tarefas via prompts ou ajustes é a marca registrada dos modelos de fundação.',
      },
    ],
    pedagogicalExplanation:
      'Modelos tradicionais exigem datasets específicos para resolver um único problema (ex.: prever churn). Modelos de fundação aprendem representações amplas com dados diversos para atuar em muitas tarefas.',
    hint: 'Compare generalização ampla (fundação) vs. especialização estreita (tradicional).',
  },
  {
    id: 'q33',
    category: 'modelos',
    prompt: 'Qual das opções a seguir NÃO é um atributo importante dos modelos de fundação?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Especializados em tarefas específicas.',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'Adaptáveis a novos domínios e tarefas.',
        isCorrect: false,
        wrongReason:
          'A adaptabilidade a novos domínios É uma das principais características dos modelos de fundação — lembre-se que a pergunta pede o que NÃO é um atributo.',
      },
      {
        id: 'c',
        text: 'Treinados com dados diversos.',
        isCorrect: false,
        wrongReason:
          'O treinamento em dados diversos É um atributo central dos modelos de fundação.',
      },
      {
        id: 'd',
        text: 'Flexíveis para oferecer suporte a vários casos de uso.',
        isCorrect: false,
        wrongReason:
          'A flexibilidade para múltiplos casos de uso É exatamente o motivo de modelos de fundação serem tão valiosos.',
      },
    ],
    pedagogicalExplanation:
      'Modelos de fundação são projetados para serem gerais e versáteis. Ser restrito e especializado em uma única tarefa é característica dos modelos tradicionais, não dos modelos de fundação.',
    hint: 'Leia com atenção a palavra NÃO no enunciado.',
  },
  {
    id: 'q34',
    category: 'cloud_mlops',
    prompt: 'Por que é importante que gerentes de nível médio e colaboradores individuais participem da adoção da IA generativa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Eles devem evitar qualquer envolvimento em experimentos de IA generativa.',
        isCorrect: false,
        wrongReason:
          'Excluir quem executa o trabalho diário impede a descoberta dos casos de uso mais úteis e trava a adoção.',
      },
      {
        id: 'b',
        text: 'A proximidade com os fluxos de trabalho permite que eles identifiquem soluções de IA generativa impactantes.',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Eles têm um entendimento limitado das operações diárias e das necessidades dos usuários.',
        isCorrect: false,
        wrongReason:
          'Na verdade, gerentes de nível médio e colaboradores individuais são justamente quem melhor conhece os gargalos reais da operação diária.',
      },
      {
        id: 'd',
        text: 'O foco deve ser apenas nos detalhes técnicos da implementação.',
        isCorrect: false,
        wrongReason:
          'Adoção bem-sucedida depende de resolver dores reais de negócio e fluxo de trabalho, não apenas de detalhes técnicos isolados.',
      },
    ],
    pedagogicalExplanation:
      'Quem trabalha diretamente com processos e clientes enxerga com clareza onde a IA generativa elimina atritos e gera valor real no dia a dia.',
    hint: 'Quem conhece melhor os gargalos práticos de cada processo da empresa?',
  },
  {
    id: 'q35',
    category: 'cloud_mlops',
    prompt: 'Qual é a abordagem recomendada para as empresas implementarem a IA generativa de forma eficaz?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Adotar as últimas tendências de IA generativa.',
        isCorrect: false,
        wrongReason:
          'Seguir tendências sem estratégia nem alinhamento organizacional gera iniciativas desconexas e sem retorno.',
      },
      {
        id: 'b',
        text: 'Focar em uma abordagem de baixo para cima sem um plano geral.',
        isCorrect: false,
        wrongReason:
          'Experimentos isolados sem visão estratégica da liderança resultam em fragmentação e falta de governança.',
      },
      {
        id: 'c',
        text: 'Concentrar-se em uma estratégia de cima para baixo impulsionada pelos executivos.',
        isCorrect: false,
        wrongReason:
          'Uma diretriz puramente top-down perde a criatividade prática e o conhecimento operacional das equipes de linha de frente.',
      },
      {
        id: 'd',
        text: 'Combinar uma visão estratégica de cima para baixo com a contribuição das equipes de baixo para cima.',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'A abordagem multidirecional une patrocínio, governança e metas estratégicas da liderança (cima para baixo) com ideias práticas e experimentação das equipes (baixo para cima).',
    hint: 'Nem só executivos isolados, nem só experimentos soltos: o equilíbrio entre os dois níveis.',
  },
  {
    id: 'q36',
    category: 'cloud_mlops',
    prompt: 'Qual é a principal vantagem de usar o ecossistema de IA generativa do Google Cloud para empresas?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Elimina a necessidade das empresas de cultivar conhecimento e experimentação internos de IA generativa em toda a organização.',
        isCorrect: false,
        wrongReason:
          'Nenhuma plataforma substitui a cultura interna de aprendizado e experimentação das equipes sobre seus próprios problemas.',
      },
      {
        id: 'b',
        text: 'Ele força todas as empresas a se tornarem empresas que priorizam a IA.',
        isCorrect: false,
        wrongReason:
          'O ecossistema oferece flexibilidade conforme o ritmo e os objetivos da empresa, sem impor um modelo único.',
      },
      {
        id: 'c',
        text: 'Ele garante às empresas que elas terão sucesso imediato e generalizado em todas as iniciativas de IA generativa.',
        isCorrect: false,
        wrongReason:
          'Resultados dependem de planejamento, dados e iteração; nenhuma plataforma garante sucesso automático em todo projeto.',
      },
      {
        id: 'd',
        text: 'Permite que as empresas aproveitem os avanços de IA do Google sem começar do zero.',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'O ecossistema do Google Cloud disponibiliza modelos, frameworks e infraestrutura de ponta prontos para uso, acelerando entregas sem que a empresa precise construir tudo do zero.',
    hint: 'Pense em velocidade de implementação reutilizando modelos e ferramentas já maduros.',
  },
  {
    id: 'q37',
    category: 'cloud_mlops',
    prompt: 'Qual das opções a seguir é um benefício do uso do Google Cloud para o desenvolvimento de IA generativa?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Ele se concentra principalmente em ferramentas individuais de desenvolvedor sem recursos robustos de governança ou escalonabilidade.',
        isCorrect: false,
        wrongReason:
          'Ao contrário, o Google Cloud prioriza governança, controle de acesso e escala corporativa em todo o ciclo de vida.',
      },
      {
        id: 'b',
        text: 'Oferece um conjunto limitado de modelos de IA pré-treinados para casos de uso específicos do setor.',
        isCorrect: false,
        wrongReason:
          'Pelo Model Garden, o Google Cloud oferece uma ampla variedade de modelos próprios, abertos e de parceiros.',
      },
      {
        id: 'c',
        text: 'Exige grandes investimentos prévios em hardware para executar cargas de trabalho complexas de IA.',
        isCorrect: false,
        wrongReason:
          'Na nuvem, a empresa consome recursos sob demanda sem precisar comprar infraestrutura física antecipadamente.',
      },
      {
        id: 'd',
        text: 'Ele oferece serviços abrangentes, incluindo infraestrutura escalonável, governança e segurança de nível empresarial.',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'A plataforma cobre todo o ciclo de vida da IA — da ingestão de dados ao monitoramento em produção — apoiada por infraestrutura escalável, governança e segurança corporativa.',
    hint: 'Considere os requisitos de uma empresa real: escala, governança e segurança ponta a ponta.',
  },
  {
    id: 'q38',
    category: 'fundamentos',
    prompt: 'Qual é o objetivo principal da etapa de ingestão e preparação de dados no fluxo de trabalho de ML?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Monitorar o desempenho do modelo.',
        isCorrect: false,
        wrongReason:
          'O monitoramento ocorre na etapa final (gerenciamento), após o modelo já ter sido treinado e implantado.',
      },
      {
        id: 'b',
        text: 'Coletar, limpar e transformar dados brutos.',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Treinar modelos de machine learning.',
        isCorrect: false,
        wrongReason:
          'O treinamento vem somente depois que os dados já foram coletados, limpos e preparados.',
      },
      {
        id: 'd',
        text: 'Implantar modelos treinados.',
        isCorrect: false,
        wrongReason:
          'A implantação coloca o modelo já treinado em produção para atender requisições.',
      },
    ],
    pedagogicalExplanation:
      'A primeira fase do ciclo de ML garante a qualidade da matéria-prima: coletar fontes variadas, corrigir inconsistências e transformar dados brutos em formatos utilizáveis para treinamento.',
    hint: 'Antes de treinar qualquer modelo, o que precisa ser feito com os dados brutos?',
  },
  {
    id: 'q39',
    category: 'fundamentos',
    prompt: 'Organize as etapas do ciclo de vida do ML na ordem correta.',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Treinamento de modelo > ingestão e preparação de dados > implantação de modelo > gerenciamento de modelo',
        isCorrect: false,
        wrongReason:
          'Não é possível treinar um modelo antes de ingerir e preparar os dados que alimentam o aprendizado.',
      },
      {
        id: 'b',
        text: 'Ingestão e preparação de dados > treinamento de modelo > gerenciamento de modelo > implantação de modelo',
        isCorrect: false,
        wrongReason:
          'O modelo precisa primeiro ser implantado em produção para então ser gerenciado e monitorado continuamente.',
      },
      {
        id: 'c',
        text: 'Treinamento de modelo > implantação de modelo > gerenciamento de modelo > ingestão e preparação de dados',
        isCorrect: false,
        wrongReason:
          'A ingestão e preparação de dados inicia o ciclo de vida, não o encerra.',
      },
      {
        id: 'd',
        text: 'Ingestão e preparação de dados > treinamento de modelo > implantação de modelo > gerenciamento de modelo',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'A sequência lógica do ciclo de ML parte da preparação dos dados, segue para o treinamento do algoritmo, passa pela implantação em produção e continua com o gerenciamento/monitoramento.',
    hint: 'Pense na ordem cronológica natural: primeiro os dados, depois o treino, depois colocar no ar e por fim manter.',
  },
  {
    id: 'q40',
    category: 'fundamentos',
    prompt: 'Qual é a principal forma de aprendizado dos agentes no aprendizado por reforço?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Observar e imitar demonstrações de especialistas.',
        isCorrect: false,
        wrongReason:
          'Imitar demonstrações refere-se a aprendizado por imitação, não à exploração autônoma guiada por recompensas.',
      },
      {
        id: 'b',
        text: 'Analisar grandes conjuntos de dados de exemplos rotulados.',
        isCorrect: false,
        wrongReason:
          'Analisar exemplos rotulados caracteriza o aprendizado supervisionado.',
      },
      {
        id: 'c',
        text: 'Interagir com o ambiente e receber feedback.',
        isCorrect: true,
      },
      {
        id: 'd',
        text: 'Serem programados explicitamente com as ações corretas.',
        isCorrect: false,
        wrongReason:
          'Se as ações fossem programadas manualmente uma a uma, não haveria aprendizado de máquina.',
      },
    ],
    pedagogicalExplanation:
      'Agentes de aprendizado por reforço exploram o ambiente, executam ações, recebem recompensas ou penalidades como feedback e refinam sua política de decisão.',
    hint: 'Como um agente descobre o melhor caminho sem receber respostas prontas?',
  },
  {
    id: 'q41',
    category: 'fundamentos',
    prompt: 'O que é um "modelo" no contexto do machine learning?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Um tipo de hardware de computador.',
        isCorrect: false,
        wrongReason:
          'Hardware é a infraestrutura física (CPU, GPU, TPU), não o modelo matemático aprendido.',
      },
      {
        id: 'b',
        text: 'Uma estrutura matemática complexa que processa entradas para gerar saídas.',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Uma representação visual dos dados.',
        isCorrect: false,
        wrongReason:
          'Representações visuais são gráficos ou dashboards analíticos, não o mecanismo que faz inferências.',
      },
      {
        id: 'd',
        text: 'Um conjunto de regras predefinidas para tomada de decisões.',
        isCorrect: false,
        wrongReason:
          'Regras fixas escritas manualmente pertencem à programação clássica; modelos de ML aprendem padrões diretamente a partir dos dados.',
      },
    ],
    pedagogicalExplanation:
      'Em machine learning, um modelo é a estrutura matemática treinada que reconhece padrões nos dados de entrada para produzir previsões ou gerar novas saídas.',
    hint: 'É o mecanismo matemático resultante do treinamento com dados.',
  },
  {
    id: 'q42',
    category: 'fundamentos',
    prompt: 'Como a consistência afeta o treinamento de modelos de IA?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Formatos e rotulagens inconsistentes podem confundir o modelo e prejudicar o aprendizado.',
        isCorrect: true,
      },
      {
        id: 'b',
        text: 'Garante que os dados sejam relevantes para a tarefa.',
        isCorrect: false,
        wrongReason:
          'Consistência diz respeito à padronização de formatos e rótulos; relevância depende de escolher fontes alinhadas ao problema.',
      },
      {
        id: 'c',
        text: 'Agiliza a recuperação de dados.',
        isCorrect: false,
        wrongReason:
          'Velocidade de recuperação está ligada à indexação e infraestrutura de armazenamento, não ao efeito pedagógico da consistência no treino.',
      },
      {
        id: 'd',
        text: 'Reduz a necessidade de armazenamento de dados.',
        isCorrect: false,
        wrongReason:
          'Padronizar rótulos e formatos melhora a qualidade do aprendizado, mas não reduz necessariamente o volume ocupado em disco.',
      },
    ],
    pedagogicalExplanation:
      'Se o mesmo conceito aparecer rotulado ou formatado de maneiras conflitantes no conjunto de treino, o modelo recebe sinais contraditórios e perde precisão.',
    hint: 'O que acontece quando um aluno estuda com anotações cheias de contradições e formatos diferentes?',
  },
  {
    id: 'q43',
    category: 'fundamentos',
    prompt: 'Qual das opções a seguir é um exemplo de dados não estruturados?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Uma tabela com nomes, salários e cargos de funcionários.',
        isCorrect: false,
        wrongReason:
          'Uma tabela com colunas e linhas bem definidas é o exemplo clássico de dados estruturados.',
      },
      {
        id: 'b',
        text: 'Uma coleção de avaliações de clientes na forma de parágrafos de texto livre.',
        isCorrect: true,
      },
      {
        id: 'c',
        text: 'Um banco de dados de IDs, preços e níveis de estoque de produtos.',
        isCorrect: false,
        wrongReason:
          'Bancos relacionais com campos tipados (ID, preço, quantidade) armazenam dados estruturados.',
      },
      {
        id: 'd',
        text: 'Uma planilha com nomes, endereços e histórico de compras de clientes.',
        isCorrect: false,
        wrongReason:
          'Planilhas organizadas em campos fixos por coluna também são dados estruturados.',
      },
    ],
    pedagogicalExplanation:
      'Dados não estruturados não seguem um esquema rígido de linhas e colunas — como textos livres, áudios, imagens e vídeos.',
    hint: 'Procure o formato que NÃO se encaixa em colunas fixas de tabela ou planilha.',
  },
  {
    id: 'q44',
    category: 'modelos',
    prompt: 'Qual tipo de modelo de fundação seria mais adequado para gerar imagens fotorrealistas a partir de descrições textuais?',
    requiredSelections: 1,
    options: [
      {
        id: 'a',
        text: 'Modelo multimodal',
        isCorrect: false,
        wrongReason:
          'Modelos multimodais compreendem múltiplos formatos combinados, mas a família especializada na síntese visual fotorrealista a partir de texto são os modelos de difusão.',
      },
      {
        id: 'b',
        text: 'Modelo de linguagem grande (LLM)',
        isCorrect: false,
        wrongReason:
          'LLMs são especializados em compreender e gerar linguagem e código, não pixels de imagens fotorrealistas.',
      },
      {
        id: 'c',
        text: 'Modelo de classificação',
        isCorrect: false,
        wrongReason:
          'Modelos de classificação atribuem categorias a entradas existentes; eles não geram novas imagens.',
      },
      {
        id: 'd',
        text: 'Modelo de difusão',
        isCorrect: true,
      },
    ],
    pedagogicalExplanation:
      'Modelos de difusão (como o Imagen) aprendem a transformar ruído gradualmente em imagens detalhadas e coerentes com base em descrições textuais.',
    hint: 'Qual arquitetura generativa cria imagens refinando ruído visual passo a passo?',
  },
];
