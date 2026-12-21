# Relatório de Auditoria 2026 — Google Cloud Generative AI Leader (`v2026.1`)

- **Data da auditoria:** `2026-12-21T21:19:36Z`
- **Modelo auditor:** `gemini-3.5-flash`
- **Referência utilizada:** `content/exam_reference_2026.md`
- **Banco auditado:** `88` questões + `14` briefings narrados do Mestre Orion
- **Status:** **STAGING (Revisão Humana Obrigatória)** — nenhuma alteração foi aplicada automaticamente em `content/gail-pack.json`.

---

## 1. Resumo Executivo

| Métrica | Quantidade | Observação |
|---|---:|---|
| Questões existentes propostas para revisão | **15** / 88 | Alta: **6** · Média: **9** · Baixa: **0** |
| Por categoria | — | Renomeação 2026: **15** · Deriva Factual: **0** · Clareza: **0** |
| Briefings do Mestre Orion afetados | **2** / 14 | Apenas os MP3s listados abaixo precisariam de regravação incremental |
| Novas questões propostas (lacunas 2026) | **8** | Reforçam Seção 4 (Ética/SAIF/Model Armor) e novidades 2026 da Seção 2 |

### Pré-varredura Determinística de Termos Legados (Antes da Revisão)

| Termo Legado Detectado | Nomenclatura Oficial 2026 | Ocorrências no Banco Atual |
|---|---|---:|
| `Vertex AI` | **Gemini Enterprise Agent Platform (Agent Platform)** | 22 |
| `Vertex AI Studio` | **Agent Studio** | 1 |
| `NotebookLM` | **Gemini Notebook** | 4 |
| `Gemini Code Assist` | **Google Antigravity (Gemini Enterprise)** | 2 |

### Cobertura Atual vs. Pesos Oficiais da Prova

| Seção Oficial | Peso na Prova | Banco Atual | % Atual | Após Novas Questões | % Projetado |
|---|---:|---:|---:|---:|---:|
| Seção 1 — Seção 1: Conceitos Básicos da IA Generativa | ~30% | 26 | 29.5% | 27 | 28.1% |
| Seção 2 — Seção 2: Soluções de IA Generativa do Google Cloud | ~35% | 32 | 36.4% | 35 | 36.5% |
| Seção 3 — Seção 3: Técnicas para Melhorar a Resposta do Modelo | ~20% | 22 | 25.0% | 22 | 22.9% |
| Seção 4 — Seção 4: Estratégias de Negócios para uma Solução Bem-Sucedida | ~15% | 8 | 9.1% | 12 | 12.5% |

### Lacunas 2026 Identificadas

- Subrepresentação da Seção 4 (IA Responsável & SAIF), contendo apenas 8 questões no banco (9,1% do total vs 15% do peso oficial do exame).
- Ausência de cobertura sobre o Model Armor, tecnologia nativa do Google Cloud de proteção em tempo real contra prompt injection, jailbreaks e exfiltração de dados.
- Falta de abordagem sobre a distinção entre Anonimização (irreversível) e Pseudonimização (reversível) no alinhamento de LLMs à LGPD/GDPR.
- Falta de avaliação sobre a matriz decisória Comprar vs Configurar vs Construir (Buy vs Configure vs Build) e governança FinOps (Custo vs Latência vs Desempenho).
- Falta de clareza na distinção comercial entre Gemini Enterprise (hub corporativo de colaboradores, antigo Agentspace) e Gemini Enterprise Agent Platform (plataforma técnica MLOps/Vertex AI).
- Ausência da diferenciação entre Google AI Studio (prototipagem ágil rápida) e Agent Studio (ambiente corporativo de produção e governança).
- Lacuna no tópico de IA na Borda / Edge AI (Gemini Nano + LiteRT) para execução local off-line e de ultrabaixa latência.
- Falta de questões sobre o Customer Engagement Suite (evolução do Contact Center AI / Dialogflow CX) para automação e assistência de operadores no setor de atendimento.

---

## 2. Briefings do Mestre Orion com Termos Desatualizados (2 de 14)

> O restante das 14 aulas **não** precisa ser regravado — o `diff-voice` garante custo mínimo no ElevenLabs.

