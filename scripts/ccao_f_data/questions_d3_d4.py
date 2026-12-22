# -*- coding: utf-8 -*-
"""Original scenario-based bilingual (EN/PT) practice questions for CCAO-F v1.1:
Domain 3: Capability, Model, and Context Selection (12 questions, 15% weight)
Domain 4: Workflow Design and Integration (14 questions, 18% weight)
Includes realistic single-select and multi-select ('Select TWO') exam items.
"""

QUESTIONS_D3_D4 = [
    # =========================================================================
    # DOMAIN 3: CAPABILITY, MODEL, AND CONTEXT SELECTION (15%) — 12 Questions (ccao_q29..q40)
    # =========================================================================
    {
        "id": "ccao_q29",
        "terr": "ccao_modelos",
        "sectionNumber": 3,
        "dept": "DOMAIN 3 · CAPABILITY, MODEL & CONTEXT (15%)",
        "skillRef": "Skill 3.1 · Seleção de Capacidade (Project)",
        "primary": "velocity",
        "secondary": "finops",
        "weapon": "arrows",
        "sig": "prism",
        "move": "Astrolábio da Escolha Proporcional",
        "audioId": "ccao_d3_1",
        "audioTitle": "3.1 Qual Recurso Usar?",
        "bossKey": "boss_ccao_d3",
        "enemy": {"name": "Oráculo Descalibrado", "role": "Guardião do Domínio 3", "kind": "colossus", "col": "#FB923C"},
        "requiredSelections": 1,
        "prompt": "A regional marketing coordinator writes weekly campaign wrap-up memos using the same brand style guide, KPI definitions, and formatting structure. Right now she opens a brand-new chat every Friday and pastes the 10-page brand guide and formatting rules each time. Which Claude capability best fits this recurring workflow?",
        "promptPt": "Uma coordenadora regional de marketing escreve memorandos semanais de fechamento de campanha usando sempre o mesmo guia de marca, definições de KPIs e estrutura de formatação. Hoje ela abre um chat novo toda sexta-feira e cola o guia de marca de 10 páginas e as regras de formato toda vez. Qual recurso do Claude se encaixa melhor nesse trabalho recorrente?",
        "hint": "Trabalho recorrente toda semana com os MESMOS documentos de apoio e o MESMO formato = qual recurso foi feito exatamente para isso?",
        "exp": "Um **Claude Project** foi criado exatamente para trabalho recorrente que compartilha o mesmo contexto de referência (Knowledge) e regras persistentes de formato/tom (Instructions), eliminando a repetição manual toda semana.",
        "relic": "Trabalho recorrente com os mesmos documentos e formato = Claude Project (nunca colar tudo em chat novo toda semana)!",
        "relicTitle": "Selo do Project Recorrente",
        "opts": [
            {
                "id": "a",
                "t": "A Claude Project configured with the brand style guide and KPI definitions in Knowledge plus standing format instructions.",
                "tPt": "Um Claude Project configurado com o guia de marca e definições de KPIs no Knowledge mais instruções fixas de formato.",
                "ok": True
            },
            {
                "id": "b",
                "t": "An Incognito chat so previous weeks' campaign numbers do not clutter the workspace.",
                "tPt": "Um chat anônimo (Incognito) para que os números das campanhas anteriores não poluam o ambiente.",
                "ok": False,
                "why": "Incognito não guarda arquivos de referência nem instruções — ela continuaria colando tudo toda sexta-feira."
            },
            {
                "id": "c",
                "t": "Claude Research so it pulls brand guidelines automatically each Friday.",
                "tPt": "Claude Research para puxar automaticamente as diretrizes da marca toda sexta-feira.",
                "ok": False,
                "why": "Research pesquisa fontes externas na web; seu guia de marca interno pertence ao Knowledge de um Project."
            },
            {
                "id": "d",
                "t": "One giant continuous chat thread that she appends to every Friday for the entire year.",
                "tPt": "Um único chat contínuo gigante no qual ela continua escrevendo toda sexta-feira o ano inteiro.",
                "ok": False,
                "why": "Um chat anual gigante sofre degradação de contexto (context drift) e mistura números de semanas antigas."
            }
        ],
        "tags": ["ccao_f", "domain_3", "skill_3_1"]
    },
    {
        "id": "ccao_q30",
        "terr": "ccao_modelos",
        "sectionNumber": 3,
        "dept": "DOMAIN 3 · CAPABILITY, MODEL & CONTEXT (15%)",
        "skillRef": "Skill 3.1 · Research vs. Web Search",
        "primary": "accuracy",
        "secondary": "velocity",
        "weapon": "lightning",
        "sig": "prism",
        "move": "Lente Pesquisa Profunda vs. Busca Rápida",
        "audioId": "ccao_d3_1",
        "audioTitle": "3.1 Qual Recurso Usar?",
        "bossKey": "boss_ccao_d3",
        "enemy": {"name": "Oráculo Descalibrado", "role": "Guardião do Domínio 3", "kind": "colossus", "col": "#FB923C"},
        "requiredSelections": 1,
        "prompt": "A strategy analyst needs a well-cited briefing comparing how four major healthcare insurers changed their telehealth reimbursement policies over the last 60 days, synthesizing news releases, regulatory bulletins, and analyst commentary. Which Claude capability is the best match?",
        "promptPt": "Um analista de estratégia precisa de um briefing bem citado comparando como quatro grandes seguradoras de saúde mudaram suas políticas de reembolso de telemedicina nos últimos 60 dias, sintetizando comunicados à imprensa, boletins regulatórios e análises de mercado. Qual recurso do Claude é o mais adequado?",
        "hint": "Últimos 60 dias + múltiplas fontes + síntese comparativa com citações = Web Search simples ou Research?",
        "exp": "Enquanto **Web Search** serve para 1 fato rápido e pontual, **Research** foi feito para investigações multi-fonte recentes (como os últimos 60 dias) que exigem cruzar vários documentos e entregar síntese com citações verificáveis.",
        "relic": "1 fato atual rápido = Web Search · Dossiê dos últimos 60 dias cruzando várias fontes citadas = Research!",
        "relicTitle": "Luneta do Research",
        "opts": [
            {
                "id": "a",
                "t": "Claude's built-in training knowledge without web tools, because healthcare insurers rarely update policies.",
                "tPt": "O conhecimento interno treinado do Claude sem ferramentas web, porque seguradoras raramente mudam políticas.",
                "ok": False,
                "why": "Mudanças dos últimos 60 dias estão fora do conhecimento estático de treinamento — sem busca atual o modelo inventaria ou traria dados desatualizados."
            },
            {
                "id": "b",
                "t": "Claude Research, which conducts multi-source recent investigation and returns a synthesized briefing with source citations.",
                "tPt": "Claude Research, que conduz uma investigação recente em múltiplas fontes e retorna um briefing sintetizado com citações das fontes.",
                "ok": True
            },
            {
                "id": "c",
                "t": "A Google Drive Connector, because industry regulatory bulletins are automatically stored in Drive.",
                "tPt": "Um Conector do Google Drive, porque boletins regulatórios do setor ficam salvos automaticamente no Drive.",
                "ok": False,
                "why": "Conectores leem arquivos internos da sua conta, não notícias externas públicas de quatro seguradoras."
            },
            {
                "id": "d",
                "t": "Personal Memory, so Claude recalls prior telehealth updates.",
                "tPt": "Memória pessoal, para que o Claude lembre atualizações anteriores de telemedicina.",
                "ok": False,
                "why": "Memory guarda preferências e fatos de conversas passadas do usuário, não pesquisa notícias externas recentes."
            }
        ],
        "tags": ["ccao_f", "domain_3", "skill_3_1"]
    },
    {
        "id": "ccao_q31",
        "terr": "ccao_modelos",
        "sectionNumber": 3,
        "dept": "DOMAIN 3 · CAPABILITY, MODEL & CONTEXT (15%)",
        "skillRef": "Skill 3.1 · Web Search para Fato Pontual",
        "primary": "velocity",
        "secondary": "accuracy",
        "weapon": "arrows",
        "sig": "prism",
        "move": "Disparo Rápido de Web Search",
        "audioId": "ccao_d3_1",
        "audioTitle": "3.1 Qual Recurso Usar?",
        "bossKey": "boss_ccao_d3",
        "enemy": {"name": "Oráculo Descalibrado", "role": "Guardião do Domínio 3", "kind": "colossus", "col": "#FB923C"},
        "requiredSelections": 1,
        "prompt": "Right before a client call, a consultant needs to quickly confirm who the newly appointed CEO of a prospect company is following last week's announcement. Which Claude capability is the most proportionate choice?",
        "promptPt": "Logo antes de uma ligação com cliente, um consultor precisa confirmar rapidamente quem é o novo CEO nomeado de uma empresa prospect após o anúncio da semana passada. Qual recurso do Claude é a escolha mais proporcional?",
        "hint": "É apenas UM fato atual super rápido antes da ligação — não é um dossiê profundo de 20 fontes!",
        "exp": "Para checar um único fato recente rapidamente antes de uma reunião, **Web Search** é a opção mais rápida e proporcional (sem a latência de uma pesquisa profunda multi-etapas do modo Research).",
        "relic": "Precisa só de 1 fato atual rápido? Use Web Search — reserve Research para investigações profundas de várias fontes!",
        "relicTitle": "Flecha da Busca Rápida",
        "opts": [
            {
                "id": "a",
                "t": "Web search, to verify a single current fact quickly before the call.",
                "tPt": "Web search, para verificar rapidamente um único fato atual antes da ligação.",
                "ok": True
            },
            {
                "id": "b",
                "t": "A full multi-source Research run to produce a 10-page dossier.",
                "tPt": "Uma execução completa de Research multi-fontes para gerar um dossiê de 10 páginas.",
                "ok": False,
                "why": "Desproporcional para confirmar apenas um nome logo antes de uma ligação."
            },
            {
                "id": "c",
                "t": "Code execution and file creation to script a web scraper.",
                "tPt": "Execução de código e criação de arquivos para programar um web scraper.",
                "ok": False,
                "why": "Completamente desnecessário e fora do perfil sem código da CCAO-F."
            },
            {
                "id": "d",
                "t": "Rely on Claude's built-in knowledge without searching, because executive changes are widely known.",
                "tPt": "Confiar no conhecimento interno do Claude sem buscar, porque trocas de executivos são amplamente conhecidas.",
                "ok": False,
                "why": "Um anúncio da semana passada não estará no treinamento estático do modelo."
            }
        ],
        "tags": ["ccao_f", "domain_3", "skill_3_1"]
    },
    {
        "id": "ccao_q32",
        "terr": "ccao_modelos",
        "sectionNumber": 3,
        "dept": "DOMAIN 3 · CAPABILITY, MODEL & CONTEXT (15%)",
        "skillRef": "Skill 3.1 · Connectors & Permissões",
        "primary": "velocity",
        "secondary": "ethics",
        "weapon": "trebuchet",
        "sig": "prism",
        "move": "Ponte Segura dos Conectores",
        "audioId": "ccao_d3_1",
        "audioTitle": "3.1 Qual Recurso Usar?",
        "bossKey": "boss_ccao_d3",
        "enemy": {"name": "Oráculo Descalibrado", "role": "Guardião do Domínio 3", "kind": "colossus", "col": "#FB923C"},
        "requiredSelections": 1,
        "prompt": "A program manager wants Claude to pull action items from her recent project status emails in Gmail, check upcoming milestone dates on Google Calendar, and reference a live tracker stored in Google Drive. She also worries whether Claude could read confidential folders she herself cannot access. Which capability fits, and how do permissions work?",
        "promptPt": "Uma gerente de programas quer que o Claude extraia itens de ação dos seus e-mails recentes de status no Gmail, verifique as datas de marcos no Google Calendar e consulte um tracker vivo no Google Drive. Ela também se preocupa se o Claude poderia ler pastas confidenciais às quais ela mesma não tem acesso. Qual recurso se encaixa e como funcionam as permissões?",
        "hint": "Dados vivos no Gmail, Calendar e Drive + dúvida sobre permissões de acesso da empresa!",
        "exp": "**Connectors** (Gmail, Google Calendar e Google Drive) permitem consultar dados corporativos vivos diretamente no Claude e operam respeitando exatamente as **permissões da própria usuária** — o conector não concede acesso a pastas restritas que ela já não pode ver.",
        "relic": "Dados vivos em Drive, Gmail ou Calendar = Connectors! Eles respeitam exatamente as SUAS permissões de acesso.",
        "relicTitle": "Chave dos Conectores",
        "opts": [
            {
                "id": "a",
                "t": "Enable approved workplace Connectors (Gmail, Calendar, Drive); they operate under her own account permissions and cannot read folders she lacks access to.",
                "tPt": "Ativar Conectores corporativos aprovados (Gmail, Calendar, Drive); eles operam sob as permissões da própria conta dela e não leem pastas às quais ela não tem acesso.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Use Claude Research, which can search both public websites and private Gmail messages.",
                "tPt": "Usar Claude Research, que consegue pesquisar tanto sites públicos quanto mensagens privadas do Gmail.",
                "ok": False,
                "why": "Research busca fontes externas na web, não e-mails privados sem conector."
            },
            {
                "id": "c",
                "t": "Enable Connectors, noting that Connectors bypass Drive permissions so IT must lock every other folder first.",
                "tPt": "Ativar Conectores, lembrando que Conectores burlam permissões do Drive e portanto a TI precisa trancar todas as outras pastas antes.",
                "ok": False,
                "why": "Falso! Conectores respeitam as permissões da conta autenticada do usuário."
            },
            {
                "id": "d",
                "t": "Create a Skill to log into Gmail directly with a shared team password.",
                "tPt": "Criar uma Skill para fazer login direto no Gmail com uma senha compartilhada da equipe.",
                "ok": False,
                "why": "Skills são procedimentos de instruções, não fazem login com senhas compartilhadas (o que seria grave falha de segurança)."
            }
        ],
        "tags": ["ccao_f", "domain_3", "skill_3_1"]
    },
    {
        "id": "ccao_q33",
        "terr": "ccao_modelos",
        "sectionNumber": 3,
        "dept": "DOMAIN 3 · CAPABILITY, MODEL & CONTEXT (15%)",
        "skillRef": "Skill 3.1 · Artifacts vs. Chat Simples",
        "primary": "finops",
        "secondary": "velocity",
        "weapon": "arrows",
        "sig": "prism",
        "move": "Vitrine do Artifact Interativo",
        "audioId": "ccao_d3_1",
        "audioTitle": "3.1 Qual Recurso Usar?",
        "bossKey": "boss_ccao_d3",
        "enemy": {"name": "Oráculo Descalibrado", "role": "Guardião do Domínio 3", "kind": "colossus", "col": "#FB923C"},
        "requiredSelections": 1,
        "prompt": "A learning and development specialist wants to iteratively design a clean visual onboarding flowchart and an interactive ROI calculator mockup with Claude, previewing each edit side by side without scrolling back through long chat messages. Which Claude feature is built for this?",
        "promptPt": "Uma especialista em treinamento e desenvolvimento quer desenhar iterativamente um fluxograma visual limpo de onboarding e um protótipo interativo de calculadora de ROI com o Claude, pré-visualizando cada edição lado a lado sem ter que rolar mensagens longas do chat. Qual recurso do Claude foi feito para isso?",
        "hint": "Entregável visual ou interativo editado lado a lado da conversa com visualização imediata!",
        "exp": "**Artifacts** renderizam documentos estruturados, fluxogramas, protótipos e ferramentas interativas em um painel dedicado lado a lado, permitindo iterar e visualizar versões limpas sem se perder no histórico de mensagens do chat.",
        "relic": "Precisa iterar um diagrama, protótipo interativo ou documento visual lado a lado? Use Artifacts!",
        "relicTitle": "Espelho de Artifacts",
        "opts": [
            {
                "id": "a",
                "t": "Artifacts, which display visual diagrams, structured documents, and interactive prototypes in a dedicated side-by-side workspace as you iterate.",
                "tPt": "Artifacts, que exibem diagramas visuais, documentos estruturados e protótipos interativos em um painel dedicado lado a lado enquanto você itera.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Personal Memory, which stores diagrams permanently in the chat sidebar.",
                "tPt": "Memória pessoal, que armazena diagramas permanentemente na barra lateral do chat.",
                "ok": False,
                "why": "Memory guarda preferências e fatos textuais entre conversas, não renderiza diagramas nem protótipos interativos."
            },
            {
                "id": "c",
                "t": "Incognito chat, which hides previous messages so the flowchart stays on top.",
                "tPt": "Chat anônimo (Incognito), que oculta mensagens anteriores para o fluxograma ficar no topo.",
                "ok": False,
                "why": "Incognito controla histórico/memória, não cria visualização lado a lado."
            },
            {
                "id": "d",
                "t": "Web search, to find an online calculator website to embed in the chat.",
                "tPt": "Web search, para encontrar um site de calculadora online e incorporar no chat.",
                "ok": False,
                "why": "Web search apenas busca páginas web; Artifacts permitem criar e iterar o protótipo sob medida."
            }
        ],
        "tags": ["ccao_f", "domain_3", "skill_3_1"]
    },
    {
        "id": "ccao_q34",
        "terr": "ccao_modelos",
        "sectionNumber": 3,
        "dept": "DOMAIN 3 · CAPABILITY, MODEL & CONTEXT (15%)",
        "skillRef": "Skill 3.2 · Modelo Rápido & Baixo Esforço",
        "primary": "velocity",
        "secondary": "finops",
        "weapon": "arrows",
        "sig": "prism",
        "move": "Calibração Haiku de Alto Volume",
        "audioId": "ccao_d3_2",
        "audioTitle": "3.2 Modelos & Esforço",
        "bossKey": "boss_ccao_d3",
        "enemy": {"name": "Oráculo Descalibrado", "role": "Guardião do Domínio 3", "kind": "colossus", "col": "#FB923C"},
        "requiredSelections": 1,
        "prompt": "A customer operations team needs to tag 600 internal feedback comments each week into four simple, well-defined buckets (Billing, Delivery, Product, Other). Errors are low-risk and easily corrected during team review. Which model and effort choice is most appropriate?",
        "promptPt": "Uma equipe de operações de clientes precisa classificar 600 comentários internos de feedback por semana em quatro categorias simples e bem definidas (Cobrança, Entrega, Produto, Outro). Erros têm baixo risco e são facilmente corrigidos na revisão do time. Qual escolha de modelo e nível de esforço é a mais adequada?",
        "hint": "Alto volume + tarefa estruturada simples + baixo risco/fácil de corrigir = usar o modelo mais caro 'por garantia' ou o tier rápido?",
        "exp": "Para alto volume de tarefas estruturadas, bem definidas e de baixo risco, a escolha proporcional é o **modelo rápido (fast tier, ex.: Haiku) com baixo esforço** — entrega alta velocidade e menor custo sem desperdício.",
        "relic": "Alto volume + estruturado + fácil de corrigir = Fast tier + baixo esforço (NUNCA o modelo mais caro 'só por garantia')!",
        "relicTitle": "Engrenagem da Eficiência",
        "opts": [
            {
                "id": "a",
                "t": "The most capable model tier with maximum thinking effort, just to be safe.",
                "tPt": "O nível de modelo mais capaz com esforço máximo de raciocínio, só para garantir.",
                "ok": False,
                "why": "Pegadinha clássica do Domínio 3! Usar o modelo mais caro e lento 'só para garantir' em tarefa simples de alto volume desperdiça tempo e custo."
            },
            {
                "id": "b",
                "t": "A faster, lighter model tier with low effort, matching speed and cost to a structured, low-risk task.",
                "tPt": "Um nível de modelo mais rápido e leve com baixo esforço, alinhando velocidade e custo a uma tarefa estruturada e de baixo risco.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Claude Research mode so each of the 600 comments is cross-checked against web articles.",
                "tPt": "Modo Claude Research para que cada um dos 600 comentários seja cruzado com artigos da web.",
                "ok": False,
                "why": "Comentários internos de feedback não precisam de pesquisa na web."
            },
            {
                "id": "d",
                "t": "Do not use Claude because high-volume categorization is only for developers using the API.",
                "tPt": "Não usar o Claude porque categorização em alto volume é apenas para desenvolvedores usando a API.",
                "ok": False,
                "why": "600 comentários internos são facilmente trabalháveis por profissionais de operações usando o tier rápido e/ou execução de código."
            }
        ],
        "tags": ["ccao_f", "domain_3", "skill_3_2"]
    },
    {
        "id": "ccao_q35",
        "terr": "ccao_modelos",
        "sectionNumber": 3,
        "dept": "DOMAIN 3 · CAPABILITY, MODEL & CONTEXT (15%)",
        "skillRef": "Skill 3.2 · Quando Subir Esforço ou Modelo",
        "primary": "accuracy",
        "secondary": "finops",
        "weapon": "lightning",
        "sig": "prism",
        "move": "Elevação Proporcional de Esforço",
        "audioId": "ccao_d3_2",
        "audioTitle": "3.2 Modelos & Esforço",
        "bossKey": "boss_ccao_d3",
        "enemy": {"name": "Oráculo Descalibrado", "role": "Guardião do Domínio 3", "kind": "colossus", "col": "#FB923C"},
        "requiredSelections": 1,
        "prompt": "A corporate strategy lead has already written a crystal-clear, well-structured prompt with complete financial assumptions, competitor trade-offs, and constraints to evaluate three high-stakes M&A integration options. Running it on a fast model with low effort produces a surface-level analysis that misses second-order risks. What is the best next move?",
        "promptPt": "Uma líder de estratégia corporativa já escreveu um prompt cristalino e super estruturado com premissas financeiras completas, trade-offs de concorrentes e restrições para avaliar três opções de alto risco de integração de M&A. Rodando em um modelo rápido com baixo esforço, a análise saiu superficial e perdeu riscos de segunda ordem. Qual é o melhor próximo passo?",
        "hint": "Atenção à diferença com o Domínio 1: aqui o prompt JÁ está completo e cristalino, o problema é ambíguo e de alto risco, e ela está no modelo rápido!",
        "exp": "Quando o prompt JÁ está bem especificado e completo, mas a tarefa envolve raciocínio estratégico complexo, trade-offs ambíguos e alto impacto, aí sim faz todo sentido **subir para o nível de modelo mais capaz e/ou elevar o nível de esforço (higher effort/thinking)**!",
        "relic": "Prompt JÁ está claro e completo + problema complexo/alto risco saiu raso? Aí sim suba o nível de esforço ou o tier do modelo!",
        "relicTitle": "Orbe do Raciocínio Profundo",
        "opts": [
            {
                "id": "a",
                "t": "Keep the fast model at low effort and reword the prompt with synonyms until it thinks deeper.",
                "tPt": "Manter o modelo rápido em baixo esforço e reescrever o prompt com sinônimos até ele pensar mais fundo.",
                "ok": False,
                "why": "Se o prompt já está claro e completo, ficar trocando sinônimos no tier rápido não resolve a profundidade de raciocínio exigida."
            },
            {
                "id": "b",
                "t": "Move to the most capable model tier and increase the effort/thinking level to handle the complex, high-stakes trade-offs.",
                "tPt": "Migrar para o nível de modelo mais capaz e aumentar o nível de esforço/raciocínio para lidar com os trade-offs complexos de alto impacto.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Remove half the financial assumptions from the prompt to make it easier for the fast model.",
                "tPt": "Remover metade das premissas financeiras do prompt para facilitar para o modelo rápido.",
                "ok": False,
                "why": "Cortar premissas financeiras reais empobrece ainda mais uma decisão estratégica de M&A."
            },
            {
                "id": "d",
                "t": "Ask the fast model to write twice as many words without changing model or effort.",
                "tPt": "Pedir ao modelo rápido para escrever o dobro de palavras sem mudar modelo nem esforço.",
                "ok": False,
                "why": "Mais palavras não geram mais profundidade analítica — apenas mais texto raso."
            }
        ],
        "tags": ["ccao_f", "domain_3", "skill_3_2"]
    },
    {
        "id": "ccao_q36",
        "terr": "ccao_modelos",
        "sectionNumber": 3,
        "dept": "DOMAIN 3 · CAPABILITY, MODEL & CONTEXT (15%)",
        "skillRef": "Skill 3.3 · Chat Longo Derrapando",
        "primary": "velocity",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "prism",
        "move": "Reinício Limpo com Resumo",
        "audioId": "ccao_d3_3",
        "audioTitle": "3.3 Contexto, Memória & Anônimo",
        "bossKey": "boss_ccao_d3",
        "enemy": {"name": "Oráculo Descalibrado", "role": "Guardião do Domínio 3", "kind": "colossus", "col": "#FB923C"},
        "requiredSelections": 1,
        "prompt": "After 45 messages of brainstorming, dead-end drafts, and changing product names in a single chat, Claude starts reintroducing an abandoned pricing tier and ignoring recent formatting rules. What is the most effective way to recover quality?",
        "promptPt": "Após 45 mensagens de brainstorm, rascunhos descartados e trocas de nomes de produtos em um único chat, o Claude começa a reintroduzir uma faixa de preço abandonada e ignorar regras recentes de formatação. Qual é a forma mais eficaz de recuperar a qualidade?",
        "hint": "Chat longo e poluído por versões descartadas está sofrendo 'context drift' — continuar brigando no mesmo chat piora ou ajuda?",
        "exp": "Em chats muito longos com muitas idas e vindas, versões descartadas poluem o contexto. A prática certa é consolidar em um **resumo limpo** apenas as decisões finais, nomes aprovados e regras vigentes, e **iniciar um NOVO chat limpo** com esse resumo!",
        "relic": "Chat longo começou a misturar versões descartadas? Peça um resumo consolidado das decisões atuais e abra um NOVO chat limpo!",
        "relicTitle": "Página em Branco Consolidada",
        "opts": [
            {
                "id": "a",
                "t": "Stay in the same thread and remind Claude in bold uppercase every turn not to use the abandoned pricing tier.",
                "tPt": "Permanecer no mesmo chat e lembrar o Claude em negrito e maiúsculas a cada turno para não usar a faixa de preço abandonada.",
                "ok": False,
                "why": "Ficar repetindo proibições no mesmo chat poluído aumenta ainda mais o ruído e o risco de o modelo puxar o termo descartado."
            },
            {
                "id": "b",
                "t": "Summarize only the finalized decisions, approved product name, pricing, and format rules, then start a fresh chat with that clean summary.",
                "tPt": "Resumir apenas as decisões finalizadas, nome aprovado do produto, preços e regras de formato, e iniciar um novo chat limpo com esse resumo.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Turn off account Memory permanently so Claude stops remembering earlier messages in the current chat.",
                "tPt": "Desligar permanentemente a Memória da conta para que o Claude pare de lembrar mensagens anteriores do chat atual.",
                "ok": False,
                "why": "O problema está no histórico acumulado do chat atual (janela de contexto), não necessariamente na Memory entre chats."
            },
            {
                "id": "d",
                "t": "Keep pushing forward and fix the wrong pricing manually at the end without cleaning up context.",
                "tPt": "Seguir em frente e corrigir o preço errado manualmente no final sem limpar o contexto.",
                "ok": False,
                "why": "Trabalhar em cima de contexto degradado tende a introduzir múltiplos erros sutis em cascata."
            }
        ],
        "tags": ["ccao_f", "domain_3", "skill_3_3"]
    },
    {
        "id": "ccao_q37",
        "terr": "ccao_modelos",
        "sectionNumber": 3,
        "dept": "DOMAIN 3 · CAPABILITY, MODEL & CONTEXT (15%)",
        "skillRef": "Skill 3.3 · Manutenção de Memória",
        "primary": "accuracy",
        "secondary": "finops",
        "weapon": "arrows",
        "sig": "prism",
        "move": "Poda Cirúrgica de Memória",
        "audioId": "ccao_d3_3",
        "audioTitle": "3.3 Contexto, Memória & Anônimo",
        "bossKey": "boss_ccao_d3",
        "enemy": {"name": "Oráculo Descalibrado", "role": "Guardião do Domínio 3", "kind": "colossus", "col": "#FB923C"},
        "requiredSelections": 1,
        "prompt": "Six months ago, a manager moved from the EMEA Retail division to North America Healthcare. Recently, Claude has still been referencing EMEA retail KPIs and euro currency in new chats because those details were saved in Memory. What is the best way to handle this?",
        "promptPt": "Há seis meses, um gerente mudou da divisão de Varejo EMEA para Saúde América do Norte. Recentemente, o Claude ainda tem citado KPIs de varejo EMEA e moeda em euros em novos chats porque esses detalhes foram salvos na Memory. Qual é a melhor forma de lidar com isso?",
        "hint": "A Memory é útil quando atualizada — precisa desligá-la para sempre ou apenas revisar e limpar os itens antigos?",
        "exp": "Manutenção periódica da Memory é uma competência explícita do Domínio 3: revise sua Memory, **edite ou apague as entradas desatualizadas** (EMEA/euro) e mantenha as informações atuais do novo cargo, sem precisar desativar um recurso útil para sempre.",
        "relic": "Memory guarda fatos de cargo ou projeto antigo? Revise e edite/apague os itens obsoletos regularmente!",
        "relicTitle": "Tesoura da Memória Limpa",
        "opts": [
            {
                "id": "a",
                "t": "Review Memory settings, edit or delete the outdated EMEA retail entries, and schedule periodic memory reviews.",
                "tPt": "Revisar as configurações de Memory, editar ou excluir as entradas antigas de varejo EMEA e fazer revisões periódicas da memória.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Disable Memory permanently for all future work.",
                "tPt": "Desativar a Memory permanentemente para todo trabalho futuro.",
                "ok": False,
                "why": "Solução radical desproporcional: basta limpar as entradas desatualizadas para a Memory voltar a ajudar."
            },
            {
                "id": "c",
                "t": "Begin every single future chat with 'Ignore EMEA retail and euros.'",
                "tPt": "Começar todo chat futuro com 'Ignore varejo EMEA e euros.'",
                "ok": False,
                "why": "Corrigir manualmente em toda conversa desperdiça tempo e ainda arrisca vazamento do contexto antigo."
            },
            {
                "id": "d",
                "t": "Delete your Claude account and create a brand-new account.",
                "tPt": "Excluir sua conta Claude e criar uma conta totalmente nova.",
                "ok": False,
                "why": "Exagero absurdo quando você pode editar ou apagar a memória específica em segundos."
            }
        ],
        "tags": ["ccao_f", "domain_3", "skill_3_3"]
    },
    {
        "id": "ccao_q38",
        "terr": "ccao_modelos",
        "sectionNumber": 3,
        "dept": "DOMAIN 3 · CAPABILITY, MODEL & CONTEXT (15%)",
        "skillRef": "Skill 3.3 · Chat Anônimo (Incognito)",
        "primary": "ethics",
        "secondary": "velocity",
        "weapon": "arrows",
        "sig": "prism",
        "move": "Manto do Chat Anônimo",
        "audioId": "ccao_d3_3",
        "audioTitle": "3.3 Contexto, Memória & Anônimo",
        "bossKey": "boss_ccao_d3",
        "enemy": {"name": "Oráculo Descalibrado", "role": "Guardião do Domínio 3", "kind": "colossus", "col": "#FB923C"},
        "requiredSelections": 1,
        "prompt": "A team lead wants to rehearse an unusual, one-off career coaching scenario without saving the chat in her conversation history or letting it influence her account Memory. Which approach works as intended?",
        "promptPt": "Uma líder de equipe quer ensaiar um cenário pontual e incomum de coaching de carreira sem salvar o chat no seu histórico de conversas nem deixar que ele influencie a Memória da sua conta. Qual abordagem funciona como esperado?",
        "hint": "Qual recurso foi feito para manter uma conversa fora do histórico e da Memory — e onde ele está disponível?",
        "exp": "Um **Incognito chat (fora de Projects)** mantém a conversa fora do histórico normal e sem alimentar a Memory! Escrever 'esqueça isso depois' num chat comum não oferece esse controle de plataforma (e vale lembrar: Incognito só existe fora de Projects e continua sujeito à política de retenção!).",
        "relic": "Quer 1 chat fora do histórico e da Memory? Use Incognito chat (disponível fora de Projects) — nunca apenas peça 'esqueça isso'!",
        "relicTitle": "Selo do Modo Anônimo",
        "opts": [
            {
                "id": "a",
                "t": "Start an Incognito chat outside of Projects so it stays out of chat history and does not update Memory.",
                "tPt": "Iniciar um chat anônimo (Incognito) fora de Projects para que fique fora do histórico e não atualize a Memory.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Use a regular chat inside her main Project and add 'Please forget this conversation afterward' at the bottom.",
                "tPt": "Usar um chat normal dentro do seu Project principal e adicionar 'Por favor esqueça esta conversa depois' no final.",
                "ok": False,
                "why": "Um pedido em texto não controla o histórico nem impede a gravação automática na Memory."
            },
            {
                "id": "c",
                "t": "Open an Incognito chat inside her existing team Project so it still inherits Project Knowledge.",
                "tPt": "Abrir um chat anônimo dentro do Project existente da equipe para ainda herdar o Conhecimento do Project.",
                "ok": False,
                "why": "Detalhe oficial do guia v1.1: chats anônimos (Incognito) estão disponíveis apenas FORA de Projects!"
            },
            {
                "id": "d",
                "t": "Use Web Search mode because search chats are never logged in history.",
                "tPt": "Usar o modo Web Search porque chats de busca nunca ficam salvos no histórico.",
                "ok": False,
                "why": "Web Search salva normalmente no histórico como qualquer chat comum."
            }
        ],
        "tags": ["ccao_f", "domain_3", "skill_3_3"]
    },
    {
        "id": "ccao_q39",
        "terr": "ccao_modelos",
        "sectionNumber": 3,
        "dept": "DOMAIN 3 · CAPABILITY, MODEL & CONTEXT (15%)",
        "skillRef": "Skill 3.3 · Isolamento Entre Chats de um Project",
        "primary": "accuracy",
        "secondary": "velocity",
        "weapon": "arrows",
        "sig": "prism",
        "move": "Mapa dos Limites de Contexto",
        "audioId": "ccao_d3_3",
        "audioTitle": "3.3 Contexto, Memória & Anônimo",
        "bossKey": "boss_ccao_d3",
        "enemy": {"name": "Oráculo Descalibrado", "role": "Guardião do Domínio 3", "kind": "colossus", "col": "#FB923C"},
        "requiredSelections": 1,
        "prompt": "A product manager works inside a 'Q4 Launch' Claude Project. Yesterday in Chat A, she worked out a revised launch date and three messaging pillars. Today she opens Chat B inside the same Project and says, 'Draft the customer email using the launch date we agreed on yesterday,' but Claude asks what date she means. Why did this happen, and how should she share key decisions across chats?",
        "promptPt": "Uma gerente de produto trabalha dentro de um Claude Project chamado 'Lançamento Q4'. Ontem, no Chat A, ela definiu uma nova data de lançamento e três pilares de mensagem. Hoje ela abre o Chat B dentro do mesmo Project e diz: 'Redija o e-mail para clientes usando a data de lançamento que combinamos ontem', mas o Claude pergunta qual é a data. Por que isso aconteceu e como ela deve compartilhar decisões-chave entre chats?",
        "hint": "O que os chats de um mesmo Project compartilham — e o que eles NÃO compartilham automaticamente?",
        "exp": "Chats dentro do mesmo Project compartilham as **Instruções** e o **Knowledge** do Project, mas **NÃO leem automaticamente o histórico completo de mensagens de outros chats**! Para que decisões aprovadas fiquem disponíveis em todos os chats futuros, persista o resumo aprovado no **Project Knowledge** (ou passe-o no prompt).",
        "relic": "Chats de um mesmo Project compartilham Instruções e Knowledge — NÃO o histórico de outros chats! Salve decisões finais no Knowledge.",
        "relicTitle": "Ponte do Knowledge Compartilhado",
        "opts": [
            {
                "id": "a",
                "t": "Chats inside a Project share Project Instructions and Knowledge, not each other's full conversation threads; she should save the approved date and pillars into Project Knowledge (or paste a brief summary).",
                "tPt": "Chats dentro de um Project compartilham Instruções e Knowledge do Project, não o histórico completo uns dos outros; ela deve salvar a data e os pilares aprovados no Knowledge do Project (ou colar um resumo curto).",
                "ok": True
            },
            {
                "id": "b",
                "t": "A temporary bug deleted Chat A; she must re-run Chat A using a higher model tier.",
                "tPt": "Um bug temporário apagou o Chat A; ela precisa refazer o Chat A usando um nível de modelo mais alto.",
                "ok": False,
                "why": "Não é bug — é o comportamento esperado de isolamento entre conversas de um Project."
            },
            {
                "id": "c",
                "t": "She should tell Chat B 'Search my other chats inside this Project for yesterday's date' until it finds it.",
                "tPt": "Ela deve dizer ao Chat B 'Busque nos meus outros chats deste Project a data de ontem' até ele encontrar.",
                "ok": False,
                "why": "Persistir decisões aprovadas no Project Knowledge é a prática limpa e confiável para todo o time e futuras conversas."
            },
            {
                "id": "d",
                "t": "She should put every single day's brainstorming into one single thread forever instead of opening new chats.",
                "tPt": "Ela deve colocar todo o brainstorm de todos os dias em uma única conversa para sempre em vez de abrir novos chats.",
                "ok": False,
                "why": "Um chat infinito acumula ruído e sofre context drift."
            }
        ],
        "tags": ["ccao_f", "domain_3", "skill_3_3"]
    },
    {
        "id": "ccao_q40",
        "terr": "ccao_modelos",
        "sectionNumber": 3,
        "dept": "DOMAIN 3 · CAPABILITY, MODEL & CONTEXT (15%)",
        "skillRef": "Skill 3.1 · Múltipla Escolha (Select TWO)",
        "primary": "velocity",
        "secondary": "accuracy",
        "weapon": "lightning",
        "sig": "prism",
        "move": "Combinação de Recursos Certos",
        "audioId": "ccao_d3_1",
        "audioTitle": "3.1 Qual Recurso Usar?",
        "bossKey": "boss_ccao_d3",
        "enemy": {"name": "Oráculo Descalibrado", "role": "Guardião do Domínio 3", "kind": "colossus", "col": "#FB923C"},
        "requiredSelections": 2,
        "prompt": "A finance operations team prepares a monthly variance package that requires (1) computing exact variance percentages from an uploaded 4,000-row ledger CSV and outputting a clean spreadsheet, and (2) ensuring every analyst follows the exact same 5-step monthly commentary procedure. Which TWO Claude capabilities best fit these two needs? (Select TWO.)",
        "promptPt": "Uma equipe de operações financeiras prepara um pacote mensal de variação que exige (1) calcular percentuais exatos de variação a partir de um CSV contábil de 4.000 linhas e gerar uma planilha limpa, e (2) garantir que todo analista siga exatamente o mesmo procedimento mensal de 5 etapas para os comentários. Quais DOIS recursos do Claude atendem melhor a essas duas necessidades? (Selecione DOIS.)",
        "hint": "Necessidade 1 = cálculo exato em CSV + arquivo limpo; Necessidade 2 = mesmo procedimento em 5 etapas para todos os analistas!",
        "exp": "Para cálculo exato em 4.000 linhas e geração de planilha limpa → **Code execution and file creation**. Para padronizar um procedimento multi-etapas repetível por toda a equipe → **Skill**!",
        "relic": "Cálculo exato + gerar arquivo = Code Execution & File Creation · Procedimento repetível de equipe = Skill!",
        "relicTitle": "Par de Ferramentas de Precisão",
        "opts": [
            {
                "id": "a",
                "t": "Code execution and file creation for exact variance calculations and generating the clean spreadsheet.",
                "tPt": "Execução de código e criação de arquivos (Code execution and file creation) para cálculos exatos de variação e geração da planilha limpa.",
                "ok": True
            },
            {
                "id": "b",
                "t": "A reusable Skill encoding the 5-step monthly commentary procedure for all analysts.",
                "tPt": "Uma Skill reutilizável codificando o procedimento mensal de 5 etapas de comentários para todos os analistas.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Web search to verify the company's internal ledger calculations.",
                "tPt": "Web search para verificar os cálculos contábeis internos da empresa.",
                "ok": False,
                "why": "Web search busca páginas públicas da internet, não calcula um CSV contábil interno."
            },
            {
                "id": "d",
                "t": "Personal Memory so each analyst's account learns their own unique commentary structure.",
                "tPt": "Memória pessoal para que a conta de cada analista aprenda sua própria estrutura única de comentário.",
                "ok": False,
                "why": "Memória pessoal cria divergência entre analistas em vez de padronizar o procedimento da equipe."
            },
            {
                "id": "e",
                "t": "Incognito mode so the CSV calculations run faster.",
                "tPt": "Modo anônimo (Incognito) para que os cálculos do CSV rodem mais rápido.",
                "ok": False,
                "why": "Incognito não acelera cálculos nem padroniza procedimentos."
            }
        ],
        "tags": ["ccao_f", "domain_3", "skill_3_1", "multi_select"]
    },

    # =========================================================================
    # DOMAIN 4: WORKFLOW DESIGN AND INTEGRATION (18%) — 14 Questions (ccao_q41..q54)
    # =========================================================================
    {
        "id": "ccao_q41",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.1 · Requisitos Antes do Plano",
        "primary": "velocity",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "anvil",
        "move": "Alicerce dos Requisitos",
        "audioId": "ccao_d4_1",
        "audioTitle": "4.1 Entregas Ponta a Ponta",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 1,
        "prompt": "A VP tells an operations manager: 'Use Claude to put together a plan to modernize our customer onboarding.' No budget, target metrics, timeline, or system constraints have been defined yet. What should the operations manager do FIRST in an end-to-end workflow with Claude?",
        "promptPt": "Uma VP diz a um gerente de operações: 'Use o Claude para montar um plano de modernização do nosso onboarding de clientes.' Ainda não foram definidos orçamento, métricas-alvo, prazo nem restrições de sistemas. O que o gerente de operações deve fazer PRIMEIRO em um fluxo ponta a ponta com o Claude?",
        "hint": "Quando o pedido inicial para um grande plano é vago, você já sai redigindo o plano ou estrutura os requisitos primeiro?",
        "exp": "Em entregas ponta a ponta, começar direto pelo plano sem escopo gera um documento genérico e inútil. O primeiro passo é definir e validar **requisitos, objetivos, restrições, orçamento e critérios de sucesso** (inclusive usando o Claude para ajudar a mapear perguntas-chave para a VP).",
        "relic": "Pedido vago para criar um grande plano? Defina e valide REQUISITOS primeiro — nunca saia redigindo o plano no escuro!",
        "relicTitle": "Planta Baixa de Requisitos",
        "opts": [
            {
                "id": "a",
                "t": "Clarify and confirm requirements first—target outcomes, budget, timeline, constraints, and available data—before drafting the plan.",
                "tPt": "Esclarecer e confirmar os requisitos primeiro — resultados esperados, orçamento, prazo, restrições e dados disponíveis — antes de redigir o plano.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Ask Claude to draft a complete 15-page modernization roadmap immediately using typical SaaS industry budgets.",
                "tPt": "Pedir ao Claude para redigir imediatamente um roadmap completo de 15 páginas usando orçamentos típicos da indústria SaaS.",
                "ok": False,
                "why": "Pular direto para um plano baseado em números 'típicos' inventados produz um entregável desconectado da realidade da empresa."
            },
            {
                "id": "c",
                "t": "Run Claude Research on every competitor's onboarding process before talking to the VP about goals.",
                "tPt": "Rodar Claude Research sobre o onboarding de todos os concorrentes antes de alinhar metas com a VP.",
                "ok": False,
                "why": "Pesquisar sem saber o objetivo, o público ou as restrições desperdiça esforço em direções irrelevantes."
            },
            {
                "id": "d",
                "t": "Create a custom Skill for onboarding planning right away.",
                "tPt": "Criar uma Skill customizada de planejamento de onboarding imediatamente.",
                "ok": False,
                "why": "Ainda nem há um fluxo recorrente definido — primeiro esclareça os requisitos do projeto."
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_1"]
    },
    {
        "id": "ccao_q42",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.1 · Premissas e Cálculos no Plano",
        "primary": "accuracy",
        "secondary": "finops",
        "weapon": "trebuchet",
        "sig": "anvil",
        "move": "Orçamento com Premissas Explícitas",
        "audioId": "ccao_d4_1",
        "audioTitle": "4.1 Entregas Ponta a Ponta",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 1,
        "prompt": "An operations lead is building a staffing plan for a seasonal warehouse surge using Claude. The plan depends on projected order volumes, unit handling time, and overtime cost rates. How should these numerical projections be handled in the deliverable?",
        "promptPt": "Um líder de operações está montando um plano de dimensionamento de equipe para um pico sazonal de armazém usando o Claude. O plano depende de volumes projetados de pedidos, tempo de manuseio por unidade e taxas de hora extra. Como essas projeções numéricas devem ser tratadas na entrega?",
        "hint": "Um plano que depende de números nunca deve usar 'chutes típicos' do modelo — precisa de cálculo real e transparência!",
        "exp": "Quando um plano de negócio se apoia em números, compute os valores usando dados reais e **Code Execution** (em vez de números lembrados ou estimados em texto) e **declare explicitamente todas as premissas (assumptions)** para que os decisores saibam exatamente no que a projeção se baseia.",
        "relic": "Plano apoiado em números? Calcule com dados reais (Code Execution) e explicite TODAS as premissas!",
        "relicTitle": "Livro Aberto de Premissas",
        "opts": [
            {
                "id": "a",
                "t": "Let Claude insert typical retail warehouse handling times from its general knowledge to save time.",
                "tPt": "Deixar o Claude inserir tempos típicos de manuseio de armazéns varejistas a partir do conhecimento geral dele para ganhar tempo.",
                "ok": False,
                "why": "Valores 'típicos' genéricos não refletem o armazém real e quebram a confiabilidade do plano."
            },
            {
                "id": "b",
                "t": "Compute staffing and cost numbers from real historical data using code execution, and explicitly document every assumption behind the forecast.",
                "tPt": "Calcular equipe e custos a partir de dados históricos reais usando execução de código e documentar explicitamente todas as premissas por trás da projeção.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Omit all staffing counts and dollar figures from the plan so leadership cannot question the math.",
                "tPt": "Omitir todas as quantidades de equipe e valores em dinheiro do plano para que a liderança não questione a conta.",
                "ok": False,
                "why": "Um plano de dimensionamento sem números não é acionável."
            },
            {
                "id": "d",
                "t": "Have Claude calculate totals in prose and hide the underlying assumptions in an appendix no one reads.",
                "tPt": "Fazer o Claude calcular os totais em texto corrido e esconder as premissas em um apêndice que ninguém lê.",
                "ok": False,
                "why": "Cálculo em texto corrido é propenso a erro e esconder premissas prejudica decisões executivas."
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_1"]
    },
    {
        "id": "ccao_q43",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.2 · AI-Executed vs. Human-Reviewed vs. Human-Retained",
        "primary": "ethics",
        "secondary": "velocity",
        "weapon": "lightning",
        "sig": "anvil",
        "move": "Selo da Decisão Humana",
        "audioId": "ccao_d4_2",
        "audioTitle": "4.2 Delegação & Portões",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 1,
        "prompt": "A customer billing team is redesigning its dispute-handling workflow into three steps: (1) extracting invoice dates and line items from customer attachments into a standard template, (2) drafting an explanation email to the customer, and (3) approving or denying a $4,500 credit refund. How should these three steps be assigned?",
        "promptPt": "Uma equipe de faturamento está redesenhando seu fluxo de contestação em três etapas: (1) extrair datas e itens de faturas anexadas para um modelo padrão, (2) redigir um e-mail de explicação ao cliente, e (3) aprovar ou negar um reembolso de crédito de US$ 4.500. Como essas três etapas devem ser atribuídas?",
        "hint": "Aplique os 3 rótulos oficiais: mecânico/reversível = AI-executed · comunicação externa importante = Human-reviewed · aprovar/pagar/negar = Human-retained!",
        "exp": "Classificação perfeita do pilar Delegation: Etapa 1 (extração/padronização mecânica e reversível) → **AI-executed**; Etapa 2 (rascunho externo importante ao cliente) → **Human-reviewed**; Etapa 3 (decisão financeira de aprovar/negar US$ 4.500) → **Human-retained** (nunca delegada à IA!).",
        "relic": "Mecânico/reversível = AI-executed · Rascunho externo = Human-reviewed · Aprovar/pagar/negar/pessoas = Human-retained!",
        "relicTitle": "Tríade da Delegação Segura",
        "opts": [
            {
                "id": "a",
                "t": "Step 1: AI-executed; Step 2: Human-reviewed; Step 3: Human-retained.",
                "tPt": "Etapa 1: Executada por IA (AI-executed); Etapa 2: Revisada por humano (Human-reviewed); Etapa 3: Retida por humano (Human-retained).",
                "ok": True
            },
            {
                "id": "b",
                "t": "Step 1: Human-retained; Step 2: AI-executed (auto-sent); Step 3: AI-executed under a $5,000 threshold.",
                "tPt": "Etapa 1: Retida por humano; Etapa 2: Executada por IA (envio automático); Etapa 3: Executada por IA abaixo de um limite de US$ 5.000.",
                "ok": False,
                "why": "Inverte tudo! Aprovações financeiras e envios externos críticos não devem rodar sem julgamento/revisão humana."
            },
            {
                "id": "c",
                "t": "All three steps: Human-retained, because billing involves money.",
                "tPt": "Todas as três etapas: Retidas por humano, porque faturamento envolve dinheiro.",
                "ok": False,
                "why": "Recusar o uso seguro da IA na etapa mecânica e no rascunho revisado desperdiça o ganho de produtividade."
            },
            {
                "id": "d",
                "t": "All three steps: AI-executed with a monthly spot-check.",
                "tPt": "Todas as três etapas: Executadas por IA com checagem mensal por amostragem.",
                "ok": False,
                "why": "Auto-aprovar reembolsos e auto-enviar comunicações sem revisão prévia é delegação excessiva (over-delegation)."
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_2"]
    },
    {
        "id": "ccao_q44",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.2 · Portão Colapsado (Collapsed Gate)",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "lightning",
        "sig": "anvil",
        "move": "Restauração do Portão Humano",
        "audioId": "ccao_d4_2",
        "audioTitle": "4.2 Delegação & Portões",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 1,
        "prompt": "A support team's official policy requires human review of every Claude-drafted customer reply before sending. However, audit logs show agents approve 50 drafts in under 4 minutes—averaging 4 seconds per email—without editing or checking account details, and two billing errors recently reached customers. What is happening, and what is the right fix?",
        "promptPt": "A política oficial de uma equipe de suporte exige revisão humana de toda resposta redigida pelo Claude antes do envio. Porém, logs de auditoria mostram que os atendentes aprovam 50 rascunhos em menos de 4 minutos — média de 4 segundos por e-mail — sem editar nem conferir os dados da conta, e dois erros de cobrança chegaram a clientes. O que está acontecendo e qual é a correção certa?",
        "hint": "No papel existe revisão humana, mas na prática virou 'carimbo automático' (rubber-stamping). Como a prova chama isso?",
        "exp": "Este é o clássico **Collapsed Gate (Portão de Revisão Colapsado)**: a revisão humana existe formalmente, mas a sobrecarga ou o hábito fez os revisores aprovarem sem ler! A solução é restaurar a efetividade do portão (reduzir carga/exigir checagem de campos-chave, checklist objetivo ou reservar revisão profunda para casos de impacto).",
        "relic": "Revisores clicando 'Aprovar' em 4 segundos sem ler? Isso é um COLLAPSED GATE — restaure a revisão real!",
        "relicTitle": "Guarda do Portão Ativo",
        "opts": [
            {
                "id": "a",
                "t": "It is a collapsed review gate (rubber-stamping); restore meaningful review by fixing workload/incentives and adding concrete verification checkpoints (such as checking amounts and account terms).",
                "tPt": "É um portão de revisão colapsado (carimbo automático); restaure uma revisão real ajustando carga/incentivos e adicionando checkpoints concretos de verificação (como conferir valores e termos da conta).",
                "ok": True
            },
            {
                "id": "b",
                "t": "The human-in-the-loop requirement is already satisfied because agents clicked Approve on every message.",
                "tPt": "A exigência de humano no loop já está satisfeita porque os atendentes clicaram em Aprovar em todas as mensagens.",
                "ok": False,
                "why": "Clicar em 'Aprovar' em 4 segundos sem ler não oferece proteção real."
            },
            {
                "id": "c",
                "t": "Remove the human review step altogether since agents are not reading the drafts anyway.",
                "tPt": "Remover totalmente a etapa de revisão humana já que os atendentes não estão lendo os rascunhos mesmo.",
                "ok": False,
                "why": "Erros de cobrança já chegaram aos clientes — remover a revisão agravaria ainda mais o dano."
            },
            {
                "id": "d",
                "t": "Switch to a more capable model so agents can safely keep approving emails in 4 seconds.",
                "tPt": "Trocar para um modelo mais capaz para que os atendentes possam continuar aprovando e-mails com segurança em 4 segundos.",
                "ok": False,
                "why": "Nenhum modelo elimina 100% dos erros nem substitui um portão humano funcional em comunicações de cobrança."
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_2"]
    },
    {
        "id": "ccao_q45",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.2 · Delegação por Efeito Halo (Halo Delegation)",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "arrows",
        "sig": "anvil",
        "move": "Freio da Delegação Halo",
        "audioId": "ccao_d4_2",
        "audioTitle": "4.2 Delegação & Portões",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 1,
        "prompt": "An HR operations team sees great results using Claude to format interview notes into structured summaries (Step A). Impressed by its accuracy on Step A, the manager proposes letting Claude automatically score and reject applicants without human review in Step B. What risk does this represent?",
        "promptPt": "Uma equipe de operações de RH vê ótimos resultados usando o Claude para formatar notas de entrevistas em resumos estruturados (Etapa A). Impressionado com a precisão na Etapa A, o gerente propõe deixar o Claude pontuar e rejeitar candidatos automaticamente sem revisão humana na Etapa B. Qual risco isso representa?",
        "hint": "Assumir que a IA pode fazer a Etapa B crítica (decidir sobre pessoas) só porque foi bem na Etapa A segura!",
        "exp": "Isso é **Halo Delegation (Delegação por Efeito Halo)**: estender a delegação para uma etapa irreversível e de alto risco sobre pessoas (rejeição de candidatos) apenas porque uma etapa anterior de baixo risco (resumir notas) funcionou bem. Cada etapa precisa ser avaliada pelos seus próprios riscos, reversibilidade e responsabilidade!",
        "relic": "Delegar a Etapa B crítica só porque a Etapa A foi ótima = HALO DELEGATION! Avalie cada etapa pelo seu próprio risco.",
        "relicTitle": "Escudo Anti-Halo",
        "opts": [
            {
                "id": "a",
                "t": "Halo delegation—assuming success on a low-risk formatting step justifies automating a high-stakes, irreversible people decision without independent risk evaluation.",
                "tPt": "Delegação halo (Halo delegation) — presumir que o sucesso em uma etapa segura de formatação justifica automatizar uma decisão irreversível de alto impacto sobre pessoas sem avaliar o risco próprio dela.",
                "ok": True
            },
            {
                "id": "b",
                "t": "A harmless productivity expansion, because summarizing notes and rejecting candidates use the same underlying skills.",
                "tPt": "Uma expansão inofensiva de produtividade, porque resumir notas e rejeitar candidatos usam as mesmas habilidades.",
                "ok": False,
                "why": "Resumir notas é reversível e mecânico; rejeitar candidatos é uma decisão de alto impacto com riscos legais e de viés."
            },
            {
                "id": "c",
                "t": "Context drift, because the same chat is being used for both Step A and Step B.",
                "tPt": "Desvio de contexto (Context drift), porque o mesmo chat está sendo usado para as etapas A e B.",
                "ok": False,
                "why": "Mesmo em chats separados, automatizar rejeição de candidatos por efeito halo continua sendo delegação inadequada."
            },
            {
                "id": "d",
                "t": "A model-tier issue that disappears once the team upgrades to the highest model tier.",
                "tPt": "Um problema de nível de modelo que desaparece quando a equipe sobe para o modelo mais alto.",
                "ok": False,
                "why": "Decisões finais sobre pessoas são retidas por humanos independentemente do nível do modelo."
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_2"]
    },
    {
        "id": "ccao_q46",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.3 · Fluxo Repetível Compartilhado",
        "primary": "velocity",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "anvil",
        "move": "Padronização de Equipe",
        "audioId": "ccao_d4_3",
        "audioTitle": "4.3 Fluxos Repetíveis",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 1,
        "prompt": "Five client delivery managers each use Claude to produce monthly executive health reports, but every manager uses personal prompts from their own chat history. As a result, clients receive wildly different formats, metrics, and tones. What is the best way to make this workflow consistent across the team?",
        "promptPt": "Cinco gerentes de entrega a clientes usam o Claude para produzir relatórios mensais executivos de saúde da conta, mas cada um usa prompts pessoais do próprio histórico de chat. Como resultado, os clientes recebem formatos, métricas e tons totalmente diferentes. Qual é a melhor forma de tornar esse fluxo consistente na equipe?",
        "hint": "O que permite que TODOS da equipe rodem o mesmo processo padronizado e saiam com o mesmo padrão de qualidade?",
        "exp": "Para eliminar variações entre pessoas, centralize o fluxo em um **Project compartilhado** (com instruções e referências oficiais) + uma **Skill** padronizando o procedimento + um breve **guia de execução** e um **dono responsável (owner)** pela manutenção!",
        "relic": "Cada pessoa da equipe entrega um formato diferente? Padronize com Project compartilhado + Skill + Guia + Dono!",
        "relicTitle": "Engrenagem do Fluxo Compartilhado",
        "opts": [
            {
                "id": "a",
                "t": "Build a shared Claude Project with standardized Knowledge/Instructions, package the recurring procedure as a reusable Skill, provide a short run guide, and assign an owner.",
                "tPt": "Construir um Claude Project compartilhado com Knowledge/Instruções padronizados, empacotar o procedimento recorrente em uma Skill reutilizável, fornecer um guia curto de execução e definir um dono.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Ask each manager to spend more time refining their own personal prompts individually.",
                "tPt": "Pedir que cada gerente gaste mais tempo refinando seus próprios prompts pessoais individualmente.",
                "ok": False,
                "why": "Cinco prompts pessoais ainda geram cinco formatos diferentes e não escalam quando entra gente nova."
            },
            {
                "id": "c",
                "t": "Have the best-performing manager export their chat transcripts and email them as inspiration.",
                "tPt": "Fazer o gerente de melhor desempenho exportar suas transcrições de chat e enviá-las por e-mail como inspiração.",
                "ok": False,
                "why": "Enviar histórico de chat não cria configuração compartilhada, versionável ou fácil de manter."
            },
            {
                "id": "d",
                "t": "Require all five managers to share one personal Claude login so Memory stays identical.",
                "tPt": "Exigir que todos os cinco gerentes compartilhem um único login pessoal do Claude para a Memória ficar idêntica.",
                "ok": False,
                "why": "Compartilhar credenciais pessoais viola segurança e governança básica!"
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_3"]
    },
    {
        "id": "ccao_q47",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.3 · Execução em Paralelo (Parallel Run)",
        "primary": "velocity",
        "secondary": "accuracy",
        "weapon": "arrows",
        "sig": "anvil",
        "move": "Transição Medida em Paralelo",
        "audioId": "ccao_d4_3",
        "audioTitle": "4.3 Fluxos Repetíveis",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 1,
        "prompt": "A finance operations lead has finished building a new Claude Project and Skill to automate first drafts of monthly client billing narratives. Leadership asks when they can retire the legacy manual process. What is the recommended rollout strategy?",
        "promptPt": "Uma líder de operações financeiras terminou de construir um novo Claude Project e uma Skill para gerar os primeiros rascunhos das narrativas mensais de faturamento de clientes. A liderança pergunta quando podem aposentar o processo manual antigo. Qual é a estratégia de implantação recomendada?",
        "hint": "Você desliga o processo legado no dia 1 ou compara os dois rodando juntos primeiro?",
        "exp": "Antes de aposentar um processo de negócio estabelecido, execute o novo fluxo **em paralelo (parallel run)** com o processo legado por um ciclo/período definido, medindo precisão, tempo economizado e taxa de retrabalho — só depois faça a virada completa.",
        "relic": "Novo fluxo pronto? Faça PARALLEL RUN ao lado do processo antigo e meça qualidade antes de desligar o legado!",
        "relicTitle": "Ponte do Parallel Run",
        "opts": [
            {
                "id": "a",
                "t": "Retire the legacy manual process immediately on day one so the team fully commits to Claude.",
                "tPt": "Aposentar o processo manual legado imediatamente no dia 1 para a equipe se comprometer totalmente com o Claude.",
                "ok": False,
                "why": "Virada 'big bang' no dia 1 sem medição expõe faturamento de clientes a falhas não detectadas."
            },
            {
                "id": "b",
                "t": "Run the new Claude workflow in parallel alongside the legacy process, compare output quality and time metrics, refine gaps, and then transition.",
                "tPt": "Rodar o novo fluxo com Claude em paralelo ao processo legado, comparar métricas de qualidade e tempo, ajustar lacunas e só então fazer a transição.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Keep both processes running permanently forever so you never have to choose.",
                "tPt": "Manter os dois processos rodando permanentemente para sempre para nunca ter que escolher.",
                "ok": False,
                "why": "Dobrar o trabalho para sempre anula o ganho de produtividade; o parallel run é uma fase medida de validação."
            },
            {
                "id": "d",
                "t": "Ask Claude to estimate how much faster the new workflow is and use that estimate to retire the old process today.",
                "tPt": "Pedir ao Claude para estimar o quanto o novo fluxo é mais rápido e usar essa estimativa para aposentar o processo antigo hoje.",
                "ok": False,
                "why": "Decisões operacionais precisam de evidência real medida, não estimativa gerada pela IA."
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_3"]
    },
    {
        "id": "ccao_q48",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.3 · Passagem de Bastão (Hand-Off)",
        "primary": "velocity",
        "secondary": "finops",
        "weapon": "arrows",
        "sig": "anvil",
        "move": "Bastão Documentado",
        "audioId": "ccao_d4_3",
        "audioTitle": "4.3 Fluxos Repetíveis",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 1,
        "prompt": "A senior analyst who built a weekly competitive-intelligence workflow in Claude is transferring to another department next month. What should she leave behind so her replacement can run and maintain the workflow reliably?",
        "promptPt": "Uma analista sênior que construiu um fluxo semanal de inteligência competitiva no Claude vai mudar de departamento no mês que vem. O que ela deve deixar pronto para que seu substituto consiga executar e manter o fluxo com confiabilidade?",
        "hint": "O que um colega novo precisa para rodar E manter um fluxo de forma independente — histórico solto de chat ou setup documentado com dono?",
        "exp": "Uma passagem de bastão (hand-off) profissional exige: (1) **configuração compartilhada** (Project/Knowledge/Skill), (2) **guia curto de execução (run guide)** com entradas esperadas e checklist de verificação, e (3) **definição clara do novo dono (owner)** responsável por atualizar fontes quando mudarem.",
        "relic": "Passagem de bastão (hand-off) = setup compartilhado + guia de execução (run guide) + dono definido — NUNCA só mandar o histórico de chats!",
        "relicTitle": "Manual da Passagem de Bastão",
        "opts": [
            {
                "id": "a",
                "t": "A folder containing screenshots of her last 20 chat conversations.",
                "tPt": "Uma pasta contendo prints das suas últimas 20 conversas no chat.",
                "ok": False,
                "why": "Prints de chats antigos não ensinam como manter fontes, quais verificações fazer nem dão acesso ao setup."
            },
            {
                "id": "b",
                "t": "The shared Project and Skill configuration, a concise run guide covering required inputs and verification checks, and explicit ownership transfer for ongoing updates.",
                "tPt": "A configuração compartilhada do Project e da Skill, um guia conciso de execução cobrindo entradas necessárias e checagens de verificação, e a transferência explícita de propriedade (owner) para atualizações contínuas.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Her personal account Memory exported into a text file.",
                "tPt": "Sua Memória pessoal exportada em um arquivo de texto.",
                "ok": False,
                "why": "Memória pessoal não substitui Project compartilhado, Skill nem guia operacional."
            },
            {
                "id": "d",
                "t": "A single sticky note saying 'Just ask Claude for the weekly competitor update.'",
                "tPt": "Um único lembrete dizendo 'É só pedir ao Claude a atualização semanal de concorrentes.'",
                "ok": False,
                "why": "Sem configuração compartilhada e checklist, a qualidade desmorona na primeira semana."
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_3"]
    },
    {
        "id": "ccao_q49",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.4 · Explicar Claude a Stakeholders",
        "primary": "ethics",
        "secondary": "finops",
        "weapon": "arrows",
        "sig": "anvil",
        "move": "Comunicação Transparente com Evidência",
        "audioId": "ccao_d4_4",
        "audioTitle": "4.4 Explicar Claude à Equipe",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 1,
        "prompt": "A client services director is explaining a new Claude-assisted quarterly review workflow to skeptical executive stakeholders who are unfamiliar with AI. Which description sets the most accurate and trustworthy expectations?",
        "promptPt": "Um diretor de atendimento a clientes está explicando um novo fluxo de revisão trimestral assistido pelo Claude para executivos céticos que não conhecem IA. Qual descrição define as expectativas mais precisas e confiáveis?",
        "hint": "Fórmula vencedora para stakeholders: O que o Claude faz + O que o humano confere + Evidência real (sem exagerar '100% automático' nem esconder limites)!",
        "exp": "Stakeholders confiam em transparência concreta: explique exatamente qual etapa o Claude acelera, qual verificação humana garante a precisão antes da entrega e mostre evidências reais do piloto — sem prometer automação total nem usar jargão de engenharia.",
        "relic": "Explicando Claude para stakeholders? Diga: (1) o que o Claude faz, (2) o que o humano checa e (3) evidência real — NUNCA '100% automatizado'!",
        "relicTitle": "Carta da Transparência Executiva",
        "opts": [
            {
                "id": "a",
                "t": "'Our quarterly reviews are now 100% automated by Claude, eliminating human review time and guaranteeing zero factual errors.'",
                "tPt": "'Nossas revisões trimestrais agora são 100% automatizadas pelo Claude, eliminando tempo de revisão humana e garantindo zero erros factuais.'",
                "ok": False,
                "why": "Exagero perigoso! Prometer zero erros e automação total quebra a confiança assim que surgir a primeira imprecisão."
            },
            {
                "id": "b",
                "t": "'Claude compiles the initial draft from our verified metrics and approved templates, cutting prep time by 35% in our pilot, while account leads verify every figure and own all client recommendations before delivery.'",
                "tPt": "'O Claude compila o rascunho inicial a partir das nossas métricas verificadas e templates aprovados, reduzindo o tempo de preparo em 35% no piloto, enquanto os líderes de conta verificam cada número e assumem todas as recomendações antes da entrega.'",
                "ok": True
            },
            {
                "id": "c",
                "t": "'Claude uses transformer attention weights and next-token probability distributions to synthesize tokens across a large context window.'",
                "tPt": "'O Claude usa pesos de atenção de transformers e distribuições de probabilidade de próximo token para sintetizar tokens em uma grande janela de contexto.'",
                "ok": False,
                "why": "Jargão técnico de engenharia não ajuda executivos de negócio a entender riscos, benefícios e controles."
            },
            {
                "id": "d",
                "t": "'Claude is just a fancy spell-checker, so we barely use it for anything important.'",
                "tPt": "'O Claude é apenas um corretor ortográfico chique, então mal o usamos para algo importante.'",
                "ok": False,
                "why": "Subestimar demais também distorce a realidade e impede a equipe de governar e aproveitar o uso real."
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_4"]
    },
    {
        "id": "ccao_q50",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.4 · Educando Colegas Iniciantes",
        "primary": "accuracy",
        "secondary": "ethics",
        "weapon": "arrows",
        "sig": "anvil",
        "move": "Desmistificação Clara de IA",
        "audioId": "ccao_d4_4",
        "audioTitle": "4.4 Explicar Claude à Equipe",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 1,
        "prompt": "A colleague who is brand new to AI says, 'I love Claude because it's like an encyclopedia that always knows the right answer, so I paste its statistics straight into my client decks.' What is the most helpful way to explain how Claude actually works?",
        "promptPt": "Um colega iniciante em IA diz: 'Adoro o Claude porque ele é como uma enciclopédia que sempre sabe a resposta certa, então eu colo as estatísticas dele direto nas minhas apresentações de clientes.' Qual é a forma mais útil de explicar como o Claude realmente funciona?",
        "hint": "Como explicar em linguagem simples (sem assustar nem usar jargão técnico) por que ele é ótimo rascunhando mas exige checagem de fatos?",
        "exp": "Explicar em linguagem acessível que o Claude gera respostas plausíveis com base em padrões (não é um banco de dados infalível) — sendo excelente para estruturar, redigir e trabalhar sobre documentos que você fornece, mas exigindo sempre checagem independente de estatísticas e citações — protege o colega e o cliente sem desencorajar o uso.",
        "relic": "Para iniciantes: explique sem jargão que Claude gera texto plausível (não é enciclopédia infalível) — ótimo sobre suas fontes, sempre checando fatos!",
        "relicTitle": "Bússola da Fluência em IA",
        "opts": [
            {
                "id": "a",
                "t": "Explain in plain terms that Claude generates plausible text rather than looking up verified facts like a database—so it excels at drafting and analyzing sources you provide, while statistics and citations always need independent verification.",
                "tPt": "Explicar em termos simples que o Claude gera texto plausível em vez de consultar fatos verificados como um banco de dados — então ele brilha redigindo e analisando fontes que você fornece, enquanto estatísticas e citações sempre exigem verificação independente.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Tell him to stop using Claude completely until he completes a machine learning engineering course.",
                "tPt": "Dizer a ele para parar de usar o Claude totalmente até concluir um curso de engenharia de machine learning.",
                "ok": False,
                "why": "Desproporcional e desencorajador — usar Claude com segurança não exige formação em engenharia."
            },
            {
                "id": "c",
                "t": "Tell him that as long as he asks Claude 'Are you sure?' afterward, pasting statistics straight into client decks is fine.",
                "tPt": "Dizer a ele que, contanto que pergunte ao Claude 'Você tem certeza?' depois, colar estatísticas direto nos slides de clientes está tranquilo.",
                "ok": False,
                "why": "Perpetua exatamente a armadilha da autoverificação!"
            },
            {
                "id": "d",
                "t": "Agree that Claude is an encyclopedia for facts before last year, so only recent numbers need checking.",
                "tPt": "Concordar que o Claude é uma enciclopédia para fatos anteriores ao ano passado, então apenas números recentes precisam ser checados.",
                "ok": False,
                "why": "Modelos também podem alucinar fatos e citações antigos — todo número crítico precisa de verificação na fonte."
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_4"]
    },
    {
        "id": "ccao_q51",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.2 · Quando Escalar para Engenheiros/Architects",
        "primary": "velocity",
        "secondary": "ethics",
        "weapon": "trebuchet",
        "sig": "anvil",
        "move": "Fronteira Negócio vs. Engenharia",
        "audioId": "ccao_d4_2",
        "audioTitle": "4.2 Delegação & Portões",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 1,
        "prompt": "An operations analyst built a great manual Claude Project workflow to triage 15 partner inquiries per day. Now the company wants to process 25,000 automated webhook events per hour directly inside its production ERP with audit logging and 99.9% uptime SLAs. What should the operations analyst recommend?",
        "promptPt": "Um analista de operações construiu um ótimo fluxo manual em um Claude Project para triar 15 solicitações de parceiros por dia. Agora a empresa quer processar 25.000 eventos automatizados de webhook por hora diretamente dentro do ERP de produção com logs de auditoria e SLA de 99,9% de disponibilidade. O que o analista de operações deve recomendar?",
        "hint": "25.000 webhooks/hora no ERP de produção com SLA 99,9% ainda é caso de claude.ai/Project ou hora de envolver Engenharia/Developer/Architect?",
        "exp": "Reconhecer os limites do uso sem código (claude.ai Projects/Skills) faz parte da maturidade CCAO-F! Processar 25.000 eventos/hora em ERP de produção com SLA exige integração via API e arquitetura de software — o analista deve entregar os requisitos/critérios validados no piloto para o time de Engenharia/Desenvolvedores/Arquitetos.",
        "relic": "Saiu da produtividade no claude.ai para integração automática de alto volume no ERP com SLA? Envolva Engenharia/Developers levando os requisitos validados!",
        "relicTitle": "Ponte com a Engenharia",
        "opts": [
            {
                "id": "a",
                "t": "Hand off the validated rules, examples, and quality criteria from the pilot to engineering/developers to design a proper API-based production integration.",
                "tPt": "Entregar as regras validadas, exemplos e critérios de qualidade do piloto para a equipe de engenharia/desenvolvedores desenhar uma integração de produção via API adequada.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Hire 50 temporary staff to copy-paste 25,000 webhook payloads per hour into the Claude Project.",
                "tPt": "Contratar 50 temporários para copiar e colar 25.000 payloads de webhook por hora no Claude Project.",
                "ok": False,
                "why": "Inviável operacionalmente e propenso a erros humanos."
            },
            {
                "id": "c",
                "t": "Upgrade the Claude Project to a higher model tier so it handles 25,000 webhooks per hour automatically.",
                "tPt": "Subir o Claude Project para um nível de modelo mais alto para ele processar 25.000 webhooks por hora automaticamente.",
                "ok": False,
                "why": "Trocar o modelo no claude.ai não cria integração automática de webhook no ERP nem SLA de produção."
            },
            {
                "id": "d",
                "t": "Turn on a Gmail Connector and forward all 25,000 ERP events per hour to the analyst's inbox.",
                "tPt": "Ativar um Conector do Gmail e encaminhar todos os 25.000 eventos por hora do ERP para a caixa de entrada do analista.",
                "ok": False,
                "why": "Gambiarras por e-mail quebrariam a caixa de entrada e violariam requisitos de produção e auditoria."
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_2"]
    },
    {
        "id": "ccao_q52",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.1 · Combinando Fontes Internas e Externas",
        "primary": "accuracy",
        "secondary": "velocity",
        "weapon": "trebuchet",
        "sig": "anvil",
        "move": "Síntese Ponta a Ponta",
        "audioId": "ccao_d4_1",
        "audioTitle": "4.1 Entregas Ponta a Ponta",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 1,
        "prompt": "A business strategist needs to deliver an expansion recommendation combining (1) recent external regulatory changes in Brazil and Mexico, (2) internal historical margin data from a 2,500-row spreadsheet, and (3) a sequenced 6-month executive roadmap. What is the strongest end-to-end Claude workflow?",
        "promptPt": "Um estrategista de negócios precisa entregar uma recomendação de expansão combinando (1) mudanças regulatórias externas recentes no Brasil e México, (2) dados internos históricos de margem de uma planilha de 2.500 linhas, e (3) um roadmap executivo sequenciado de 6 meses. Qual é o fluxo ponta a ponta mais forte com o Claude?",
        "hint": "Combine cada ferramenta certa na ordem certa: requisitos → Research externo citado → Code Execution na planilha → plano executivo revisado!",
        "exp": "Um fluxo ponta a ponta bem desenhado alinha cada etapa à capacidade certa: (1) confirmar escopo e critérios, (2) usar **Research** para levantar mudanças regulatórias recentes com citações verificadas, (3) usar **Code Execution** para calcular margens exatas na planilha interna explicitando premissas, e (4) sintetizar o roadmap executivo após validar as etapas anteriores.",
        "relic": "Fluxo ponta a ponta = Requisitos → Research citado (externo) → Code Execution (dados internos) → Plano executivo revisado!",
        "relicTitle": "Orquestra de Entregas",
        "opts": [
            {
                "id": "a",
                "t": "Define decision criteria first, use Research for cited regulatory updates, use code-executed analysis on the margin spreadsheet with verified logic, then draft and verify the 6-month executive roadmap.",
                "tPt": "Definir critérios de decisão primeiro, usar Research para atualizações regulatórias citadas, usar análise por execução de código na planilha de margem com lógica verificada e depois redigir e validar o roadmap executivo de 6 meses.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Upload the spreadsheet and ask for the entire regulatory analysis, margin calculations in prose, and 6-month roadmap in one single prompt.",
                "tPt": "Subir a planilha e pedir toda a análise regulatória, cálculos de margem em texto corrido e roadmap de 6 meses em um único prompt.",
                "ok": False,
                "why": "Mistura fontes externas não pesquisadas, aritmética em prosa propensa a erro e entrega gigante sem checkpoints."
            },
            {
                "id": "c",
                "t": "Skip the internal margin spreadsheet and build the roadmap purely from external web trends.",
                "tPt": "Pular a planilha interna de margens e construir o roadmap apenas com tendências externas da web.",
                "ok": False,
                "why": "Ignorar dados financeiros internos torna a recomendação de expansão irrealista."
            },
            {
                "id": "d",
                "t": "Run Research on internal company margins and use built-in model knowledge for recent Brazilian regulations.",
                "tPt": "Rodar Research sobre margens internas da empresa e usar o conhecimento interno do modelo para regulações brasileiras recentes.",
                "ok": False,
                "why": "Inverte exatamente qual fonte é interna (planilha + código) e qual é externa recente (Research)."
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_1"]
    },
    {
        "id": "ccao_q53",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.2 · Critérios de Delegação (Select TWO)",
        "primary": "ethics",
        "secondary": "velocity",
        "weapon": "lightning",
        "sig": "anvil",
        "move": "Critérios da Delegação Responsável",
        "audioId": "ccao_d4_2",
        "audioTitle": "4.2 Delegação & Portões",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 2,
        "prompt": "A department head is auditing which workflow steps can safely be AI-executed versus retained by humans. Which TWO steps should be classified as HUMAN-RETAINED rather than AI-executed? (Select TWO.)",
        "promptPt": "Um chefe de departamento está auditando quais etapas de fluxo podem ser executadas pela IA com segurança versus retidas por humanos. Quais DUAS etapas devem ser classificadas como RETIDAS POR HUMANO (Human-retained) em vez de executadas pela IA? (Selecione DUAS.)",
        "hint": "Etapas que envolvem aprovar pagamentos, negar benefícios ou tomar decisões disciplinares/sobre pessoas pertencem SEMPRE ao humano!",
        "exp": "Decisões de alto impacto e baixa reversibilidade sobre pessoas, elegibilidade, dinheiro ou disciplina — como decidir demissão/medida disciplinar e aprovar/negar reembolso ou exceção de crédito — devem permanecer **Human-retained**. Já padronizar atas, agrupar feedback interno e formatar tabelas são boas candidatas a AI-executed / Human-reviewed.",
        "relic": "Aprovar/pagar/negar e decisões disciplinares ou de contratação = sempre HUMAN-RETAINED!",
        "relicTitle": "Duplo Selo Human-Retained",
        "opts": [
            {
                "id": "a",
                "t": "Deciding whether to place an employee on formal disciplinary probation.",
                "tPt": "Decidir se um colaborador será colocado em período probatório disciplinar formal.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Approving or denying a customer's disputed insurance claim payout.",
                "tPt": "Aprovar ou negar o pagamento de um sinistro de seguro contestado por um cliente.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Reformatting rough internal meeting notes into a standardized bullet template.",
                "tPt": "Reformatar notas internas brutas de reunião em um modelo padronizado de tópicos.",
                "ok": False,
                "why": "Tarefa mecânica, interna e facilmente reversível — ótima candidata para AI-executed."
            },
            {
                "id": "d",
                "t": "Clustering 200 anonymous internal workshop sticky notes by topic.",
                "tPt": "Agrupar 200 post-its anônimos de um workshop interno por tema.",
                "ok": False,
                "why": "Baixo risco e reversível — ideal para AI-executed com revisão leve."
            },
            {
                "id": "e",
                "t": "Generating an initial internal glossary of acronyms from a company handbook.",
                "tPt": "Gerar um glossário interno inicial de siglas a partir do manual da empresa.",
                "ok": False,
                "why": "Rascunho interno de baixo impacto — ótimo para IA com checagem humana simples."
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_2", "multi_select"]
    },
    {
        "id": "ccao_q54",
        "terr": "ccao_fluxos",
        "sectionNumber": 4,
        "dept": "DOMAIN 4 · WORKFLOW DESIGN & INTEGRATION (18%)",
        "skillRef": "Skill 4.3 · Múltipla Escolha (Select TWO)",
        "primary": "velocity",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "anvil",
        "move": "Pilares do Fluxo Sustentável",
        "audioId": "ccao_d4_3",
        "audioTitle": "4.3 Fluxos Repetíveis",
        "bossKey": "boss_ccao_d4",
        "enemy": {"name": "Hidra da Delegação Cega", "role": "Guardiã do Domínio 4", "kind": "hydra", "col": "#E06C43"},
        "requiredSelections": 2,
        "prompt": "A team lead wants to scale a successful personal Claude workflow so eight teammates can run it every month with consistent results and clear accountability. Which TWO actions are essential to make the workflow repeatable and sustainable? (Select TWO.)",
        "promptPt": "Um líder de equipe quer escalar um fluxo pessoal bem-sucedido no Claude para que oito colegas consigam executá-lo todo mês com resultados consistentes e responsabilidade clara. Quais DUAS ações são essenciais para tornar o fluxo repetível e sustentável? (Selecione DUAS.)",
        "hint": "Pense nos 4 pilares de um fluxo repetível: setup compartilhado (Project/Skill), run guide, dono nomeado (owner) e validação em paralelo!",
        "exp": "Um fluxo repetível que sobrevive em equipe precisa de **configuração compartilhada (Project/Skill) + guia de execução** e de um **dono nomeado (owner)** responsável por atualizar referências e monitorar qualidade (além de testar em paralelo antes de aposentar o processo antigo).",
        "relic": "Fluxo de equipe sustentável = configuração compartilhada com run guide + dono nomeado para manter a qualidade!",
        "relicTitle": "Pilar Duplo da Repetibilidade",
        "opts": [
            {
                "id": "a",
                "t": "Package the workflow in a shared Project and Skill accompanied by a concise run guide detailing required inputs and review checks.",
                "tPt": "Empacotar o fluxo em um Project compartilhado e uma Skill acompanhados de um guia conciso de execução detalhando entradas necessárias e checagens de revisão.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Assign a named owner responsible for maintaining Knowledge files, updating the Skill when rules change, and tracking output quality.",
                "tPt": "Designar um dono nomeado (owner) responsável por manter os arquivos de Knowledge, atualizar a Skill quando regras mudarem e acompanhar a qualidade das saídas.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Encourage all eight teammates to customize their own private instructions differently each month.",
                "tPt": "Incentivar todos os oito colegas a personalizarem suas próprias instruções privadas de forma diferente a cada mês.",
                "ok": False,
                "why": "Instruções privadas divergentes destroem a consistência da equipe."
            },
            {
                "id": "d",
                "t": "Remove all human review steps once the shared Project is created.",
                "tPt": "Remover todas as etapas de revisão humana assim que o Project compartilhado for criado.",
                "ok": False,
                "why": "Padronizar o fluxo melhora consistência, mas nunca elimina revisão humana em entregas relevantes."
            },
            {
                "id": "e",
                "t": "Share only the team lead's past chat transcripts without setting up a shared workspace.",
                "tPt": "Compartilhar apenas as transcrições de chat passadas do líder sem montar um espaço compartilhado.",
                "ok": False,
                "why": "Transcrições antigas não funcionam como fluxo repetível governado."
            }
        ],
        "tags": ["ccao_f", "domain_4", "skill_4_3", "multi_select"]
    },
]
