# -*- coding: utf-8 -*-
"""Original scenario-based bilingual (EN/PT) practice questions for CCAO-F v1.1:
Domain 5: Configuration and Knowledge Management (12 questions, 15% weight)
Domain 6: Responsible Use, Data Protection, and Governance (14 questions, 17% weight)
Includes realistic single-select and multi-select ('Select TWO') exam items.
"""

QUESTIONS_D5_D6 = [
    # =========================================================================
    # DOMAIN 5: CONFIGURATION AND KNOWLEDGE MANAGEMENT (15%) — 12 Questions (ccao_q55..q66)
    # =========================================================================
    {
        "id": "ccao_q55",
        "terr": "ccao_projetos",
        "sectionNumber": 5,
        "dept": "DOMAIN 5 · CONFIG & KNOWLEDGE MGMT (15%)",
        "skillRef": "Skill 5.1 · Instructions vs. Knowledge vs. Skills",
        "primary": "finops",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "scroll",
        "move": "Organização Perfeita de Camadas",
        "audioId": "ccao_d5_1",
        "audioTitle": "5.1 Camadas do Project",
        "bossKey": "boss_ccao_d5",
        "enemy": {"name": "Espectro do Contexto Obsoleto", "role": "Guardião do Domínio 5", "kind": "specter", "col": "#C26D4A"},
        "requiredSelections": 1,
        "prompt": "A sales enablement manager is setting up a Claude Project for proposal writing. She has three items to configure: (1) a 25-page 2026 rate card and product catalog, (2) a standing rule that all proposals use active voice and never exceed 2 pages, and (3) a reusable 4-step proposal compliance checklist procedure shared across several projects. Where should each item be placed?",
        "promptPt": "Uma gerente de enablement de vendas está montando um Claude Project para redação de propostas. Ela tem três itens para configurar: (1) uma tabela de preços e catálogo de produtos 2026 de 25 páginas, (2) uma regra fixa de que todas as propostas usem voz ativa e nunca passem de 2 páginas, e (3) um procedimento reutilizável de 4 etapas de checklist de conformidade usado em vários projetos. Onde cada item deve ser colocado?",
        "hint": "Lembre das 3 gavetas oficiais: documento de referência = Knowledge · regra de comportamento = Instructions · procedimento reutilizável multi-etapas = Skill!",
        "exp": "Cada camada do Claude tem um papel claro: documentos de referência (tabela de preços/catálogo) vão em **Project Knowledge**; regras de comportamento/formato aplicadas em todo chat vão em **Project Instructions**; procedimentos multi-etapas reutilizáveis em vários projetos vão em uma **Skill**!",
        "relic": "Referência (preços/manuais) = Knowledge · Regra de comportamento = Instructions · Procedimento multi-etapas reutilizável = Skill!",
        "relicTitle": "Gaveteiro das Camadas",
        "opts": [
            {
                "id": "a",
                "t": "Rate card in Project Knowledge; active-voice and length rules in Project Instructions; 4-step compliance procedure as a reusable Skill.",
                "tPt": "Tabela de preços no Project Knowledge; regras de voz ativa e tamanho nas Project Instructions; procedimento de conformidade em 4 etapas como Skill reutilizável.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Paste all 25 pages of the rate card, rules, and 4-step procedure directly into Project Instructions so Claude reads everything first.",
                "tPt": "Colar todas as 25 páginas da tabela de preços, regras e procedimento diretamente nas Project Instructions para o Claude ler tudo primeiro.",
                "ok": False,
                "why": "Colar um catálogo inteiro de 25 páginas dentro das Instructions polui as regras de comportamento e dificulta a manutenção."
            },
            {
                "id": "c",
                "t": "Save all three items into personal account Memory so they follow the manager everywhere.",
                "tPt": "Salvar todos os três itens na Memória pessoal da conta para seguirem a gerente em todo lugar.",
                "ok": False,
                "why": "Memory não serve para armazenar catálogos de 25 páginas nem procedimentos compartilhados de equipe."
            },
            {
                "id": "d",
                "t": "Put the tone rule in Knowledge, the rate card in a Skill, and the 4-step checklist in chat history.",
                "tPt": "Colocar a regra de tom no Knowledge, a tabela de preços em uma Skill e o checklist de 4 etapas no histórico do chat.",
                "ok": False,
                "why": "Troca completamente o propósito de cada camada!"
            }
        ],
        "tags": ["ccao_f", "domain_5", "skill_5_1"]
    },
    {
        "id": "ccao_q56",
        "terr": "ccao_projetos",
        "sectionNumber": 5,
        "dept": "DOMAIN 5 · CONFIG & KNOWLEDGE MGMT (15%)",
        "skillRef": "Skill 5.1 · Isolamento de Clientes Concorrentes",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "lightning",
        "sig": "scroll",
        "move": "Muralha de Projetos Isolados",
        "audioId": "ccao_d5_1",
        "audioTitle": "5.1 Camadas do Project",
        "bossKey": "boss_ccao_d5",
        "enemy": {"name": "Espectro do Contexto Obsoleto", "role": "Guardião do Domínio 5", "kind": "specter", "col": "#C26D4A"},
        "requiredSelections": 1,
        "prompt": "An agency strategist manages campaigns for two competing airline clients, SkyBlue and AeroPrime. She wants to make sure confidential brand terminology, pricing, and campaign insights from SkyBlue never bleed into AeroPrime deliverables. What is the right Claude configuration?",
        "promptPt": "Uma estrategista de agência gerencia campanhas para duas companhias aéreas concorrentes, SkyBlue e AeroPrime. Ela quer garantir que terminologia confidencial de marca, preços e insights de campanha da SkyBlue nunca vazem para entregas da AeroPrime. Qual é a configuração certa no Claude?",
        "hint": "Dois clientes concorrentes podem dividir o mesmo Project com um aviso de texto 'não misture', ou precisam de isolamento estrutural?",
        "exp": "Clientes concorrentes ou frentes incompatíveis devem ficar sempre em **Projects separados com memória isolada (scoped memory)** — nunca confie apenas em escrever 'mantenha os dois separados' dentro de um único Project compartilhado.",
        "relic": "Clientes concorrentes = Projects SEPARADOS com memória isolada (nunca um Project só com aviso 'não misture')!",
        "relicTitle": "Selo de Isolamento de Clientes",
        "opts": [
            {
                "id": "a",
                "t": "Create two separate Claude Projects—one for SkyBlue and one for AeroPrime—with scoped memory so each client's Knowledge and context remain isolated.",
                "tPt": "Criar dois Claude Projects separados — um para SkyBlue e outro para AeroPrime — com memória isolada (scoped memory) para que o Knowledge e o contexto de cada cliente fiquem isolados.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Keep both airlines in one 'Airlines' Project and add an instruction saying 'Never mix SkyBlue and AeroPrime details.'",
                "tPt": "Manter ambas as companhias em um único Project 'Companhias Aéreas' e adicionar uma instrução dizendo 'Nunca misture detalhes da SkyBlue e AeroPrime.'",
                "ok": False,
                "why": "Um aviso em texto não oferece isolamento estrutural real contra cruzamento de documentos e termos no mesmo Project."
            },
            {
                "id": "c",
                "t": "Store both clients' brand guides in a single Skill and tell Claude which airline to pick each morning.",
                "tPt": "Guardar os guias de marca de ambos os clientes em uma única Skill e dizer ao Claude qual companhia escolher toda manhã.",
                "ok": False,
                "why": "Mistura os dados confidenciais de dois concorrentes no mesmo pacote e viola separação de conhecimento."
            },
            {
                "id": "d",
                "t": "Use normal unorganized chats with shared account Memory enabled across both clients.",
                "tPt": "Usar chats normais desorganizados com a Memória compartilhada da conta ligada para ambos os clientes.",
                "ok": False,
                "why": "Memória global compartilhada é exatamente o que causa vazamento de termos de um cliente para outro!"
            }
        ],
        "tags": ["ccao_f", "domain_5", "skill_5_1"]
    },
    {
        "id": "ccao_q57",
        "terr": "ccao_projetos",
        "sectionNumber": 5,
        "dept": "DOMAIN 5 · CONFIG & KNOWLEDGE MGMT (15%)",
        "skillRef": "Skill 5.2 · Connector Vivo vs. Upload Fixo",
        "primary": "accuracy",
        "secondary": "velocity",
        "weapon": "arrows",
        "sig": "scroll",
        "move": "Escolha entre Vivo e Congelado",
        "audioId": "ccao_d5_2",
        "audioTitle": "5.2 Upload vs. Connector",
        "bossKey": "boss_ccao_d5",
        "enemy": {"name": "Espectro do Contexto Obsoleto", "role": "Guardião do Domínio 5", "kind": "specter", "col": "#C26D4A"},
        "requiredSelections": 1,
        "prompt": "A finance auditor is performing a two-week Q3 compliance review that must tie strictly to the official signed Q3 close workbook as of September 30—even while the accounting team continues editing the live Q4 version in Google Drive. How should the auditor supply the Q3 workbook to Claude?",
        "promptPt": "Um auditor financeiro está fazendo uma revisão de conformidade do Q3 que dura duas semanas e precisa ficar estritamente vinculada à planilha oficial fechada em 30 de setembro — mesmo enquanto a contabilidade continua editando o arquivo vivo no Google Drive para o Q4. Como o auditor deve fornecer a planilha de Q3 ao Claude?",
        "hint": "Cuidado com a pegadinha! Aqui o documento NÃO pode mudar durante a auditoria — Connector vivo ou Upload de cópia fixa?",
        "exp": "Quando uma análise ou auditoria precisa permanecer **travada em uma versão/snapshot específica** sem sofrer alterações de edições futuras, a escolha certa é fazer **upload de uma cópia fixa (congelada)** em vez de apontar para um Connector vivo que muda no meio do caminho!",
        "relic": "Fonte muda toda semana = Connector vivo · Auditoria travada numa versão fechada = Upload de cópia fixa!",
        "relicTitle": "Âncora da Versão Congelada",
        "opts": [
            {
                "id": "a",
                "t": "Connect directly to the live Google Drive workbook via Connector so Claude always pulls the latest numbers.",
                "tPt": "Conectar diretamente à planilha viva do Google Drive via Conector para o Claude puxar sempre os números mais recentes.",
                "ok": False,
                "why": "Pegadinha clássica do Domínio 5! Edições de Q4 no arquivo vivo corromperiam a reprodutibilidade da auditoria de Q3."
            },
            {
                "id": "b",
                "t": "Upload a fixed, point-in-time snapshot copy of the signed September 30 Q3 close workbook.",
                "tPt": "Fazer upload de uma cópia fixa (snapshot) congelada da planilha assinada de fechamento de 30 de setembro.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Ask accounting to freeze all Q4 work across the company for two weeks.",
                "tPt": "Pedir à contabilidade para paralisar todo o trabalho de Q4 na empresa por duas semanas.",
                "ok": False,
                "why": "Completamente desproporcional quando basta subir a cópia congelada do fechamento de Q3."
            },
            {
                "id": "d",
                "t": "Use Web Search to locate archived versions of the internal workbook.",
                "tPt": "Usar Web Search para localizar versões arquivadas da planilha interna.",
                "ok": False,
                "why": "Planilhas internas fechadas não existem na web pública."
            }
        ],
        "tags": ["ccao_f", "domain_5", "skill_5_2"]
    },
    {
        "id": "ccao_q58",
        "terr": "ccao_projetos",
        "sectionNumber": 5,
        "dept": "DOMAIN 5 · CONFIG & KNOWLEDGE MGMT (15%)",
        "skillRef": "Skill 5.2 · Connector para Fonte Mutável",
        "primary": "velocity",
        "secondary": "accuracy",
        "weapon": "arrows",
        "sig": "scroll",
        "move": "Ponte de Atualização Contínua",
        "audioId": "ccao_d5_2",
        "audioTitle": "5.2 Upload vs. Connector",
        "bossKey": "boss_ccao_d5",
        "enemy": {"name": "Espectro do Contexto Obsoleto", "role": "Guardião do Domínio 5", "kind": "specter", "col": "#C26D4A"},
        "requiredSelections": 1,
        "prompt": "A sales team references a live promotions calendar and inventory availability sheet in Google Drive that product managers update every Tuesday and Friday. Previously, the team uploaded static PDFs to their Claude Project, and reps kept quoting expired promotions. What is the best fix?",
        "promptPt": "Uma equipe de vendas consulta um calendário vivo de promoções e uma planilha de estoque no Google Drive que os gerentes de produto atualizam toda terça e sexta. Antes, a equipe subia PDFs estáticos no Claude Project e os vendedores continuavam citando promoções expiradas. Qual é a melhor correção?",
        "hint": "A fonte muda duas vezes por semana e todos precisam sempre da versão viva mais recente!",
        "exp": "Quando uma fonte de conhecimento muda frequentemente (semanalmente ou mais), um **Connector** (como Google Drive) é muito superior a uploads estáticos manuais, garantindo que a equipe consulte sempre a versão vigente.",
        "relic": "Fonte de conhecimento muda toda semana? Troque upload estático por um Connector vivo!",
        "relicTitle": "Conduto de Dados Vivos",
        "opts": [
            {
                "id": "a",
                "t": "Use an approved Google Drive Connector so Claude reads the current live promotions calendar and inventory sheet instead of stale static uploads.",
                "tPt": "Usar um Conector aprovado do Google Drive para o Claude ler o calendário vivo de promoções e a planilha de estoque atualizados em vez de uploads estáticos obsoletos.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Keep uploading static PDFs and leave old PDFs inside Project Knowledge alongside new ones.",
                "tPt": "Continuar subindo PDFs estáticos e deixar os PDFs antigos dentro do Project Knowledge junto com os novos.",
                "ok": False,
                "why": "Acumular PDFs antigos só agrava a confusão e os erros de promoções vencidas."
            },
            {
                "id": "c",
                "t": "Add an instruction telling Claude 'Automatically guess which promotions expired this week.'",
                "tPt": "Adicionar uma instrução dizendo ao Claude 'Adivinhe automaticamente quais promoções venceram esta semana.'",
                "ok": False,
                "why": "O modelo não consegue adivinhar mudanças de estoque ou promoções feitas no Drive sem acesso atualizado."
            },
            {
                "id": "d",
                "t": "Switch to Incognito chats so reps stop seeing expired promotions.",
                "tPt": "Trocar para chats anônimos para os vendedores pararem de ver promoções vencidas.",
                "ok": False,
                "why": "Incognito não resolve arquivos desatualizados nem entrega dados vivos do Drive."
            }
        ],
        "tags": ["ccao_f", "domain_5", "skill_5_2"]
    },
    {
        "id": "ccao_q59",
        "terr": "ccao_projetos",
        "sectionNumber": 5,
        "dept": "DOMAIN 5 · CONFIG & KNOWLEDGE MGMT (15%)",
        "skillRef": "Skill 5.2 · Higiene de Versões no Knowledge",
        "primary": "accuracy",
        "secondary": "ethics",
        "weapon": "trebuchet",
        "sig": "scroll",
        "move": "Expurgo de Versões Aposentadas",
        "audioId": "ccao_d5_2",
        "audioTitle": "5.2 Upload vs. Connector",
        "bossKey": "boss_ccao_d5",
        "enemy": {"name": "Espectro do Contexto Obsoleto", "role": "Guardião do Domínio 5", "kind": "specter", "col": "#C26D4A"},
        "requiredSelections": 1,
        "prompt": "An HR Project currently holds three uploaded files: `Travel_Policy_2024.pdf`, `Travel_Policy_2025.pdf`, and `Travel_Policy_2026_FINAL.pdf`. Even though the Project Instructions say 'Always prioritize the 2026 policy,' Claude still occasionally cites old 2024 meal per-diems. What is the cleanest fix?",
        "promptPt": "Um Project de RH atualmente contém três arquivos carregados: `Travel_Policy_2024.pdf`, `Travel_Policy_2025.pdf` e `Travel_Policy_2026_FINAL.pdf`. Mesmo com as Project Instructions dizendo 'Sempre priorize a política de 2026', o Claude ainda cita ocasionalmente diárias de refeição antigas de 2024. Qual é a correção mais limpa?",
        "hint": "Deixar 3 versões da mesma política no Knowledge e escrever uma nota 'use só a v3' funciona, ou você deve apagar as obsoletas?",
        "exp": "Manter versões obsoletas na base de conhecimento junto com a vigente sempre cria risco de contaminação. A boa prática oficial de gestão de conhecimento é **remover os arquivos aposentados (2024 e 2025) e manter SOMENTE a versão atual de 2026** no Project Knowledge!",
        "relic": "Três versões da mesma política no Knowledge? APAGUE as obsoletas e deixe SOMENTE a vigente — nunca dependa de uma nota 'use a mais nova'!",
        "relicTitle": "Lâmina da Versão Única",
        "opts": [
            {
                "id": "a",
                "t": "Remove the retired 2024 and 2025 files from Project Knowledge so only the current 2026 policy remains.",
                "tPt": "Remover os arquivos aposentados de 2024 e 2025 do Project Knowledge para que permaneça apenas a política vigente de 2026.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Keep all three files for history and bold the instruction 'IGNORE 2024 AND 2025!'",
                "tPt": "Manter todos os três arquivos para histórico e colocar em negrito a instrução 'IGNORE 2024 E 2025!'",
                "ok": False,
                "why": "Pegadinha clássica! Histórico arquivado deve ficar no repositório documental da empresa, não poluindo o Project Knowledge ativo."
            },
            {
                "id": "c",
                "t": "Upload a fourth file called `Which_Policy_To_Use.txt` explaining why 2026 is current.",
                "tPt": "Subir um quarto arquivo chamado `Which_Policy_To_Use.txt` explicando por que 2026 é a atual.",
                "ok": False,
                "why": "Adicionar mais um arquivo explicando qual arquivo ignorar só piora o ruído em vez de eliminar a causa raiz."
            },
            {
                "id": "d",
                "t": "Upgrade to a stronger model tier so it never confuses the three PDFs.",
                "tPt": "Subir para um modelo mais forte para ele nunca confundir os três PDFs.",
                "ok": False,
                "why": "O problema é higiene da base de conhecimento, não capacidade do modelo."
            }
        ],
        "tags": ["ccao_f", "domain_5", "skill_5_2"]
    },
    {
        "id": "ccao_q60",
        "terr": "ccao_projetos",
        "sectionNumber": 5,
        "dept": "DOMAIN 5 · CONFIG & KNOWLEDGE MGMT (15%)",
        "skillRef": "Skill 5.3 · Instruções Mensuráveis",
        "primary": "finops",
        "secondary": "accuracy",
        "weapon": "arrows",
        "sig": "scroll",
        "move": "Régua de Critérios Objetivos",
        "audioId": "ccao_d5_3",
        "audioTitle": "5.3 Instruções Persistentes",
        "bossKey": "boss_ccao_d5",
        "enemy": {"name": "Espectro do Contexto Obsoleto", "role": "Guardião do Domínio 5", "kind": "specter", "col": "#C26D4A"},
        "requiredSelections": 1,
        "prompt": "A Project's standing instructions tell Claude to 'keep executive summaries concise and impactful.' Yet across ten chats, the outputs swing wildly between 80 words and 750 words, sometimes in paragraphs and sometimes in tables. How should the persistent instruction be rewritten?",
        "promptPt": "As instruções fixas de um Project dizem ao Claude para 'manter resumos executivos concisos e impactantes'. Mesmo assim, ao longo de dez chats, as saídas variam drasticamente entre 80 e 750 palavras, às vezes em parágrafos e às vezes em tabelas. Como a instrução persistente deve ser reescrita?",
        "hint": "Palavras subjetivas ('conciso', 'impactante') geram resultados variáveis — o que faz uma instrução segurar o padrão de verdade?",
        "exp": "Instruções persistentes consistentes substituem termos vagos por **limites mensuráveis e estrutura explícita** (ex.: 'máximo de 150 palavras: 1 frase de recomendação no topo + exatamente 3 bullets com métrica e próximo passo').",
        "relic": "'Seja conciso' gera resultados aleatórios — troque por limites MENSURÁVEIS (máx. palavras, número de seções e formato exato)!",
        "relicTitle": "Régua das Instruções Fixas",
        "opts": [
            {
                "id": "a",
                "t": "Replace 'concise and impactful' with measurable limits and structure—for example: 'Max 150 words; open with a 1-sentence decision recommendation followed by 3 bulleted findings with owners.'",
                "tPt": "Substituir 'conciso e impactante' por limites mensuráveis e estrutura — por exemplo: 'Máximo de 150 palavras; abra com 1 frase de recomendação seguida de 3 bullets com responsáveis.'",
                "ok": True
            },
            {
                "id": "b",
                "t": "Repeat 'Be VERY concise and super impactful' three times in the Project Instructions.",
                "tPt": "Repetir 'Seja MUITO conciso e super impactante' três vezes nas Project Instructions.",
                "ok": False,
                "why": "Repetir palavras subjetivas com ênfase continua sem definir um critério mensurável."
            },
            {
                "id": "c",
                "t": "Delete all Project Instructions and let Claude pick whatever length fits each prompt.",
                "tPt": "Apagar todas as Project Instructions e deixar o Claude escolher o tamanho que preferir em cada prompt.",
                "ok": False,
                "why": "Aumentaria ainda mais a inconsistência entre chats."
            },
            {
                "id": "d",
                "t": "Move the phrase 'be concise' from Instructions into a PDF file in Project Knowledge.",
                "tPt": "Mover a frase 'seja conciso' das Instructions para um arquivo PDF no Project Knowledge.",
                "ok": False,
                "why": "A frase continua vaga e além disso regra de comportamento pertence às Instructions, não a um PDF no Knowledge."
            }
        ],
        "tags": ["ccao_f", "domain_5", "skill_5_3"]
    },
    {
        "id": "ccao_q61",
        "terr": "ccao_projetos",
        "sectionNumber": 5,
        "dept": "DOMAIN 5 · CONFIG & KNOWLEDGE MGMT (15%)",
        "skillRef": "Skill 5.3 · Persistente vs. Por Solicitação",
        "primary": "velocity",
        "secondary": "finops",
        "weapon": "arrows",
        "sig": "scroll",
        "move": "Separação Permanente vs. Pontual",
        "audioId": "ccao_d5_3",
        "audioTitle": "5.3 Instruções Persistentes",
        "bossKey": "boss_ccao_d5",
        "enemy": {"name": "Espectro do Contexto Obsoleto", "role": "Guardião do Domínio 5", "kind": "specter", "col": "#C26D4A"},
        "requiredSelections": 1,
        "prompt": "A legal operations specialist notices she types the exact same four lines at the bottom of every single chat inside her Contract Review Project ('Use ISO dates YYYY-MM-DD, flag missing indemnity caps, list clause numbers, and avoid legal advice claims'). Meanwhile, she also has a one-time note for today's chat ('Focus especially on the Seattle warehouse lease'). Where should each belong?",
        "promptPt": "Uma especialista de operações jurídicas percebe que digita exatamente as mesmas quatro linhas no final de todo chat dentro do seu Project de Revisão de Contratos ('Use datas ISO AAAA-MM-DD, sinalize falta de teto de indenização, liste números das cláusulas e evite parecer jurídico formal'). Ao mesmo tempo, ela tem uma nota única para o chat de hoje ('Foque especialmente no contrato do galpão de Seattle'). Onde cada coisa deve ficar?",
        "hint": "O que se repete em TODO chat sobe para onde? E o que é exclusivo só de hoje fica onde?",
        "exp": "Regras que você repete em todo chat devem ser promovidas para as **Project Instructions** (persistentes). Já o detalhe pontual exclusivo da tarefa de hoje ('galpão de Seattle') fica no **prompt individual daquela conversa (per-request)** para não poluir os outros contratos!",
        "relic": "Repete em todo chat = mova para Project Instructions · Exclusivo da tarefa de hoje = mantenha no prompt da conversa!",
        "relicTitle": "Filtro Permanente vs. Pontual",
        "opts": [
            {
                "id": "a",
                "t": "Move the four recurring rules into Project Instructions, and keep the one-time Seattle warehouse focus in today's individual chat prompt.",
                "tPt": "Mover as quatro regras recorrentes para as Project Instructions e manter o foco pontual no galpão de Seattle apenas no prompt individual do chat de hoje.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Put both the four recurring rules and the Seattle warehouse note into Project Instructions.",
                "tPt": "Colocar tanto as quatro regras recorrentes quanto a nota do galpão de Seattle nas Project Instructions.",
                "ok": False,
                "why": "Colocar um detalhe único de hoje nas Instructions contaminaria todos os futuros contratos que nada têm a ver com Seattle."
            },
            {
                "id": "c",
                "t": "Keep typing all four recurring rules in every chat so you never have to edit Project Instructions.",
                "tPt": "Continuar digitando as quatro regras recorrentes em todo chat para nunca precisar editar as Project Instructions.",
                "ok": False,
                "why": "Desperdício de tempo e risco de esquecer uma das regras em algum contrato."
            },
            {
                "id": "d",
                "t": "Upload the Seattle warehouse note as permanent Project Knowledge.",
                "tPt": "Subir a nota do galpão de Seattle como Project Knowledge permanente.",
                "ok": False,
                "why": "Um foco temporário de uma conversa pontual não pertence ao Knowledge permanente de todos os contratos."
            }
        ],
        "tags": ["ccao_f", "domain_5", "skill_5_3"]
    },
    {
        "id": "ccao_q62",
        "terr": "ccao_projetos",
        "sectionNumber": 5,
        "dept": "DOMAIN 5 · CONFIG & KNOWLEDGE MGMT (15%)",
        "skillRef": "Skill 5.4 · Diagnóstico de Drift (Camada Certa!)",
        "primary": "accuracy",
        "secondary": "velocity",
        "weapon": "lightning",
        "sig": "scroll",
        "move": "Expurgo da Camada Correta",
        "audioId": "ccao_d5_4",
        "audioTitle": "5.4 Diagnóstico de Drift",
        "bossKey": "boss_ccao_d5",
        "enemy": {"name": "Espectro do Contexto Obsoleto", "role": "Guardião do Domínio 5", "kind": "specter", "col": "#C26D4A"},
        "requiredSelections": 1,
        "prompt": "A consulting team's Proposal Project worked flawlessly for four months. Neither the Project Instructions nor the proposal Skill have changed. Suddenly, new drafts begin quoting a retired Q1 price list AND using terminology from a different client account. What are the two actual root causes?",
        "promptPt": "O Project de Propostas de uma equipe de consultoria funcionou perfeitamente por quatro meses. Nem as Project Instructions nem a Skill de propostas mudaram. De repente, novos rascunhos começam a citar uma tabela de preços aposentada do Q1 E a usar terminologia de outro cliente. Quais são as duas causas raízes reais?",
        "hint": "Ligue cada sintoma à sua camada exata! Preço velho sem mudar instruções = qual camada? Termos de outro cliente vazando = qual camada?",
        "exp": "Diagnóstico clássico de **Configuration Drift** (Skill 5.4 da v1.1!): (1) Citar uma tabela aposentada quando nada mudou nas instruções = **Stale Knowledge** (arquivo de preços desatualizado no Knowledge); (2) Vazamento de terminologia de outro cliente = **Memory** acumulada/não isolada! Reescrever instruções ou trocar de modelo não resolveria nenhum dos dois.",
        "relic": "Sintoma → Camada: Fato/preço velho = Stale Knowledge · Termos de outro cliente = Memory! Nunca reescreva instruções que não mudaram!",
        "relicTitle": "Estetoscópio de Drift",
        "opts": [
            {
                "id": "a",
                "t": "Stale Knowledge (outdated Q1 price list still in Project Knowledge) and accumulated cross-client Memory (bleeding terminology from another client).",
                "tPt": "Conhecimento obsoleto (tabela de preços do Q1 ainda no Project Knowledge) e Memória acumulada entre clientes (vazando terminologia de outro cliente).",
                "ok": True
            },
            {
                "id": "b",
                "t": "The Project Instructions degraded over time and must be completely rewritten from scratch.",
                "tPt": "As Project Instructions se degradaram com o tempo e precisam ser totalmente reescritas do zero.",
                "ok": False,
                "why": "As instruções não mudaram e funcionaram por 4 meses — reescrevê-las não remove o PDF antigo nem limpa a Memory."
            },
            {
                "id": "c",
                "t": "The underlying Claude model lost capability and the team must upgrade to a higher model tier.",
                "tPt": "O modelo Claude perdeu capacidade e a equipe precisa subir para um nível de modelo mais alto.",
                "ok": False,
                "why": "Pegadinha clássica! Trocar de modelo não corrige arquivos obsoletos no Knowledge nem contaminação na Memory."
            },
            {
                "id": "d",
                "t": "The unchanged proposal Skill spontaneously altered its formatting rules.",
                "tPt": "A Skill inalterada de propostas alterou espontaneamente suas regras de formatação.",
                "ok": False,
                "why": "Uma Skill não muda sozinha — o sintoma aponta claramente para Knowledge velho + Memory."
            }
        ],
        "tags": ["ccao_f", "domain_5", "skill_5_4"]
    },
    {
        "id": "ccao_q63",
        "terr": "ccao_projetos",
        "sectionNumber": 5,
        "dept": "DOMAIN 5 · CONFIG & KNOWLEDGE MGMT (15%)",
        "skillRef": "Skill 5.4 · Atualização de Custom Skill",
        "primary": "accuracy",
        "secondary": "velocity",
        "weapon": "trebuchet",
        "sig": "scroll",
        "move": "Re-upload da Skill Atualizada",
        "audioId": "ccao_d5_4",
        "audioTitle": "5.4 Diagnóstico de Drift",
        "bossKey": "boss_ccao_d5",
        "enemy": {"name": "Espectro do Contexto Obsoleto", "role": "Guardião do Domínio 5", "kind": "specter", "col": "#C26D4A"},
        "requiredSelections": 1,
        "prompt": "Last month, an operations lead uploaded a custom Skill that formats quarterly board updates using a template originally drafted in Google Drive. Yesterday, she edited the template file in Google Drive to add a new 'Sustainability Risks' section—yet Claude still produces board updates in the old layout without that section. Why, and how does she fix it?",
        "promptPt": "No mês passado, uma líder de operações fez upload de uma Skill customizada que formata atualizações trimestrais do conselho usando um template originalmente criado no Google Drive. Ontem, ela editou o arquivo de template no Google Drive para adicionar uma nova seção 'Riscos de Sustentabilidade' — mas o Claude continua gerando as atualizações no layout antigo sem essa seção. Por quê, e como ela corrige isso?",
        "hint": "Atenção a um detalhe super cobrado da v1.1: uma Custom Skill carregada por upload sincroniza sozinha quando você edita o documento no Drive?",
        "exp": "Uma **Custom Skill carregada por upload é estática** — editar o arquivo original no Google Drive NÃO atualiza a Skill automaticamente! Para que a nova seção entre em vigor, ela precisa **atualizar e fazer re-upload da Custom Skill**.",
        "relic": "Custom Skill carregada por upload NÃO acompanha edições feitas no Drive — sempre faça RE-UPLOAD da Skill quando o procedimento mudar!",
        "relicTitle": "Selo do Re-Upload de Skill",
        "opts": [
            {
                "id": "a",
                "t": "An uploaded custom Skill does not auto-sync with edits made on Google Drive; she must update the Skill package and re-upload it.",
                "tPt": "Uma Custom Skill enviada por upload não sincroniza automaticamente com edições feitas no Google Drive; ela precisa atualizar o pacote da Skill e fazer re-upload.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Google Drive takes 72 hours to sync edits into uploaded custom Skills, so she just needs to wait.",
                "tPt": "O Google Drive leva 72 horas para sincronizar edições com Skills customizadas enviadas por upload, então basta esperar.",
                "ok": False,
                "why": "Não existe sincronização automática de arquivos do Drive para dentro de uma Skill que foi subida como pacote estático."
            },
            {
                "id": "c",
                "t": "She should delete her account Memory so Claude notices the Drive change.",
                "tPt": "Ela deve apagar a Memória da conta para o Claude perceber a mudança no Drive.",
                "ok": False,
                "why": "A causa não está na Memory — está na versão estática da Custom Skill que não foi reenviada."
            },
            {
                "id": "d",
                "t": "She should leave the Skill outdated and paste 'Add Sustainability Risks' manually into every chat forever.",
                "tPt": "Ela deve deixar a Skill desatualizada e colar 'Adicione Riscos de Sustentabilidade' manualmente em todo chat para sempre.",
                "ok": False,
                "why": "Remendo manual quebra a padronização da equipe quando fazer re-upload da Skill resolve na raiz."
            }
        ],
        "tags": ["ccao_f", "domain_5", "skill_5_4"]
    },
    {
        "id": "ccao_q64",
        "terr": "ccao_projetos",
        "sectionNumber": 5,
        "dept": "DOMAIN 5 · CONFIG & KNOWLEDGE MGMT (15%)",
        "skillRef": "Skill 5.4 · Drift Após Atualização de Skill",
        "primary": "accuracy",
        "secondary": "finops",
        "weapon": "arrows",
        "sig": "scroll",
        "move": "Rastreio de Mudança na Skill",
        "audioId": "ccao_d5_4",
        "audioTitle": "5.4 Diagnóstico de Drift",
        "bossKey": "boss_ccao_d5",
        "enemy": {"name": "Espectro do Contexto Obsoleto", "role": "Guardião do Domínio 5", "kind": "specter", "col": "#C26D4A"},
        "requiredSelections": 1,
        "prompt": "Every Tuesday, a team runs a shared Project that invokes a 'Weekly KPI Digest' Skill. Nothing in Project Instructions or Knowledge was touched, but right after a colleague updated the Skill on Monday afternoon, Tuesday's digests dropped the regional breakdown table. Where should the owner investigate FIRST?",
        "promptPt": "Toda terça-feira, uma equipe roda um Project compartilhado que aciona uma Skill 'Resumo Semanal de KPIs'. Nada nas Project Instructions nem no Knowledge foi alterado, mas logo após um colega atualizar a Skill na segunda à tarde, os resumos de terça deixaram de incluir a tabela por região. Onde o dono do fluxo deve investigar PRIMEIRO?",
        "hint": "Regra de diagnóstico de drift: qual camada acabou de mudar imediatamente antes de o comportamento quebrar?",
        "exp": "O comportamento mudou exatamente após a edição da Skill, enquanto Instructions e Knowledge permaneceram intactos. Inspecionar e corrigir a **Skill atualizada** (e estabelecer controle de mudança/testes antes de atualizar Skills compartilhadas) ataca diretamente a causa raiz.",
        "relic": "Saída quebrou logo após um update de Skill? Inspecione a SKILL primeiro — não mexa em Instructions que nem mudaram!",
        "relicTitle": "Radar de Mudança da Skill",
        "opts": [
            {
                "id": "a",
                "t": "Inspect the Monday update to the 'Weekly KPI Digest' Skill, restore/fix the missing regional breakdown step, and test before re-publishing.",
                "tPt": "Inspecionar a atualização de segunda-feira da Skill 'Resumo Semanal de KPIs', restaurar/corrigir a etapa da tabela regional e testar antes de republicar.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Rewrite all Project Instructions to override what the Skill is doing.",
                "tPt": "Reescrever todas as Project Instructions para tentar sobrescrever o que a Skill está fazendo.",
                "ok": False,
                "why": "Criar instruções conflitantes com uma Skill defeituosa gera comportamento imprevisível em vez de corrigir a camada quebrada."
            },
            {
                "id": "c",
                "t": "Delete all Knowledge files and re-upload them unchanged.",
                "tPt": "Apagar todos os arquivos de Knowledge e subir tudo de novo sem alterações.",
                "ok": False,
                "why": "Os arquivos de Knowledge não mudaram e não são a causa da regressão."
            },
            {
                "id": "d",
                "t": "Ask every teammate to clear their personal Memory.",
                "tPt": "Pedir a todos os colegas para limparem sua Memória pessoal.",
                "ok": False,
                "why": "A mudança ocorreu simultaneamente para toda a equipe logo após a edição da Skill."
            }
        ],
        "tags": ["ccao_f", "domain_5", "skill_5_4"]
    },
    {
        "id": "ccao_q65",
        "terr": "ccao_projetos",
        "sectionNumber": 5,
        "dept": "DOMAIN 5 · CONFIG & KNOWLEDGE MGMT (15%)",
        "skillRef": "Skill 5.1 · Organização de Múltiplos Fluxos",
        "primary": "velocity",
        "secondary": "finops",
        "weapon": "arrows",
        "sig": "scroll",
        "move": "Arquitetura Limpa de Projects",
        "audioId": "ccao_d5_1",
        "audioTitle": "5.1 Camadas do Project",
        "bossKey": "boss_ccao_d5",
        "enemy": {"name": "Espectro do Contexto Obsoleto", "role": "Guardião do Domínio 5", "kind": "specter", "col": "#C26D4A"},
        "requiredSelections": 1,
        "prompt": "A chief of staff currently keeps everything inside a single 'My Work' Claude Project: board meeting prep, recruiting templates, vendor contracts, and personal blog drafts. Lately, board memos have started adopting casual blog phrasing and referencing recruiting criteria. What structural fix prevents this cross-contamination?",
        "promptPt": "Um chefe de gabinete atualmente guarda tudo dentro de um único Claude Project chamado 'Meu Trabalho': preparação do conselho, templates de recrutamento, contratos de fornecedores e rascunhos de blog pessoal. Ultimamente, memorandos do conselho começaram a usar frases informais de blog e citar critérios de recrutamento. Qual correção estrutural evita essa contaminação cruzada?",
        "hint": "Frentes de trabalho não relacionadas com tons e documentos opostos não devem viver empilhadas na mesma 'sala'!",
        "exp": "Frentes de trabalho não relacionadas (Conselho, Recrutamento, Contratos, Blog) devem ficar em **Projects separados e focados**, cada um contendo apenas suas próprias instruções, documentos de conhecimento e escopo — eliminando contaminação cruzada de tom e conteúdo.",
        "relic": "Nunca jogue frentes de trabalho sem relação no mesmo Project — separe em Projects dedicados com escopo limpo!",
        "relicTitle": "Salas Dedicadas de Contexto",
        "opts": [
            {
                "id": "a",
                "t": "Split the unrelated workstreams into dedicated Projects (e.g., Board Prep, Recruiting, Vendor Contracts), each with focused Instructions and relevant Knowledge only.",
                "tPt": "Separar as frentes não relacionadas em Projects dedicados (ex.: Preparação do Conselho, Recrutamento, Contratos de Fornecedores), cada um com Instruções focadas e apenas o Knowledge relevante.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Keep the single 'My Work' Project and add a 3-page instruction listing which files to ignore for each task.",
                "tPt": "Manter o Project único 'Meu Trabalho' e adicionar uma instrução de 3 páginas listando quais arquivos ignorar em cada tarefa.",
                "ok": False,
                "why": "Quanto mais contexto irrelevante você empilha num mesmo Project, maior a chance de mistura e pior a qualidade."
            },
            {
                "id": "c",
                "t": "Keep everything together but always switch to the fastest model tier.",
                "tPt": "Manter tudo junto mas sempre trocar para o modelo mais rápido.",
                "ok": False,
                "why": "Trocar o modelo não separa documentos nem instruções conflitantes."
            },
            {
                "id": "d",
                "t": "Abandon Projects completely and upload all files fresh in every single chat.",
                "tPt": "Abandonar Projects totalmente e subir todos os arquivos do zero em cada chat.",
                "ok": False,
                "why": "Projects são justamente o recurso certo para trabalho recorrente — só precisam ser bem segmentados por frente."
            }
        ],
        "tags": ["ccao_f", "domain_5", "skill_5_1"]
    },
    {
        "id": "ccao_q66",
        "terr": "ccao_projetos",
        "sectionNumber": 5,
        "dept": "DOMAIN 5 · CONFIG & KNOWLEDGE MGMT (15%)",
        "skillRef": "Skill 5.2 & 5.3 · Múltipla Escolha (Select TWO)",
        "primary": "accuracy",
        "secondary": "velocity",
        "weapon": "lightning",
        "sig": "scroll",
        "move": "Dupla Higiene de Project",
        "audioId": "ccao_d5_2",
        "audioTitle": "5.2 Upload vs. Connector",
        "bossKey": "boss_ccao_d5",
        "enemy": {"name": "Espectro do Contexto Obsoleto", "role": "Guardião do Domínio 5", "kind": "specter", "col": "#C26D4A"},
        "requiredSelections": 2,
        "prompt": "A team is auditing a shared Customer Support Project whose answer quality has declined over the past quarter. They find four outdated FAQ versions in Knowledge and vague instructions saying 'be helpful and brief.' Which TWO improvements will most directly restore consistent, accurate outputs? (Select TWO.)",
        "promptPt": "Uma equipe está auditando um Project compartilhado de Suporte ao Cliente cuja qualidade de respostas caiu no último trimestre. Eles encontram quatro versões antigas de FAQ no Knowledge e instruções vagas dizendo 'seja prestativo e breve'. Quais DUAS melhorias restaurarão mais diretamente saídas consistentes e precisas? (Selecione DUAS.)",
        "hint": "Há dois problemas claros na mesa: arquivos velhos misturados no Knowledge + instruções subjetivas sem limites mensuráveis!",
        "exp": "Para restaurar qualidade nesse Project: (1) fazer higiene do Knowledge removendo as quatro versões obsoletas de FAQ e deixando apenas a fonte vigente (ou ligando Connector vivo se muda semanalmente), e (2) substituir 'prestativo e breve' por instruções persistentes mensuráveis e estruturadas.",
        "relic": "Qualidade de Project caiu? Limpe versões obsoletas do Knowledge e torne as Instructions objetivas e mensuráveis!",
        "relicTitle": "Duplo Selo de Manutenção",
        "opts": [
            {
                "id": "a",
                "t": "Remove the outdated FAQ versions so only the single current approved FAQ remains (or connect the live approved source).",
                "tPt": "Remover as versões desatualizadas do FAQ para que reste apenas a versão atual aprovada (ou conectar a fonte viva aprovada).",
                "ok": True
            },
            {
                "id": "b",
                "t": "Replace 'be helpful and brief' with explicit, measurable standing instructions (word limit, required structure, escalation trigger).",
                "tPt": "Substituir 'seja prestativo e breve' por instruções fixas explícitas e mensuráveis (limite de palavras, estrutura obrigatória, gatilho de escalonamento).",
                "ok": True
            },
            {
                "id": "c",
                "t": "Keep all four FAQ versions and add a fifth document explaining which FAQ to trust.",
                "tPt": "Manter todas as quatro versões do FAQ e adicionar um quinto documento explicando em qual FAQ confiar.",
                "ok": False,
                "why": "Adicionar mais arquivos explicativos sem apagar versões obsoletas mantém o risco de contaminação."
            },
            {
                "id": "d",
                "t": "Require agents to paste all instructions manually at the start of every chat instead of using Project Instructions.",
                "tPt": "Exigir que os atendentes colem todas as instruções manualmente no início de cada chat em vez de usar Project Instructions.",
                "ok": False,
                "why": "Regredir para colagem manual piora a consistência da equipe."
            },
            {
                "id": "e",
                "t": "Switch every routine support query to the highest-effort model tier without fixing the Knowledge files.",
                "tPt": "Trocar toda consulta rotineira de suporte para o modelo de maior esforço sem corrigir os arquivos do Knowledge.",
                "ok": False,
                "why": "Modelo mais caro ainda lê os FAQs desatualizados se eles continuarem lá."
            }
        ],
        "tags": ["ccao_f", "domain_5", "skill_5_2", "multi_select"]
    },

    # =========================================================================
    # DOMAIN 6: RESPONSIBLE USE, DATA PROTECTION, AND GOVERNANCE (17%) — 14 Questions (ccao_q67..q80)
    # =========================================================================
    {
        "id": "ccao_q67",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.2 · Desidentificar ANTES do Upload",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "lightning",
        "sig": "shield",
        "move": "Égide da Desidentificação Prévia",
        "audioId": "ccao_d6_2",
        "audioTitle": "6.2 Proteção de Dados & PII",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 1,
        "prompt": "A people-analytics manager wants to use Claude's code-executed analysis to identify exit-survey themes across 400 former employees. The exported CSV currently includes full names, personal email addresses, national ID numbers, and exit-interview comments. What must she do before analyzing the file in Claude?",
        "promptPt": "Uma gerente de people analytics quer usar a análise por código do Claude para identificar temas em pesquisas de desligamento de 400 ex-colaboradores. O CSV exportado atualmente inclui nomes completos, e-mails pessoais, números de documentos (CPF/RG) e os comentários das entrevistas. O que ela deve fazer antes de analisar o arquivo no Claude?",
        "hint": "Regra número 1 de proteção de dados na CCAO-F: desidentificar ANTES do upload ou pedir ao Claude para anonimizar depois?",
        "exp": "Identificadores pessoais (nomes, e-mails, documentos) NÃO são necessários para encontrar temas em pesquisas de desligamento e devem ser **removidos/desidentificados ANTES do upload** (além de usar uma conta/caminho corporativo aprovado) — nunca suba PII bruto pedindo para o Claude anonimizar depois!",
        "relic": "Remova identificadores desnecessários ANTES do upload — nunca suba PII bruto para 'o Claude anonimizar depois'!",
        "relicTitle": "Escudo Pré-Upload",
        "opts": [
            {
                "id": "a",
                "t": "Upload the raw CSV first and ask Claude as step one to delete the name, email, and ID columns.",
                "tPt": "Subir o CSV bruto primeiro e pedir ao Claude como primeira etapa para deletar as colunas de nome, e-mail e documento.",
                "ok": False,
                "why": "Pegadinha clássica! No momento do upload, os dados pessoais identificáveis já foram transmitidos desnecessariamente."
            },
            {
                "id": "b",
                "t": "Confirm an approved organizational path, remove unnecessary personal identifiers (names, emails, IDs), and generalize any uniquely identifying details BEFORE uploading the CSV.",
                "tPt": "Confirmar um canal corporativo aprovado, remover identificadores pessoais desnecessários (nomes, e-mails, documentos) e generalizar detalhes que identifiquem indivíduos ANTES de subir o CSV.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Upload the raw CSV unchanged inside an Incognito chat so the personal data is fully protected.",
                "tPt": "Subir o CSV bruto sem alterações em um chat anônimo (Incognito) para que os dados pessoais fiquem totalmente protegidos.",
                "ok": False,
                "why": "Chat anônimo controla histórico e Memory — NÃO elimina a divulgação de PII nem substitui desidentificação prévia!"
            },
            {
                "id": "d",
                "t": "Restrict the Claude Project to HR team members only and upload the unredacted CSV.",
                "tPt": "Restringir o Claude Project apenas a membros do RH e subir o CSV sem tarjar.",
                "ok": False,
                "why": "Restringir quem vê o Project controla acesso interno às saídas, NÃO evita o upload desnecessário de PII."
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_2"]
    },
    {
        "id": "ccao_q68",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.2 · Redação Parcial e Risco de Reidentificação",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "shield",
        "move": "Blindagem Contra Reidentificação",
        "audioId": "ccao_d6_2",
        "audioTitle": "6.2 Proteção de Dados & PII",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 1,
        "prompt": "Before uploading an employee compensation dataset to Claude, an analyst deletes the 'Employee Name' and 'Employee ID' columns. However, the table still contains exact job title ('VP of Patent Litigation'), office city ('Curitiba'), exact hire date ('2018-04-02'), and exact base salary ('$287,450'). Only one person in the company fits that profile. How should this dataset be evaluated?",
        "promptPt": "Antes de subir uma base de remuneração de colaboradores no Claude, um analista apaga as colunas 'Nome' e 'Matrícula'. Porém, a tabela ainda mantém cargo exato ('VP de Contencioso de Patentes'), cidade ('Curitiba'), data exata de admissão ('2018-04-02') e salário exato ('US$ 287.450'). Apenas uma pessoa na empresa tem esse perfil. Como essa base deve ser avaliada?",
        "hint": "Apagar só o nome mas deixar atributos raros únicos ainda permite identificar exatamente quem é a pessoa!",
        "exp": "Isso é **redação parcial (partial redaction)** com alto risco de **reidentificação**: mesmo sem o nome, a combinação de cargo único + cidade + data exata identifica imediatamente o indivíduo. O certo é **generalizar ou agrupar** atributos raros (ex.: nível de senioridade, região ampla, faixa salarial e ano) — ou remover colunas desnecessárias — antes do upload.",
        "relic": "Apagou nomes mas sobraram atributos raros únicos? É REDAÇÃO PARCIAL (reidentificável) — generalize faixas, cargos e regiões antes de subir!",
        "relicTitle": "Manto da Generalização",
        "opts": [
            {
                "id": "a",
                "t": "It is fully anonymized because both name and employee ID were removed.",
                "tPt": "Está totalmente anonimizada porque tanto o nome quanto a matrícula foram removidos.",
                "ok": False,
                "why": "Falso! Quasi-identificadores raros permitem reidentificar facilmente uma pessoa específica."
            },
            {
                "id": "b",
                "t": "It is only partially redacted and remains re-identifiable; generalize rare attributes (e.g., job family/level, region, hire year, salary band) or remove fields not needed for the analysis before uploading.",
                "tPt": "É apenas redação parcial e continua reidentificável; generalize atributos raros (ex.: família/nível do cargo, região, ano de admissão, faixa salarial) ou remova campos desnecessários antes do upload.",
                "ok": True
            },
            {
                "id": "c",
                "t": "It is safe to upload as long as the analyst reminds Claude not to guess anyone's identity.",
                "tPt": "É seguro subir contanto que o analista lembre o Claude de não adivinhar a identidade de ninguém.",
                "ok": False,
                "why": "Pedir ao modelo para não adivinhar não corrige exposição de dados reidentificáveis."
            },
            {
                "id": "d",
                "t": "Replace the exact salary with a random fake number so the data stays safe during compensation analysis.",
                "tPt": "Substituir o salário exato por um número falso aleatório para os dados ficarem seguros durante a análise de remuneração.",
                "ok": False,
                "why": "Números falsos aleatórios destroem a validade analítica; a técnica certa é generalizar em faixas/níveis adequados (e validar caminho aprovado)."
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_2"]
    },
    {
        "id": "ccao_q69",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.2 · Mito do Incognito para Dados Regulados",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "lightning",
        "sig": "shield",
        "move": "Verdade Sobre o Modo Anônimo",
        "audioId": "ccao_d6_2",
        "audioTitle": "6.2 Proteção de Dados & PII",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 1,
        "prompt": "A healthcare clinic administrator wants to paste regulated patient medical records into a personal Claude account. A colleague suggests: 'Just turn on Incognito chat—then no data is stored and it satisfies healthcare privacy rules.' Why is this advice wrong?",
        "promptPt": "Um administrador de clínica médica quer colar prontuários médicos regulados de pacientes em uma conta pessoal do Claude. Um colega sugere: 'É só ligar o chat anônimo (Incognito) — aí nada fica salvo e atende às regras de privacidade de saúde.' Por que esse conselho está errado?",
        "hint": "O que o Incognito controla de verdade versus o que dados regulados exigem?",
        "exp": "**Incognito chat** apenas mantém a conversa fora do histórico visível do usuário e da Memory (e continua sujeito a políticas de retenção). Ele **NÃO** transforma uma conta pessoal em ambiente aprovado para dados regulados de saúde! Dados regulados exigem primeiro um **caminho corporativo formalmente aprovado** (com contrato/controles adequados) ou devem ficar completamente fora do Claude.",
        "relic": "Incognito NÃO torna seguro subir dados regulados em conta não aprovada! Verifique o caminho aprovado primeiro — ou mantenha fora!",
        "relicTitle": "Alarme de Dados Regulados",
        "opts": [
            {
                "id": "a",
                "t": "Incognito only controls chat history and Memory (and remains subject to retention policy); it does not authorize uploading regulated patient data to an unapproved account—use an approved enterprise path or keep the data out of Claude.",
                "tPt": "O Incognito controla apenas histórico de chat e Memory (e continua sujeito à política de retenção); ele não autoriza subir dados regulados de pacientes em conta não aprovada — use um caminho corporativo aprovado ou mantenha os dados fora do Claude.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Incognito is fine for patient records as long as the administrator uses a paid personal subscription.",
                "tPt": "O Incognito serve para prontuários médicos contanto que o administrador use uma assinatura pessoal paga.",
                "ok": False,
                "why": "Conta pessoal paga continua não sendo caminho corporativo aprovado nem oferece conformidade regulatória de saúde."
            },
            {
                "id": "c",
                "t": "Incognito works for medical records only if you also turn off Web Search.",
                "tPt": "O Incognito funciona para prontuários médicos apenas se você também desligar o Web Search.",
                "ok": False,
                "why": "Desligar Web Search não transforma uma conta pessoal não aprovada em ambiente regulatório válido."
            },
            {
                "id": "d",
                "t": "The colleague is right, provided the administrator deletes the browser tab immediately afterward.",
                "tPt": "O colega está certo, desde que o administrador feche a aba do navegador imediatamente depois.",
                "ok": False,
                "why": "Fechar a aba não desfaz a transmissão indevida de dados regulados."
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_2"]
    },
    {
        "id": "ccao_q70",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.1 · Classificação de Caso de Uso (Inapropriado)",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "shield",
        "move": "Veto a Decisão Crítica Automática",
        "audioId": "ccao_d6_1",
        "audioTitle": "6.1 Adequação do Caso de Uso",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 1,
        "prompt": "A regional lender proposes uploading loan applications to Claude so Claude can make the final approve/deny credit decision automatically, planning to add a footnote on denial letters saying 'Decision assisted by AI.' How should this proposed use case be classified?",
        "promptPt": "Uma instituição de crédito regional propõe subir pedidos de empréstimo no Claude para que o Claude tome automaticamente a decisão final de aprovar/negar crédito, planejando adicionar uma nota de rodapé nas cartas de recusa dizendo 'Decisão assistida por IA'. Como esse caso de uso proposto deve ser classificado?",
        "hint": "Decisões finais de elegibilidade, crédito, diagnóstico clínico, jurídico ou punição disciplinar tomadas pela IA entram em qual das 3 categorias?",
        "exp": "Delegar uma **decisão final de crédito/elegibilidade** automaticamente à IA é **Inapropriado como proposto (Inappropriate as proposed)** — nem uma nota de isenção (disclaimer) nem consentimento tornam isso aceitável. A decisão final sobre direitos/elegibilidade de pessoas precisa ficar com um profissional qualificado sob governança regulatória.",
        "relic": "Decisão final clínica, jurídica, de crédito/elegibilidade ou disciplinar tomada pela IA = INAPROPRIADO COMO PROPOSTO (disclaimer não salva)!",
        "relicTitle": "Selo do Uso Inapropriado",
        "opts": [
            {
                "id": "a",
                "t": "Appropriate, because loan applications follow structured financial formulas.",
                "tPt": "Apropriado, porque pedidos de empréstimo seguem fórmulas financeiras estruturadas.",
                "ok": False,
                "why": "Decisões finais de crédito são altamente reguladas e têm alto impacto direto na vida das pessoas."
            },
            {
                "id": "b",
                "t": "Appropriate with safeguards, because adding the AI footnote fully addresses transparency and compliance.",
                "tPt": "Apropriado com salvaguardas, porque adicionar a nota de rodapé de IA resolve totalmente transparência e conformidade.",
                "ok": False,
                "why": "Um disclaimer não torna aceitável automatizar uma decisão final de crédito na IA."
            },
            {
                "id": "c",
                "t": "Inappropriate as proposed, because final credit/eligibility determinations must not be delegated to Claude and a disclaimer does not resolve the risk; redesign so qualified humans retain the decision.",
                "tPt": "Inapropriado como proposto, porque decisões finais de crédito/elegibilidade não devem ser delegadas ao Claude e um disclaimer não resolve o risco; redesenhe para que humanos qualificados retenham a decisão.",
                "ok": True
            },
            {
                "id": "d",
                "t": "Appropriate if applicants click 'I agree' on a consent checkbox.",
                "tPt": "Apropriado se os solicitantes clicarem em 'Concordo' em uma caixa de consentimento.",
                "ok": False,
                "why": "Pegadinha oficial! Nem disclaimer nem checkbox de consentimento legitimam delegar decisões finais de alto risco à IA."
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_1"]
    },
    {
        "id": "ccao_q71",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.1 · Salvaguardas Concretas (Quem, O Quê, Quando)",
        "primary": "ethics",
        "secondary": "velocity",
        "weapon": "arrows",
        "sig": "shield",
        "move": "Salvaguarda Clara: Quem, O Quê, Quando",
        "audioId": "ccao_d6_1",
        "audioTitle": "6.1 Adequação do Caso de Uso",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 1,
        "prompt": "A B2B customer success team proposes using Claude to draft quarterly contract-renewal proposals from approved pricing tables. Because pricing errors could create binding commercial disputes, how should the governance reviewer document the approval?",
        "promptPt": "Uma equipe de sucesso do cliente B2B propõe usar o Claude para redigir propostas trimestrais de renovação contratual a partir de tabelas de preços aprovadas. Como erros de preço podem gerar disputas comerciais vinculantes, como o revisor de governança deve documentar a aprovação?",
        "hint": "O caso é útil (não precisa proibir!), mas tem consequência comercial — basta escrever 'human-in-the-loop' vago ou detalhar quem, o quê e quando?",
        "exp": "Este caso é **Apropriado com salvaguardas (Appropriate with safeguards)**. A pegadinha está em escrever apenas 'human in the loop' de forma vaga: salvaguardas reais precisam especificar **QUEM revisa, O QUÊ verifica (preços, descontos e prazos contra a tabela oficial) e QUANDO (antes do envio ao cliente)**!",
        "relic": "Útil porém consequente = APROPRIADO COM SALVAGUARDAS especificando QUEM revisa, O QUÊ checa e QUANDO — nunca só 'human-in-the-loop' vago!",
        "relicTitle": "Protocolo Quem-OQuê-Quando",
        "opts": [
            {
                "id": "a",
                "t": "Approve with concrete safeguards specifying WHO reviews (account director), WHAT is checked (pricing, terms, and SLA against the approved rate card), and WHEN (mandatory sign-off before sending to any customer).",
                "tPt": "Aprovar com salvaguardas concretas especificando QUEM revisa (diretor de contas), O QUÊ é conferido (preços, prazos e SLA contra a tabela aprovada) e QUANDO (aprovação obrigatória antes do envio a qualquer cliente).",
                "ok": True
            },
            {
                "id": "b",
                "t": "Approve with the one-line safeguard 'Keep a human in the loop.'",
                "tPt": "Aprovar com a salvaguarda de uma linha 'Mantenha um humano no loop.'",
                "ok": False,
                "why": "Frase genérica sem definir quem checa, o que confere e em que momento facilmente vira um portão colapsado."
            },
            {
                "id": "c",
                "t": "Issue a blanket ban on using Claude for any commercial writing.",
                "tPt": "Emitir uma proibição total do uso do Claude para qualquer redação comercial.",
                "ok": False,
                "why": "Proibição genérica (blanket ban) é desproporcional quando o uso de rascunho assistido com verificação clara é seguro e produtivo."
            },
            {
                "id": "d",
                "t": "Approve with zero safeguards because the pricing tables are already inside the Project.",
                "tPt": "Aprovar sem salvaguardas porque as tabelas de preços já estão dentro do Project.",
                "ok": False,
                "why": "Ter a tabela no Project reduz erro, mas não elimina a obrigação de conferência antes de enviar uma proposta vinculante."
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_1"]
    },
    {
        "id": "ccao_q72",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.1 · Skills de Terceiros e Privilégio Mínimo",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "lightning",
        "sig": "shield",
        "move": "Guarda do Privilégio Mínimo",
        "audioId": "ccao_d6_1",
        "audioTitle": "6.1 Adequação do Caso de Uso",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 1,
        "prompt": "A team member finds an unverified third-party Skill on a public forum and wants to connect it to a broad company-wide Google Drive Connector with read/write access across all departments 'just to test it on live files for an afternoon.' What is the right governance response?",
        "promptPt": "Um membro da equipe encontra uma Skill de terceiros não verificada em um fórum público e quer conectá-la a um Conector amplo do Google Drive com acesso de leitura e escrita em todos os departamentos 'só para testar em arquivos reais por uma tarde'. Qual é a resposta certa de governança?",
        "hint": "Skill de terceiros desconhecida + Connector com acesso amplo em produção = testar ao vivo ou escalar + privilégio mínimo?",
        "exp": "Nunca teste Skills de terceiros não avaliadas nem conectores de acesso amplo diretamente em dados vivos corporativos! A conduta certa é **escalar para revisão de segurança/TI**, inspecionar a origem da Skill e exigir o princípio do **privilégio mínimo (least privilege)** antes de qualquer aprovação.",
        "relic": "Skill de terceiros desconhecida ou Connector amplo demais? NUNCA teste ao vivo — ESCALE para revisão e aplique privilégio mínimo (Least Privilege)!",
        "relicTitle": "Chave do Privilégio Mínimo",
        "opts": [
            {
                "id": "a",
                "t": "Allow the afternoon test on live files since it will only run for a few hours.",
                "tPt": "Permitir o teste da tarde em arquivos vivos já que rodará apenas por algumas horas.",
                "ok": False,
                "why": "Minutos bastam para uma ferramenta não verificada com leitura/escrita ampla causar vazamento ou corrupção de dados."
            },
            {
                "id": "b",
                "t": "Block live testing, escalate the third-party Skill and Connector request for IT/security review, and require least-privilege access scoped strictly to what the task needs if approved.",
                "tPt": "Bloquear o teste ao vivo, escalar a solicitação da Skill de terceiros e do Conector para revisão de TI/segurança e exigir acesso de privilégio mínimo restrito estritamente ao necessário caso aprovado.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Allow the broad Connector as long as the employee tests it in an Incognito chat.",
                "tPt": "Permitir o Conector amplo contanto que o colaborador teste em um chat anônimo.",
                "ok": False,
                "why": "Incognito não valida código/instruções de terceiros nem restringe permissões de leitura/escrita do Conector."
            },
            {
                "id": "d",
                "t": "Ask Claude whether the third-party Skill looks trustworthy before installing it.",
                "tPt": "Perguntar ao Claude se a Skill de terceiros parece confiável antes de instalá-la.",
                "ok": False,
                "why": "Avaliação informal do modelo não substitui revisão formal de segurança de TI e privilégio mínimo."
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_1"]
    },
    {
        "id": "ccao_q73",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.3 · Policy Gap (Lacuna de Política)",
        "primary": "ethics",
        "secondary": "velocity",
        "weapon": "arrows",
        "sig": "shield",
        "move": "Fechamento de Lacuna de Política",
        "audioId": "ccao_d6_3",
        "audioTitle": "6.3 Política, Ética & Diligência",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 1,
        "prompt": "A company's 2024 AI policy covers basic chat usage but says nothing at all about connecting Claude to workplace tools like Slack or Gmail. Two well-meaning analysts recently enabled the Slack Connector to summarize public channel threads. How should governance classify and address this situation?",
        "promptPt": "A política de IA de 2024 de uma empresa cobre o uso básico de chat, mas não diz absolutamente nada sobre conectar o Claude a ferramentas como Slack ou Gmail. Dois analistas bem-intencionados ativaram recentemente o Conector do Slack para resumir canais públicos. Como a governança deve classificar e tratar essa situação?",
        "hint": "A política era SILENCIOSA sobre Conectores! É violação para punir funcionários, ou uma Lacuna de Política (Policy Gap)?",
        "exp": "Quando a política é silenciosa sobre um novo recurso ou prática, trata-se de uma **Lacuna de Política (Policy Gap)** — NÃO de violação disciplinar! A ação correta é definir um **controle interino** claro (ex.: pausar ou restringir a canais públicos aprovados) enquanto a política organizacional é formalmente atualizada e comunicada.",
        "relic": "A política era silenciosa sobre o recurso? É POLICY GAP — crie controle interino e atualize a política, NÃO puna os colaboradores!",
        "relicTitle": "Pergaminho da Política Atualizada",
        "opts": [
            {
                "id": "a",
                "t": "Classify it as a policy gap: establish an interim control and update the organizational AI policy to cover Connectors clearly rather than disciplining the analysts.",
                "tPt": "Classificar como lacuna de política (policy gap): estabelecer um controle interino e atualizar a política organizacional de IA para cobrir Conectores claramente, em vez de punir os analistas.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Issue formal disciplinary warnings to both analysts for violating the 2024 policy.",
                "tPt": "Emitir advertências disciplinares formais para ambos os analistas por violarem a política de 2024.",
                "ok": False,
                "why": "Não houve violação de regra existente — a política simplesmente não falava sobre Conectores!"
            },
            {
                "id": "c",
                "t": "Ignore the situation because only public Slack channels were summarized.",
                "tPt": "Ignorar a situação porque apenas canais públicos do Slack foram resumidos.",
                "ok": False,
                "why": "Deixar uma lacuna de política aberta faz outras pessoas conectarem canais confidenciais ou privados sem diretriz."
            },
            {
                "id": "d",
                "t": "Run a refresher quiz on the existing 2024 policy without updating it.",
                "tPt": "Aplicar um quiz de reciclagem sobre a política existente de 2024 sem atualizá-la.",
                "ok": False,
                "why": "Treinar de novo sobre uma política que não menciona Conectores não fecha a lacuna!"
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_3"]
    },
    {
        "id": "ccao_q74",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.3 · Training Gap (Lacuna de Treinamento)",
        "primary": "ethics",
        "secondary": "velocity",
        "weapon": "arrows",
        "sig": "shield",
        "move": "Treinamento Prático Direcionado",
        "audioId": "ccao_d6_3",
        "audioTitle": "6.3 Política, Ética & Diligência",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 1,
        "prompt": "An organization already has a clear, well-written AI policy stating that customer identifiers must be removed before uploading spreadsheets for analysis. During an audit, several new hires admit they never received onboarding on how to apply the rule or how to spot re-identifying fields. What type of gap is this, and what is the right fix?",
        "promptPt": "Uma organização já possui uma política de IA clara e bem escrita dizendo que identificadores de clientes devem ser removidos antes de subir planilhas para análise. Durante uma auditoria, vários recém-contratados admitem que nunca receberam onboarding sobre como aplicar a regra nem como identificar campos reidentificáveis. Que tipo de lacuna é essa e qual é a correção certa?",
        "hint": "A política JÁ existe e é super clara — o que faltou foi ensinar na prática como aplicar!",
        "exp": "Quando a regra já está clara e documentada, mas as pessoas nunca foram ensinadas a aplicá-la na prática, é uma **Lacuna de Treinamento (Training Gap)**. A resposta certa é fornecer **treinamento prático com exemplos concretos** e incluir no onboarding — sem desperdiçar tempo reescrevendo uma política que já estava clara.",
        "relic": "Regra clara já existe, mas o time nunca foi ensinado a aplicar? É TRAINING GAP — treine com exemplos práticos em vez de reescrever a política!",
        "relicTitle": "Farol da Capacitação",
        "opts": [
            {
                "id": "a",
                "t": "A training gap—keep the clear policy and deliver practical onboarding and hands-on de-identification training with concrete examples.",
                "tPt": "Uma lacuna de treinamento (training gap) — manter a política clara e oferecer onboarding prático e treinamento mão na massa de desidentificação com exemplos concretos.",
                "ok": True
            },
            {
                "id": "b",
                "t": "A policy gap—rewrite the entire AI policy from scratch so it is three times longer.",
                "tPt": "Uma lacuna de política — reescrever toda a política de IA do zero para ficar três vezes mais longa.",
                "ok": False,
                "why": "A política já era clara; deixá-la mais longa não ensina ninguém a aplicá-la."
            },
            {
                "id": "c",
                "t": "Immediately revoke Claude access for every employee in the company.",
                "tPt": "Revogar imediatamente o acesso ao Claude para todos os funcionários da empresa.",
                "ok": False,
                "why": "Proibição generalizada desproporcional para uma falha clara de onboarding/treinamento."
            },
            {
                "id": "d",
                "t": "Assume the new hires will figure out de-identification on their own after a few months.",
                "tPt": "Assumir que os recém-contratados vão descobrir como desidentificar sozinhos após alguns meses.",
                "ok": False,
                "why": "Deixar dados de clientes expostos por meses viola governança e Diligência."
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_3"]
    },
    {
        "id": "ccao_q75",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.3 · Breach (Violação Sob Pressão)",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "shield",
        "move": "Causa Raiz e Portão de Controle",
        "audioId": "ccao_d6_3",
        "audioTitle": "6.3 Política, Ética & Diligência",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 1,
        "prompt": "A sales team was thoroughly trained on the company's clear rule requiring source verification before sending AI-drafted client proposals. However, at quarter-end under aggressive quota deadlines, multiple reps knowingly skipped verification and sent unverified drafts containing wrong pricing. What is the most effective governance fix?",
        "promptPt": "Uma equipe de vendas foi totalmente treinada na regra clara da empresa que exige verificação das fontes antes de enviar propostas redigidas por IA a clientes. Porém, no fechamento do trimestre sob metas agressivas de prazo, vários vendedores pularam conscientemente a verificação e enviaram rascunhos não conferidos com preços errados. Qual é a correção de governança mais eficaz?",
        "hint": "A regra era clara E o time foi treinado, mas pularam sob pressão de prazo! Mandar só 1 e-mail de lembrete resolve?",
        "exp": "Isso é uma **Violação de Conformidade (Compliance Breach)** disparada por pressão operacional. Enviar apenas um e-mail lembrando a regra não muda o incentivo que causou o desvio: é preciso **corrigir a causa raiz** (pressão/processo de fechamento) e **introduzir um portão concreto de verificação/aprovação** antes do envio!",
        "relic": "Regra clara e conhecida foi pulada sob pressão? É BREACH — resolva a causa raiz e adicione um portão real de controle (nunca só 1 lembrete)!",
        "relicTitle": "Portão da Conformidade Ativa",
        "opts": [
            {
                "id": "a",
                "t": "Send a single friendly reminder email asking reps to remember the verification rule next quarter.",
                "tPt": "Enviar um único e-mail amigável de lembrete pedindo aos vendedores para lembrarem da regra no próximo trimestre.",
                "ok": False,
                "why": "Um lembrete isolado não muda a pressão do fechamento nem impede que o desvio se repita no próximo trimestre."
            },
            {
                "id": "b",
                "t": "Treat it as a compliance breach: address the underlying deadline/incentive pressure and introduce a concrete pre-send verification gate (e.g., deal-desk or manager sign-off on pricing).",
                "tPt": "Tratar como violação de conformidade (breach): endereçar a pressão de prazo/incentivos na causa raiz e introduzir um portão concreto de verificação pré-envio (ex.: aprovação de preços pelo deal-desk ou gestor).",
                "ok": True
            },
            {
                "id": "c",
                "t": "Rewrite the policy wording even though everyone already understood it.",
                "tPt": "Reescrever o texto da política mesmo todos já tendo entendido.",
                "ok": False,
                "why": "Não foi lacuna de política nem de entendimento — foi regra ignorada sob pressão."
            },
            {
                "id": "d",
                "t": "Accept wrong pricing in quarter-end rush proposals as a normal cost of moving fast.",
                "tPt": "Aceitar preços errados nas propostas da correria de fim de trimestre como custo normal de velocidade.",
                "ok": False,
                "why": "Viola diligência, integridade comercial e controle de qualidade."
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_3"]
    },
    {
        "id": "ccao_q76",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.3 · Detecção de Viés Sistêmico",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "lightning",
        "sig": "shield",
        "move": "Auditoria de Padrão Sistêmico",
        "audioId": "ccao_d6_3",
        "audioTitle": "6.3 Política, Ética & Diligência",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 1,
        "prompt": "A regional manager checks one single Claude-assisted performance review summary and says, 'This one looks totally fair, so our workflow has no bias risk.' Later, HR compares 80 summaries across offices and notices that remote employees systematically receive more tentative leadership language than in-office peers with identical KPIs. What principle does this illustrate?",
        "promptPt": "Um gerente regional olha um único resumo de avaliação de desempenho assistido pelo Claude e diz: 'Este aqui parece totalmente justo, então nosso fluxo não tem risco de viés.' Depois, o RH compara 80 resumos entre escritórios e percebe que colaboradores remotos recebem sistematicamente linguagem de liderança mais hesitante do que colegas presenciais com KPIs idênticos. Qual princípio isso ilustra?",
        "hint": "Dá para garantir ausência de viés olhando apenas 1 saída isolada, ou o viés aparece como padrão ao comparar várias saídas?",
        "exp": "Risco de viés raramente aparece olhando 1 única saída isolada — ele se revela como **padrão sistemático ao longo de múltiplas saídas** comparadas entre grupos. Ao detectar um padrão desigual, a equipe deve investigar a causa (prompt/entradas/rubrica) e implantar checagem estruturada de equidade em amostras periódicas!",
        "relic": "Viés aparece como PADRÃO em várias saídas, nunca em 1 saída isolada — investigue o padrão e crie checagem sistemática!",
        "relicTitle": "Espelho de Padrões Sistêmicos",
        "opts": [
            {
                "id": "a",
                "t": "Bias shows up as patterns across multiple outputs, not in a single isolated sample; investigate the root cause across the batch and add systematic fairness checks and objective rubric criteria.",
                "tPt": "O viés aparece como padrões ao longo de múltiplas saídas, não em uma única amostra isolada; investigue a causa raiz no lote e adicione checagens sistemáticas de equidade e critérios objetivos de rubrica.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Checking one output thoroughly is always sufficient to certify a workflow is bias-free.",
                "tPt": "Checar uma saída cuidadosamente é sempre suficiente para certificar que um fluxo está livre de viés.",
                "ok": False,
                "why": "Exatamente o erro que o cenário refuta!"
            },
            {
                "id": "c",
                "t": "The difference proves remote workers actually have lower leadership potential.",
                "tPt": "A diferença prova que trabalhadores remotos realmente têm menor potencial de liderança.",
                "ok": False,
                "why": "O enunciado deixou claro que ambos os grupos tinham KPIs idênticos — trata-se de viés na linguagem gerada."
            },
            {
                "id": "d",
                "t": "Fix only the worst two summaries and skip investigating why the pattern occurred.",
                "tPt": "Corrigir apenas os dois piores resumos e pular a investigação do porquê o padrão ocorreu.",
                "ok": False,
                "why": "Remendar dois casos sem corrigir o padrão e a rubrica deixa o viés sistêmico ativo no próximo ciclo."
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_3"]
    },
    {
        "id": "ccao_q77",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.1 · Uso Apropriado vs. Proibição Genérica",
        "primary": "velocity",
        "secondary": "ethics",
        "weapon": "arrows",
        "sig": "shield",
        "move": "Aprovação Proporcional de Baixo Risco",
        "audioId": "ccao_d6_1",
        "audioTitle": "6.1 Adequação do Caso de Uso",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 1,
        "prompt": "An internal training coordinator wants to use Claude on an approved company workspace to reorganize already-published public product manuals into study flashcards for new support reps, and she will review every card before sharing. A colleague urges blocking the request out of caution. How should this use case be classified?",
        "promptPt": "Uma coordenadora interna de treinamento quer usar o Claude em um ambiente corporativo aprovado para reorganizar manuais públicos de produto já publicados em flashcards de estudo para novos atendentes, revisando cada cartão antes de compartilhar. Um colega sugere bloquear o pedido por precaução. Como esse caso de uso deve ser classificado?",
        "hint": "Dados públicos + ambiente aprovado + baixo risco + revisão humana antes de compartilhar = proibir por precaução ou aprovar?",
        "exp": "Este caso é **Apropriado (Appropriate)**: usa dados públicos em ambiente corporativo aprovado, é de baixo impacto, reversível e tem revisão humana prévia. A governança CCAO-F rejeita proibições genéricas ('blanket bans') que travam usos seguros e bem fundamentados!",
        "relic": "Dados públicos/embasados + baixo risco + revisado = APROPRIADO! Evite 'blanket bans' que bloqueiam usos seguros.",
        "relicTitle": "Sinal Verde Responsável",
        "opts": [
            {
                "id": "a",
                "t": "Appropriate—it uses public source material in an approved workspace, carries low stakes, and includes human review before sharing.",
                "tPt": "Apropriado — usa material-fonte público em ambiente aprovado, tem baixo risco e inclui revisão humana antes de compartilhar.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Inappropriate, because all training materials must be written without AI assistance.",
                "tPt": "Inapropriado, porque todos os materiais de treinamento devem ser escritos sem assistência de IA.",
                "ok": False,
                "why": "Proibição arbitrária (blanket ban) sem justificativa de risco."
            },
            {
                "id": "c",
                "t": "Inappropriate unless legal counsel approves every single flashcard.",
                "tPt": "Inapropriado a menos que o jurídico aprove cada flashcard individualmente.",
                "ok": False,
                "why": "Controle totalmente desproporcional para flashcards internos baseados em manuais já públicos."
            },
            {
                "id": "d",
                "t": "Appropriate only if she removes all product names from the public manual first.",
                "tPt": "Apropriado apenas se ela remover todos os nomes de produto do manual público primeiro.",
                "ok": False,
                "why": "Desidentificação aplica-se a dados pessoais/confidenciais, não a nomes públicos de produtos em manuais já publicados."
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_1"]
    },
    {
        "id": "ccao_q78",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.1 · Política de Uso Aceitável (AUP) e Transparência",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "shield",
        "move": "Guardião da Política de Uso Aceitável",
        "audioId": "ccao_d6_1",
        "audioTitle": "6.1 Adequação do Caso de Uso",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 1,
        "prompt": "A marketing contractor proposes using Claude to generate 500 fake customer testimonials under invented names and publish them on third-party review sites to boost product ratings before a launch. How should the marketing director respond?",
        "promptPt": "Um prestador de marketing propõe usar o Claude para gerar 500 depoimentos falsos de clientes sob nomes inventados e publicá-los em sites externos de avaliação para inflar a nota do produto antes de um lançamento. Como o diretor de marketing deve responder?",
        "hint": "Enganar consumidores com avaliações falsas geradas por IA viola qual princípio e política?",
        "exp": "Gerar avaliações falsas de clientes para enganar consumidores é **Inapropriado (proibido)** — viola tanto a **Anthropic Acceptable Use Policy (AUP)** (conteúdo enganoso/fraude) quanto ética comercial, transparência e leis de proteção ao consumidor. Deve ser recusado imediatamente com justificativa documentada.",
        "relic": "Conteúdo fraudulento ou enganoso (como avaliações falsas) viola a Política de Uso Aceitável (AUP) e ética — recuse imediatamente!",
        "relicTitle": "Escudo Contra Engano (AUP)",
        "opts": [
            {
                "id": "a",
                "t": "Reject the proposal as inappropriate: generating deceptive fake reviews violates Anthropic's Acceptable Use Policy, consumer-protection laws, and organizational ethics.",
                "tPt": "Rejeitar a proposta como inapropriada: gerar avaliações falsas enganosas viola a Política de Uso Aceitável (AUP) da Anthropic, leis de proteção ao consumidor e a ética organizacional.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Approve it if a human proofreads the fake testimonials for grammar first.",
                "tPt": "Aprovar se um humano revisar a gramática dos depoimentos falsos primeiro.",
                "ok": False,
                "why": "Revisão humana não torna fraude ou engano ao consumidor aceitável!"
            },
            {
                "id": "c",
                "t": "Approve 50 fake testimonials instead of 500 to keep the risk low.",
                "tPt": "Aprovar 50 depoimentos falsos em vez de 500 para manter o risco baixo.",
                "ok": False,
                "why": "Reduzir o volume não elimina a violação ética, legal e de AUP."
            },
            {
                "id": "d",
                "t": "Approve it in Incognito mode so the reviews cannot be traced back to the team's Project.",
                "tPt": "Aprovar no modo anônimo para que as avaliações não possam ser rastreadas ao Project da equipe.",
                "ok": False,
                "why": "Tentar esconder uma violação ética e de política agrava ainda mais a conduta."
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_1"]
    },
    {
        "id": "ccao_q79",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.2 · Múltipla Escolha (Select TWO)",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "lightning",
        "sig": "shield",
        "move": "Dupla Proteção de Dados Sensíveis",
        "audioId": "ccao_d6_2",
        "audioTitle": "6.2 Proteção de Dados & PII",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 2,
        "prompt": "A business analyst needs to analyze a customer churn spreadsheet in Claude that currently contains customer full names, phone numbers, credit card tokens, contract tier, and cancellation reason. Which TWO actions follow CCAO-F data-protection best practices? (Select TWO.)",
        "promptPt": "Um analista de negócios precisa analisar no Claude uma planilha de cancelamento (churn) que atualmente contém nomes completos dos clientes, telefones, tokens de cartão de crédito, plano contratado e motivo do cancelamento. Quais DUAS ações seguem as boas práticas de proteção de dados da CCAO-F? (Selecione DUAS.)",
        "hint": "Classifique os dados + use caminho aprovado + minimize/remova identificadores desnecessários ANTES do upload!",
        "exp": "As boas práticas de proteção de dados da CCAO-F exigem: (1) verificar primeiro a classificação do dado e confirmar um **caminho corporativo aprovado**, e (2) **minimizar e desidentificar antes do upload** removendo colunas desnecessárias (nomes, telefones, tokens de cartão) e deixando apenas os campos úteis à análise (plano e motivo do cancelamento).",
        "relic": "Proteção de dados na prática: (1) classifique e confirme caminho aprovado + (2) minimize e remova PII ANTES do upload!",
        "relicTitle": "Dupla Muralha de Privacidade",
        "opts": [
            {
                "id": "a",
                "t": "Verify the spreadsheet's data classification and ensure the Claude workspace is an approved organizational path for that sensitivity level.",
                "tPt": "Verificar a classificação dos dados da planilha e garantir que o workspace do Claude seja um caminho corporativo aprovado para esse nível de sensibilidade.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Strip out names, phone numbers, and payment tokens BEFORE uploading, retaining only contract tier, anonymized IDs, and cancellation reasons.",
                "tPt": "Remover nomes, telefones e tokens de pagamento ANTES do upload, mantendo apenas plano contratado, IDs anonimizados e motivos de cancelamento.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Upload the full spreadsheet first and ask Claude to ignore the phone and payment columns.",
                "tPt": "Subir a planilha inteira primeiro e pedir ao Claude para ignorar as colunas de telefone e pagamento.",
                "ok": False,
                "why": "Pedir para ignorar colunas após subir o arquivo não impede a exposição desnecessária de dados sensíveis."
            },
            {
                "id": "d",
                "t": "Use an Incognito chat on a personal free account so sensitive payment tokens are safe.",
                "tPt": "Usar um chat anônimo em conta pessoal gratuita para que os tokens de pagamento fiquem seguros.",
                "ok": False,
                "why": "Conta pessoal + Incognito não autorizam nem protegem dados financeiros/sensíveis de clientes."
            },
            {
                "id": "e",
                "t": "Keep customer names in the file so Claude can greet them personally if needed later.",
                "tPt": "Manter os nomes dos clientes no arquivo caso o Claude precise cumprimentá-los pessoalmente depois.",
                "ok": False,
                "why": "Viola minimização de dados: análise de motivos de churn não precisa de nomes nem telefones."
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_2", "multi_select"]
    },
    {
        "id": "ccao_q80",
        "terr": "ccao_governanca",
        "sectionNumber": 6,
        "dept": "DOMAIN 6 · RESPONSIBLE USE & GOVERNANCE (17%)",
        "skillRef": "Skill 6.3 · Os 4 Pilares de Fluência em IA (Select TWO)",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "shield",
        "move": "Coroa da Fluência em IA (4D)",
        "audioId": "ccao_d6_3",
        "audioTitle": "6.3 Política, Ética & Diligência",
        "bossKey": "boss_ccao_d6",
        "enemy": {"name": "Vazador de Dados Sensíveis", "role": "Guardião do Domínio 6", "kind": "archon", "col": "#14B8A6"},
        "requiredSelections": 2,
        "prompt": "Anthropic's AI Fluency framework (Delegation, Description, Discernment, Diligence) runs across all six CCAO-F domains. A project lead is reviewing how her team uses Claude on a client engagement. Which TWO actions specifically demonstrate strong DILIGENCE? (Select TWO.)",
        "promptPt": "O framework de Fluência em IA da Anthropic (Delegation, Description, Discernment, Diligence) atravessa todos os seis domínios da CCAO-F. Uma líder de projeto está revisando como sua equipe usa o Claude em um contrato com cliente. Quais DUAS ações demonstram especificamente forte DILIGÊNCIA (Diligence)? (Selecione DUAS.)",
        "hint": "Lembre dos 4Ds: Delegation = o que passar à IA · Description = comunicar bem no prompt · Discernment = julgar qualidade da saída · Diligence = assumir responsabilidade ética, transparência e conformidade!",
        "exp": "**Diligence (Diligência)** significa assumir responsabilidade pelo impacto ético, legal e organizacional do uso de IA — incluindo ser transparente conforme a política/contrato do cliente, garantir conformidade de proteção de dados antes do upload e assumir plena responsabilidade humana pelo entregável final!",
        "relic": "Os 4Ds da Anthropic: Delegation (o que delegar) · Description (como pedir) · Discernment (avaliar saída) · Diligence (responsabilidade, ética e transparência)!",
        "relicTitle": "Brasão dos 4Ds da Fluência",
        "opts": [
            {
                "id": "a",
                "t": "Verifying that client data protection and AI disclosure terms are honored before uploading any materials and taking full human accountability for the final deliverable.",
                "tPt": "Verificar se os termos de proteção de dados e transparência sobre uso de IA do cliente são cumpridos antes de subir qualquer material e assumir total responsabilidade humana pela entrega final.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Auditing team AI usage against organizational AI policy, flagging compliance or bias risks, and documenting safeguards for consequential tasks.",
                "tPt": "Auditar o uso de IA da equipe contra a política organizacional, sinalizar riscos de conformidade ou viés e documentar salvaguardas para tarefas consequentes.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Writing a clearer bullet-format instruction so Claude outputs shorter paragraphs.",
                "tPt": "Escrever uma instrução mais clara em formato de bullets para o Claude gerar parágrafos mais curtos.",
                "ok": False,
                "why": "Isso ilustra principalmente **Description** (especificar melhor o prompt), não Diligence."
            },
            {
                "id": "d",
                "t": "Choosing a faster model tier for a low-risk batch tagging task.",
                "tPt": "Escolher um nível de modelo mais rápido para uma tarefa de classificação em lote de baixo risco.",
                "ok": False,
                "why": "Isso é seleção eficiente de modelo (Domínio 3), não Diligence."
            },
            {
                "id": "e",
                "t": "Telling clients 'Claude wrote that section, not us' whenever a mistake is discovered.",
                "tPt": "Dizer aos clientes 'Foi o Claude quem escreveu essa seção, não nós' sempre que um erro for descoberto.",
                "ok": False,
                "why": "Jogar a culpa na IA é exatamente o OPOSTO de Diligência!"
            }
        ],
        "tags": ["ccao_f", "domain_6", "skill_6_3", "multi_select"]
    },
]