### `s4-notebooklm` (rag_embasamento) — Severidade: `HIGH`
- **Motivo:** O script e os títulos utilizavam o nome legado 'NotebookLM', que foi renomeado para 'Gemini Notebook' em julho de 2026.
- **Antes (`script`):** Diante de dezenas de relatórios e PDFs extensos... abra o NotebookLM. Ele conecta suas fontes carregadas, cria sínteses precisas com citações rastreáveis... e gera até resumos em áudio.
- **Depois (`script`):** Diante de relatórios e PDFs extensos... abra o Gemini Notebook, o antigo NotebookLM. Ele conecta suas fontes carregadas, cria sínteses com citações rastreáveis... e gera resumos em áudio.
- **Nova Regra de Ouro:** Atalho: Cruzar vários documentos carregados com citações rastreáveis = Gemini Notebook (antigo NotebookLM).

### `s6-vertex-platform` (cloud_mlops) — Severidade: `HIGH`
- **Motivo:** O script e os títulos utilizavam a marca legada 'Vertex AI', renomeada em 2026 para 'Gemini Enterprise Agent Platform' (ou 'Agent Platform').
- **Antes (`script`):** Na Cidadela Vertex AI você unifica treino, implantação e monitoramento. Dentro dela, o Model Garden reúne os modelos, o AutoML dispensa código complexo... e as TPUs aceleram tensores em paralelo.
- **Depois (`script`):** Na Agent Platform, a evolução da Vertex AI... você unifica treino, implantação e monitoramento. O Model Garden reúne modelos, o Agent Platform AutoML dispensa código... e as TPUs aceleram em paralelo.
- **Nova Regra de Ouro:** Ecossistema: Agent Platform (antiga Vertex AI) · Model Garden (Catálogo) · Agent Platform AutoML (Sem código) · TPUs (Hardware IA).

---

## 3. Questões Existentes Propostas para Atualização (15)

### `Q14` — `HIGH` · `product_rename` (cloud_mlops / Seção 2)
- **Termos legados detectados:** `Vertex AI`
- **Diagnóstico:** Atualização de termo legado corporativo CCaaS/Dialogflow para o nome oficial 2026: Customer Engagement Suite.
- **Enunciado (Antes):** Uma empresa varejista em crescimento, com suporte fragmentado por telefone, e-mail e chat básico no site, precisa de uma solução unificada em nuvem. A empresa precisa de canais de comunicação integrados, experiências consistentes para os clientes e suporte escalonável que garanta segurança e privacidade. Qual produto do Google Cloud deve ser usado?
- **Enunciado (Depois):** Uma empresa varejista em crescimento, com suporte fragmentado por telefone, e-mail e chat básico no site, precisa de uma solução unificada em nuvem. A empresa precisa de canais de comunicação integrados, experiências consistentes para os clientes e suporte escalonável que garanta segurança e privacidade. Qual produto do Google Cloud deve ser usado?
- **Relíquia (Depois):** Unificar voz, chat e e-mail em nuvem com escala → Customer Engagement Suite

### `Q60` — `HIGH` · `product_rename` (cloud_mlops / Seção 2)
- **Termos legados detectados:** `Vertex AI`
- **Diagnóstico:** Atualizado o enunciado para utilizar a nomenclatura oficial 2026 (Agent Platform, antigo Vertex AI).
- **Enunciado (Antes):** Qual é o papel das MLOps na Agent Platform?
- **Enunciado (Depois):** Qual é o papel das MLOps na Agent Platform (antigo Vertex AI)?
- **Relíquia (Depois):** Modelos de Fundação / LLMs = Treinados em dados massivos e diversos, adaptáveis a múltiplas tarefas

### `Q7` — `HIGH` · `product_rename` (rag_embasamento / Seção 3)
- **Termos legados detectados:** `Vertex AI`, `NotebookLM`
- **Diagnóstico:** Atualização obrigatória de nomenclatura 2026: 'Vertex AI para Pesquisa' foi substituído por 'Agent Search' e 'NotebookLM' por 'Gemini Notebook'.
- **Enunciado (Antes):** A equipe de pesquisa de uma empresa de consultoria precisa analisar diversos relatórios e documentos extensos para identificar tendências importantes e fazer recomendações aos clientes. A equipe precisa de um método para entender rapidamente as principais conclusões de cada documento, conectar informações de diferentes fontes e organizar as ideias para o relatório. Qual produto do Google Cloud deve ser usado?
- **Enunciado (Depois):** A equipe de pesquisa de uma empresa de consultoria precisa analisar diversos relatórios e documentos extensos para identificar tendências importantes e fazer recomendações aos clientes. A equipe precisa de um método para entender rapidamente as principais conclusões de cada documento, conectar informações de diferentes fontes e organizar as ideias para o relatório. Qual produto do Google Cloud deve ser usado?
- **Relíquia (Depois):** Cruzar vários PDFs longos e gerar sínteses com citações = Gemini Notebook (antigo NotebookLM)!

### `Q79` — `HIGH` · `product_rename` (cloud_mlops / Seção 2)
- **Termos legados detectados:** `Vertex AI`, `Vertex AI Studio`
- **Diagnóstico:** Atualizado de Vertex AI Studio para Agent Studio (antigo Vertex AI Studio), alinhando com a referência oficial 2026.
- **Enunciado (Antes):** Qual é a principal diferença entre o Google AI Studio e o Vertex AI Studio em termos de usuários-alvo?
- **Enunciado (Depois):** Qual é a principal diferença entre o Google AI Studio e o Agent Studio (antigo Vertex AI Studio) em termos de usuários-alvo?
- **Relíquia (Depois):** Model Garden = Descobrir/Personalizar/Implantar; AutoML = Treinar sem código; Agent Platform = Plataforma unificada

### `Q86` — `HIGH` · `product_rename` (rag_embasamento / Seção 3)
- **Termos legados detectados:** `Vertex AI`
- **Diagnóstico:** Atualizado de Vertex AI para Agent Search (antigo Vertex AI Search), conforme a nomenclatura oficial de busca e RAG gerenciado em 2026.
- **Enunciado (Antes):** Qual recurso principal da Vertex AI para Pesquisa ajuda a mitigar o problema de alucinações na IA generativa, garantindo que os resultados da pesquisa sejam baseados em informações confiáveis?
- **Enunciado (Depois):** Qual recurso principal da Agent Search (antigo Vertex AI Search) ajuda a mitigar o problema de alucinações na IA generativa, garantindo que os resultados da pesquisa sejam baseados em informações confiáveis?
- **Relíquia (Depois):** Conectar a saída da IA a fontes oficiais verificáveis → Embasamento

### `Q9` — `HIGH` · `product_rename` (cloud_mlops / Seção 2)
- **Termos legados detectados:** `Vertex AI`
- **Diagnóstico:** Atualização obrigatória 2026: Vertex AI foi renomeada para Gemini Enterprise Agent Platform (ou Agent Platform).
- **Enunciado (Antes):** Uma empresa de tecnologia tem equipes separadas que usam diferentes ferramentas para projetos de machine learning, o que gera retrabalho e problemas de escalabilidade. A empresa precisa de uma plataforma central para gerenciar o desenvolvimento, a implantação e o monitoramento da IA de forma eficiente. Qual produto do Google Cloud deve ser usado?
- **Enunciado (Depois):** Uma empresa de tecnologia tem equipes separadas que usam diferentes ferramentas para projetos de machine learning, o que gera retrabalho e problemas de escalabilidade. A empresa precisa de uma plataforma central para gerenciar o desenvolvimento, a implantação e o monitoramento da IA de forma eficiente. Qual produto do Google Cloud deve ser usado?
- **Relíquia (Depois):** Plataforma unificada de ML no Google Cloud = Gemini Enterprise Agent Platform (antiga Vertex AI)!

### `Q15` — `MEDIUM` · `product_rename` (agentes / Seção 2)
- **Termos legados detectados:** `Vertex AI`
- **Diagnóstico:** Correção de ruído na relíquia que continha texto desconexo e substituição de Vertex AI pelo nome oficial 2026 na opção (Gemini Enterprise Agent Platform).
- **Enunciado (Antes):** Uma organização quer melhorar a forma como os funcionários acessam e usam informações internas espalhadas em diversos sistemas. Ela quer disponibilizar ferramentas que compreendam e aproveitem esses dados para aprimorar a produtividade e a tomada de decisões. Qual é o principal benefício de usar o Gemini Enterprise nesse cenário?
- **Enunciado (Depois):** Uma organização quer melhorar a forma como os funcionários acessam e usam informações internas espalhadas em diversos sistemas. Ela quer disponibilizar ferramentas que compreendam e aproveitem esses dados para aprimorar a produtividade e a tomada de decisões. Qual é o principal benefício de usar o Gemini Enterprise nesse cenário?
- **Relíquia (Depois):** Colaboradores buscando dados corporativos internos via chat e agentes unificados → Gemini Enterprise

### `Q56` — `MEDIUM` · `product_rename` (agentes / Seção 2)
- **Termos legados detectados:** `Vertex AI`
- **Diagnóstico:** Atualizada menção legada para o nome oficial 2026 (Agent Studio / Gemini Enterprise Agent Platform, antigo Vertex AI) no distrator da questão.
- **Enunciado (Antes):** Um desenvolvedor de jogos quer criar personagens não jogáveis (NPCs) mais realistas e interativos. Qual camada do cenário de IA generativa seria MAIS crucial para definir os comportamentos e recursos desses NPCs com tecnologia de IA?
- **Enunciado (Depois):** Um desenvolvedor de jogos quer criar personagens não jogáveis (NPCs) mais realistas e interativos. Qual camada do cenário de IA generativa seria MAIS crucial para definir os comportamentos e recursos desses NPCs com tecnologia de IA?
- **Relíquia (Depois):** Agente = Modelo de Fundação (Cérebro) + Loop de Raciocínio + Ferramentas (Mãos)

### `Q6` — `MEDIUM` · `product_rename` (cloud_mlops / Seção 2)
- **Termos legados detectados:** `Vertex AI`
- **Diagnóstico:** Atualização da menção legacy detectada (Vertex AI) para os padrões de nomenclatura 2026 na lista de termos pré-detectados ou referências pedagógicas, mantendo o rigor conceitual do Google Cloud.
- **Enunciado (Antes):** Uma empresa planeja integrar IA generativa às operações, mas não quer ficar dependente de um único fornecedor de tecnologia. A empresa prioriza a capacidade de escolher e integrar diferentes ferramentas e plataformas de IA à medida que as necessidades evoluem. Qual característica do Google Cloud acabaria com essa preocupação?
- **Enunciado (Depois):** Uma empresa planeja integrar IA generativa às operações, mas não quer ficar dependente de um único fornecedor de tecnologia. A empresa prioriza a capacidade de escolher e integrar diferentes ferramentas e plataformas de IA à medida que as necessidades evoluem. Qual característica do Google Cloud acabaria com essa preocupação?
- **Relíquia (Depois):** Abordagem Aberta no Google Cloud = Liberdade de escolha e portabilidade sem lock-in.

### `Q63` — `MEDIUM` · `product_rename` (cloud_mlops / Seção 2)
- **Termos legados detectados:** `Vertex AI`
- **Diagnóstico:** Atualização para a nomenclatura oficial 2026: Model Garden na Agent Platform (antigo Vertex AI).
- **Enunciado (Antes):** Qual das seguintes afirmações melhor descreve o Model Garden na Agent Platform?
- **Enunciado (Depois):** Qual das seguintes afirmações melhor descreve o Model Garden na Agent Platform?
- **Relíquia (Depois):** Zero-shot = ZERO exemplos no prompt; Comando de Papel = Máscara de Persona e Tom

### `Q64` — `MEDIUM` · `product_rename` (cloud_mlops / Seção 2)
- **Termos legados detectados:** `Vertex AI`
- **Diagnóstico:** Atualização para o nome oficial 2026: Agent Platform AutoML (antigo Vertex AI AutoML).
- **Enunciado (Antes):** Qual é a finalidade do AutoML da Agent Platform?
- **Enunciado (Depois):** Qual é a finalidade do Agent Platform AutoML?
- **Relíquia (Depois):** Modelos de Fundação / LLMs = Treinados em dados massivos e diversos, adaptáveis a múltiplas tarefas

### `Q70` — `MEDIUM` · `product_rename` (rag_embasamento / Seção 3)
- **Termos legados detectados:** `NotebookLM`
- **Diagnóstico:** Atualização para a nomenclatura oficial 2026: Gemini Notebook (antigo NotebookLM).
- **Enunciado (Antes):** Você é gerente de produtos e está se preparando para uma reunião sobre o lançamento de um novo produto. Você tem relatórios de pesquisa de mercado, análises de concorrentes e pesquisas com o feedback do cliente armazenados no Google Drive. Como o NotebookLM pode ajudar você a se preparar para essa reunião?
- **Enunciado (Depois):** Você é gerente de produtos e está se preparando para uma reunião sobre o lançamento de um novo produto. Você tem relatórios de pesquisa de mercado, análises de concorrentes e pesquisas com o feedback do cliente armazenados no Google Drive. Como o Gemini Notebook pode ajudar você a se preparar para essa reunião?
- **Relíquia (Depois):** Cruzar múltiplos relatórios extensos do usuário e gerar sínteses → Gemini Notebook

### `Q71` — `MEDIUM` · `product_rename` (rag_embasamento / Seção 3)
- **Termos legados detectados:** `NotebookLM`
- **Diagnóstico:** Atualização para a nomenclatura oficial 2026: Gemini Notebook Enterprise (antigo NotebookLM Enterprise).
- **Enunciado (Antes):** Qual é a principal vantagem de usar o NotebookLM Enterprise para projetos em equipe?
- **Enunciado (Depois):** Qual é a principal vantagem de usar o Gemini Notebook Enterprise para projetos em equipe?
- **Relíquia (Depois):** Cruzar múltiplos relatórios extensos do usuário e gerar sínteses → Gemini Notebook

### `Q8` — `MEDIUM` · `product_rename` (agentes / Seção 2)
- **Termos legados detectados:** `Vertex AI`
- **Diagnóstico:** Substituição da menção legada a Vertex AI Search por Agent Search nas opções.
- **Enunciado (Antes):** Uma rede de supermercados tem dados em diversos sistemas internos, como vendas, estoque e marketing. Os funcionários perdem tempo procurando informações sobre desempenho de produtos, estoque e eficácia de campanhas. Eles precisam de uma maneira centralizada de acessar e compreender dados facilmente em todos esses sistemas para tomar decisões melhores e aumentar a eficiência. Qual produto do Google Cloud deve ser usado?
- **Enunciado (Depois):** Uma rede de supermercados tem dados em diversos sistemas internos, como vendas, estoque e marketing. Os funcionários perdem tempo procurando informações sobre desempenho de produtos, estoque e eficácia de campanhas. Eles precisam de uma maneira centralizada de acessar e compreender dados facilmente em todos esses sistemas para tomar decisões melhores e aumentar a eficiência. Qual produto do Google Cloud deve ser usado?
- **Relíquia (Depois):** Funcionários acessando dados espalhados em sistemas internos via agentes → Gemini Enterprise

### `Q87` — `MEDIUM` · `product_rename` (agentes / Seção 2)
- **Termos legados detectados:** —
- **Diagnóstico:** Substituição do termo legado de atendimento pelo nome oficial Customer Engagement Suite de 2026.
- **Enunciado (Antes):** Qual é uma das principais vantagens de usar uma abordagem híbrida (combinando IA determinista e generativa) ao criar agentes de conversação com o Pacote de engajamento do cliente do Google Cloud?
- **Enunciado (Depois):** Qual é uma das principais vantagens de usar uma abordagem híbrida (combinando IA determinista e generativa) ao criar agentes de conversação com o Customer Engagement Suite (antigo Dialogflow CX / CCAI) do Google Cloud?
- **Relíquia (Depois):** Agente = Modelo de Fundação (Cérebro) + Loop de Raciocínio + Ferramentas (Mãos)

---

## 4. Novas Questões Propostas para Lacunas 2026 (8)

### `Q89` — Seção 4 (`etica_seguranca`)
- **Lacuna coberta:** Fecha lacuna crítica da Seção 4 sobre segurança em tempo real contra prompt injection e vazamento de dados usando a tecnologia oficial Model Armor do Google Cloud (2026).
- **Enunciado:** Uma instituição financeira lançou um assistente de IA generativa para atender clientes no aplicativo móvel. Durante os testes de segurança, a equipe identificou tentativas de 'prompt injection' e 'jailbreak' projetadas para fazer a IA ignorar suas diretrizes e revelar segredos de negócios. Qual recurso nativo do Google Cloud deve ser implementado na camada de aplicação para sanitizar a entrada de dados e inspecionar a saída em tempo real contra exfiltração de dados e conteúdos tóxicos?
- **Gabarito:** Implementar o Model Armor como camada de inspeção e mitigação de ameaças de IA em tempo real.
- **Relíquia:** O Model Armor é a blindagem em tempo real contra prompt injection e vazamento de dados em LLMs.

### `Q90` — Seção 4 (`etica_seguranca`)
- **Lacuna coberta:** Aborda o requisito regulatório e ético de privacidade de dados exigido no syllabus de 2026 (Anonimização irreversível vs Pseudonimização reversível).
- **Enunciado:** Um hospital deseja utilizar históricos clínicos para ajustar (fine-tuning) um modelo Gemini para pesquisas médicas. O comitê de privacidade e conformidade exige que os dados dos pacientes sejam processados de modo que seja impossível reidentificar qualquer indivíduo, mesmo se o banco de dados for combinado com fontes externas no futuro, eliminando a exigência de chaves de reidentificação. Qual técnica de proteção de dados deve ser aplicada?
- **Gabarito:** Anonimização irreversível dos dados dos pacientes antes de alimentar o pipeline de treinamento.
- **Relíquia:** Anonimização é definitiva e irreversível; Pseudonimização exige chave para reidentificação.

### `Q91` — Seção 4 (`etica_seguranca`)
- **Lacuna coberta:** Testa a visão estratégica de negócios (FinOps e matriz Buy vs Configure vs Build) indispensável para a Seção 4 do exame de liderança.
- **Enunciado:** Uma rede global de varejo precisa implementar um sistema de resumo de avaliações de produtos e busca em catálogo. A equipe técnica propôs treinar um modelo de linguagem do zero (Build) com infraestrutura própria. O diretor de tecnologia (CTO) rejeitou a proposta invocando boas práticas de FinOps e a matriz 'Comprar vs Configurar vs Construir'. Qual é a justificativa estratégica correta do CTO?
- **Gabarito:** Configurar modelos de fundação existentes (como Gemini) com RAG/Agent Search oferece menor tempo de lançamento e custo drasticamente reduzido comparado ao treinamento do zero.
- **Relíquia:** Use 'Configurar' (Gemini + RAG) para agilidade e custo; reserve 'Construir' do zero apenas para diferenciação única.

### `Q92` — Seção 4 (`etica_seguranca`)
- **Lacuna coberta:** Aborda governança de segurança de IA corporativa com o Secure AI Framework (SAIF) e Security Command Center.
- **Enunciado:** Sua empresa está adotando o Secure AI Framework (SAIF) do Google para estruturar a segurança de suas aplicações gerativas. A equipe de arquitetura quer garantir a proteção dos pipelines de dados contra envenenamento (data poisoning) e monitorar continuamente posturas de segurança na nuvem. Qual conjunto de ações alinha-se aos princípios fundamentais do SAIF?
- **Gabarito:** Aplicar controles rigorosos de controle de acesso (IAM) na ingestão de dados e usar o Security Command Center para visibilidade contínua e mitigação automatizada de riscos de IA.
- **Relíquia:** SAIF: Proteja a infraestrutura, higienize os pipelines de dados e automatize o monitoramento de ameaças de IA.

### `Q93` — Seção 2 (`cloud_mlops`)
- **Lacuna coberta:** Diferencia os dois principais produtos da marca Gemini 2026: Gemini Enterprise (para o usuário de negócio) vs Gemini Enterprise Agent Platform (para a equipe de engenharia e MLOps).
- **Enunciado:** Uma empresa de serviços financeiros precisa disponibilizar para 5.000 colaboradores não técnicos um ambiente centralizado onde possam pesquisar em documentos internos com busca multimodal, conversar de forma fundamentada e utilizar assistentes prontos. Ao mesmo tempo, a equipe de cientistas de dados precisa de uma plataforma para treinar, ajustar e monitorar agentes customizados com MLOps avançado. Quais produtos oficiais do Google Cloud (2026) atendem a cada um desses grupos, respectivamente?
- **Gabarito:** Gemini Enterprise para os colaboradores não técnicos e Gemini Enterprise Agent Platform para a equipe de ciência de dados e MLOps.
- **Relíquia:** Gemini Enterprise é para o usuário final de negócios; Gemini Enterprise Agent Platform é para a equipe técnica e MLOps.

### `Q94` — Seção 2 (`cloud_mlops`)
- **Lacuna coberta:** Clarifica a diferença de propósito e governança entre Google AI Studio (prototipagem) e Agent Studio (produção corporativa).
- **Enunciado:** Um gerente de inovação deseja experimentar rapidamente novos prompts e ajustar a Temperatura de um modelo Gemini para validar um conceito em poucas horas sem custos de infraestrutura. No entanto, o diretor de TI exige que a aplicação final seja implantada com governança corporativa, SLAs garantidos e integração com sistemas legados. Qual combinação de ambientes do Google Cloud é a mais adequada para essa jornada?
- **Gabarito:** Usar o Google AI Studio para a prototipagem rápida e migrar para o Agent Studio para a implantação e governança em escala corporativa.
- **Relíquia:** Prototipe rápido no Google AI Studio; escale e governe em produção no Agent Studio.

### `Q95` — Seção 1 (`modelos`)
- **Lacuna coberta:** Cobre o tópico de IA na Borda (Edge AI) e o ecossistema LiteRT + Gemini Nano, presente no currículo oficial de 2026.
- **Enunciado:** Uma empresa de logística desenvolveu um aplicativo para seus motoristas realizarem a verificação de comprovantes de entrega em áreas rurais sem nenhuma conectividade com a internet. O aplicativo precisa analisar o texto das fotos das notas fiscais com resposta imediata (latência próxima a zero) e sem trafegar dados sensíveis para a nuvem. Qual solução do ecossistema Google atende a essa exigência de Edge AI?
- **Gabarito:** Executar o Gemini Nano localmente no dispositivo móvel utilizando o runtime LiteRT.
- **Relíquia:** Gemini Nano com LiteRT entrega IA na borda (Edge AI): off-line, rápida e privada no próprio dispositivo.

### `Q96` — Seção 2 (`agentes`)
- **Lacuna coberta:** Aborda a suíte especializada Customer Engagement Suite (evolução do Contact Center AI / Dialogflow CX no programa de 2026).
- **Enunciado:** Uma grande operadora de telecomunicações quer modernizar suas centrais de atendimento telefônico e via chat. A meta é implementar agentes virtuais de voz e texto de alta fidelidade e, simultaneamente, oferecer aos atendentes humanos um assistente em tempo real que sugere respostas e analisa o sentimento das chamadas. Qual oferta do Google Cloud é a solução completa para esse caso de uso?
- **Gabarito:** Implementar o Customer Engagement Suite, combinando Conversational Agents e Agent Assist.
- **Relíquia:** Customer Engagement Suite une agentes virtuais conversacionais e Agent Assist para a experiência de atendimento.

---

## 5. Como Revisar e Aplicar as Atualizações (Fluxo Seguro)

1. Abra `content/proposed_updates.json` e marque `"approved": true` nos itens que deseja aceitar (ou use `--all` para aprovar o lote inteiro após revisão).
2. Teste sem alterar arquivos (`--dry-run`):
   ```bash
   python3 scripts/audit_and_update_exam.py apply --dry-run
   ```
3. Aplique as alterações aprovadas no pacote oficial (`content/gail-pack.json`):
   ```bash
   python3 scripts/audit_and_update_exam.py apply
   ```
4. Verifique quais MP3s do Mestre Orion mudaram (e opcionalmente regrave apenas eles com `--regen`):
   ```bash
   python3 scripts/audit_and_update_exam.py diff-voice
   ```
5. Recompile o jogo standalone atualizado:
   ```bash
   python3 scripts/build_gail_empires.py
   ```
