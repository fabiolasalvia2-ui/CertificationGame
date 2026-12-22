# -*- coding: utf-8 -*-
"""Original scenario-based bilingual (EN/PT) practice questions for CCAO-F v1.1:
Domain 1: Task Definition and Prompting (12 questions, 15% weight)
Domain 2: Output Evaluation and Quality Control (16 questions, 20% weight)
Includes realistic single-select and multi-select ('Select TWO') exam items.
"""

QUESTIONS_D1_D2 = [
    # =========================================================================
    # DOMAIN 1: TASK DEFINITION AND PROMPTING (15%) — 12 Questions (ccao_q1..q12)
    # =========================================================================
    {
        "id": "ccao_q1",
        "terr": "ccao_prompts",
        "sectionNumber": 1,
        "dept": "DOMAIN 1 · TASK DEFINITION & PROMPTING (15%)",
        "skillRef": "Skill 1.1 · Construção de Prompt",
        "primary": "finops",
        "secondary": "accuracy",
        "weapon": "arrows",
        "sig": "horn",
        "move": "Raio da Especificação Cristalina",
        "audioId": "ccao_d1_1",
        "audioTitle": "1.1 Anatomia do Prompt",
        "bossKey": "boss_ccao_d1",
        "enemy": {"name": "Esfinge da Instrução Ambígua", "role": "Guardiã do Domínio 1", "kind": "sphinx", "col": "#D97757"},
        "requiredSelections": 1,
        "prompt": "An account manager asks Claude: 'Write a renewal email for a key client.' The draft comes back polished, but it sounds generic and fails to mention the client's specific results or renewal terms. What is the most effective next step?",
        "promptPt": "Um gerente de contas pede ao Claude: 'Escreva um e-mail de renovação para um cliente importante.' O rascunho volta bem escrito, mas genérico e sem citar os resultados específicos do cliente nem as condições de renovação. Qual é o próximo passo mais eficaz?",
        "hint": "Antes de trocar de modelo ou adicionar adjetivos, pergunte: quais fatos internos e qual público o Claude não tinha como adivinhar?",
        "exp": "O problema não é a capacidade do modelo — é a falta de especificação no briefing. Fornecer público-alvo, fatos concretos da conta (resultados obtidos, termos de renovação) e objetivo explícito elimina a resposta genérica na raiz.",
        "relic": "Resposta genérica quase sempre é falta de contexto interno, público e objetivo — corrija o briefing antes de culpar o modelo!",
        "relicTitle": "Pergaminho da Especificação",
        "opts": [
            {
                "id": "a",
                "t": "Switch to a more capable model tier so it writes a stronger renewal pitch.",
                "tPt": "Trocar para um modelo de nível mais alto para que escreva uma proposta mais forte.",
                "ok": False,
                "why": "Pegadinha clássica do Domínio 1! Um modelo mais caro continua sem saber os fatos internos do cliente ou seus termos comerciais se você não informá-los."
            },
            {
                "id": "b",
                "t": "Add the target reader, the client's achieved metrics, the exact renewal terms, and the desired email length.",
                "tPt": "Adicionar o leitor-alvo, as métricas alcançadas pelo cliente, os termos exatos de renovação e o tamanho desejado do e-mail.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Add adjectives such as 'highly persuasive, executive-level, and personalized' to the original prompt.",
                "tPt": "Adicionar adjetivos como 'altamente persuasivo, nível executivo e personalizado' ao prompt original.",
                "ok": False,
                "why": "Adjetivos vagos não entregam os fatos que o Claude desconhece — ele continuaria escrevendo texto genérico ou inventando dados."
            },
            {
                "id": "d",
                "t": "Ask Claude to generate five variations and pick the one that sounds most convincing.",
                "tPt": "Pedir ao Claude para gerar cinco variações e escolher a que soar mais convincente.",
                "ok": False,
                "why": "Gerar 5 versões sem fornecer contexto real apenas produz 5 rascunhos genéricos diferentes."
            }
        ],
        "tags": ["ccao_f", "domain_1", "skill_1_1"]
    },
    {
        "id": "ccao_q2",
        "terr": "ccao_prompts",
        "sectionNumber": 1,
        "dept": "DOMAIN 1 · TASK DEFINITION & PROMPTING (15%)",
        "skillRef": "Skill 1.1 · Restrições Explícitas",
        "primary": "finops",
        "secondary": "ethics",
        "weapon": "arrows",
        "sig": "horn",
        "move": "Selo das Restrições Claras",
        "audioId": "ccao_d1_1",
        "audioTitle": "1.1 Anatomia do Prompt",
        "bossKey": "boss_ccao_d1",
        "enemy": {"name": "Esfinge da Instrução Ambígua", "role": "Guardiã do Domínio 1", "kind": "sphinx", "col": "#D97757"},
        "requiredSelections": 1,
        "prompt": "A sales operations lead uses Claude to draft promotional outreach for a Q4 software bundle. In the first draft, Claude adds an unauthorized '15% early-bird discount' and promises 24/7 phone support that the company does not offer. How should the prompt be improved?",
        "promptPt": "Um líder de operações de vendas usa o Claude para redigir uma divulgação promocional de um pacote de software do Q4. No primeiro rascunho, o Claude inclui um 'desconto antecipado de 15%' não autorizado e promete suporte telefônico 24/7 que a empresa não oferece. Como o prompt deve ser melhorado?",
        "hint": "Quando o Claude preenche lacunas inventando ofertas ou benefícios, qual ingrediente de prompt impede isso diretamente?",
        "exp": "Quando faltam restrições (constraints), o modelo tenta ser 'prestativo' adicionando incentivos comuns de mercado. Incluir restrições explícitas ('use apenas os benefícios e preços fornecidos; não invente descontos ou SLAs') fecha exatamente essa brecha.",
        "relic": "Claude inventou oferta ou benefício? Adicione uma restrição explícita: 'use somente os termos declarados'.",
        "relicTitle": "Cinturão de Restrições",
        "opts": [
            {
                "id": "a",
                "t": "Include explicit constraints stating that Claude must only reference the provided pricing and support tiers and must not introduce discounts or additional promises.",
                "tPt": "Incluir restrições explícitas determinando que o Claude cite apenas os preços e níveis de suporte fornecidos, sem introduzir descontos ou promessas extras.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Tell Claude to adopt the persona of a senior B2B marketing director.",
                "tPt": "Dizer ao Claude para adotar a persona de um diretor sênior de marketing B2B.",
                "ok": False,
                "why": "Definir uma persona ajuda no tom, mas não impede que o modelo inclua ofertas de mercado não autorizadas."
            },
            {
                "id": "c",
                "t": "Ask Claude to be more accurate and double-check company offerings before writing.",
                "tPt": "Pedir ao Claude para ser mais preciso e conferir duas vezes as ofertas da empresa antes de escrever.",
                "ok": False,
                "why": "Pedir 'seja preciso' é vago e o Claude não tem acesso às suas regras comerciais internas a menos que você as forneça explicitamente."
            },
            {
                "id": "d",
                "t": "Shorten the email to a single paragraph so there is less room for extra claims.",
                "tPt": "Encurtar o e-mail para um único parágrafo para haver menos espaço para promessas extras.",
                "ok": False,
                "why": "Reduzir o tamanho não impede o modelo de colocar um desconto inventado logo na primeira frase."
            }
        ],
        "tags": ["ccao_f", "domain_1", "skill_1_1"]
    },
    {
        "id": "ccao_q3",
        "terr": "ccao_prompts",
        "sectionNumber": 1,
        "dept": "DOMAIN 1 · TASK DEFINITION & PROMPTING (15%)",
        "skillRef": "Skill 1.1 · Formato & Escala Comparável",
        "primary": "accuracy",
        "secondary": "finops",
        "weapon": "trebuchet",
        "sig": "horn",
        "move": "Grade de Comparação Fixa",
        "audioId": "ccao_d1_1",
        "audioTitle": "1.1 Anatomia do Prompt",
        "bossKey": "boss_ccao_d1",
        "enemy": {"name": "Esfinge da Instrução Ambígua", "role": "Guardiã do Domínio 1", "kind": "sphinx", "col": "#D97757"},
        "requiredSelections": 1,
        "prompt": "A procurement analyst is evaluating six vendor proposals using Claude. Currently, Claude summarizes each vendor in free-form paragraphs, making it hard for the selection committee to compare them side by side. What prompt adjustment best solves this?",
        "promptPt": "Um analista de compras está avaliando seis propostas de fornecedores usando o Claude. Atualmente, o Claude resume cada fornecedor em parágrafos livres, dificultando a comparação lado a lado pelo comitê de seleção. Qual ajuste no prompt resolve melhor esse problema?",
        "hint": "Quando múltiplas saídas precisam ser comparadas objetivamente por um comitê, o que precisa ser fixado no pedido?",
        "exp": "Para comparar vários itens de forma justa e escaneável, o prompt deve definir um formato estruturado fixo (como tabela com colunas idênticas) e uma escala de avaliação explícita (ex.: 1 a 5 com definição de cada critério).",
        "relic": "Vai comparar fornecedores ou candidatos? Exija formato fixo (tabela) + critérios e escala padronizados!",
        "relicTitle": "Matriz da Comparação Justa",
        "opts": [
            {
                "id": "a",
                "t": "Ask Claude to write shorter narrative summaries for each vendor.",
                "tPt": "Pedir ao Claude para escrever resumos narrativos mais curtos para cada fornecedor.",
                "ok": False,
                "why": "Parágrafos menores continuam em texto livre e podem destacar critérios diferentes para cada fornecedor."
            },
            {
                "id": "b",
                "t": "Specify a fixed comparison table with identical criteria columns and a clearly defined 1–5 scoring scale.",
                "tPt": "Especificar uma tabela comparativa fixa com colunas de critérios idênticas e uma escala de pontuação 1–5 claramente definida.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Ask Claude to pick the single winning vendor and explain its reasoning in prose.",
                "tPt": "Pedir ao Claude para escolher o único fornecedor vencedor e explicar seu raciocínio em texto corrido.",
                "ok": False,
                "why": "Além de não ajudar o comitê a comparar os seis lado a lado, delegar a escolha final de compra à IA viola a regra de decisão humana."
            },
            {
                "id": "d",
                "t": "Paste all six proposals into one chat and ask Claude to rank them from best to worst without extra criteria.",
                "tPt": "Colar todas as seis propostas em um chat e pedir ao Claude para ordená-las da melhor para a pior sem critérios extras.",
                "ok": False,
                "why": "Sem critérios explícitos e formato fixo, o ranking fica subjetivo e impossível de auditar pelo comitê."
            }
        ],
        "tags": ["ccao_f", "domain_1", "skill_1_1"]
    },
    {
        "id": "ccao_q4",
        "terr": "ccao_prompts",
        "sectionNumber": 1,
        "dept": "DOMAIN 1 · TASK DEFINITION & PROMPTING (15%)",
        "skillRef": "Skill 1.2 · Decomposição & Checkpoints",
        "primary": "velocity",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "horn",
        "move": "Marcha em Etapas com Checkpoint",
        "audioId": "ccao_d1_2",
        "audioTitle": "1.2 Etapas & Checkpoints",
        "bossKey": "boss_ccao_d1",
        "enemy": {"name": "Esfinge da Instrução Ambígua", "role": "Guardiã do Domínio 1", "kind": "sphinx", "col": "#D97757"},
        "requiredSelections": 1,
        "prompt": "A communications manager needs to announce a new remote-work policy through four deliverables: an executive memo, an all-hands slide outline, an employee FAQ, and a manager talking-points sheet. All four must reflect the exact same eligibility rules and dates. What is the best prompting strategy?",
        "promptPt": "Uma gerente de comunicação precisa anunciar uma nova política de trabalho remoto em quatro materiais: um memorando executivo, um roteiro de slides para reunião geral, um FAQ para colaboradores e um guia de falas para gestores. Todos os quatro devem refletir exatamente as mesmas regras de elegibilidade e datas. Qual é a melhor estratégia de prompting?",
        "hint": "Quando vários materiais nascem da mesma fonte e não podem se contradizer, o que você deve confirmar ANTES de redigir cada peça?",
        "exp": "Confirmar primeiro um núcleo estruturado de fatos/mensagens compartilhado (checkpoint humano) garante uma única fonte de verdade. Só depois você deriva cada um dos quatro formatos a partir desse núcleo validado, evitando contradições entre peças.",
        "relic": "Várias peças a partir da mesma fonte? Confirme o núcleo compartilhado de fatos primeiro (checkpoint), depois gere cada formato!",
        "relicTitle": "Âncora da Fonte Única",
        "opts": [
            {
                "id": "a",
                "t": "Request all four deliverables in a single comprehensive prompt so Claude keeps them aligned automatically.",
                "tPt": "Pedir todos os quatro materiais em um único prompt abrangente para que o Claude os mantenha alinhados automaticamente.",
                "ok": False,
                "why": "Um único prompt gigante para 4 entregas distintas reduz profundidade, gera inconsistências e impede validar as regras antes de redigir tudo."
            },
            {
                "id": "b",
                "t": "Open four separate chats and draft each deliverable independently from the raw policy document.",
                "tPt": "Abrir quatro chats separados e redigir cada material de forma independente a partir do documento bruto da política.",
                "ok": False,
                "why": "Pegadinha clássica! Derivar cada peça isoladamente do documento bruto faz cada chat interpretar nuances ou ênfases de forma diferente."
            },
            {
                "id": "c",
                "t": "First extract and verify a shared core summary of key rules, dates, and messages; after approving it, generate each deliverable from that confirmed baseline.",
                "tPt": "Primeiro extrair e verificar um resumo central compartilhado das regras, datas e mensagens-chave; após aprová-lo, gerar cada material a partir dessa base confirmada.",
                "ok": True
            },
            {
                "id": "d",
                "t": "Draft the employee FAQ first and ask Claude to reuse the exact same text unchanged for executives and managers.",
                "tPt": "Redigir primeiro o FAQ dos colaboradores e pedir ao Claude para reutilizar exatamente o mesmo texto sem mudanças para executivos e gestores.",
                "ok": False,
                "why": "Públicos diferentes exigem enfoques e formatos distintos — o que precisa ser compartilhado é a base factual, não o texto idêntico."
            }
        ],
        "tags": ["ccao_f", "domain_1", "skill_1_2"]
    },
    {
        "id": "ccao_q5",
        "terr": "ccao_prompts",
        "sectionNumber": 1,
        "dept": "DOMAIN 1 · TASK DEFINITION & PROMPTING (15%)",
        "skillRef": "Skill 1.2 · Ideação vs. Pontuação",
        "primary": "finops",
        "secondary": "velocity",
        "weapon": "arrows",
        "sig": "horn",
        "move": "Separação Criativa e Analítica",
        "audioId": "ccao_d1_2",
        "audioTitle": "1.2 Etapas & Checkpoints",
        "bossKey": "boss_ccao_d1",
        "enemy": {"name": "Esfinge da Instrução Ambígua", "role": "Guardiã do Domínio 1", "kind": "sphinx", "col": "#D97757"},
        "requiredSelections": 1,
        "prompt": "A product marketing lead wants Claude to brainstorm bold campaign concepts for a new launch and then rigorously score them against budget, compliance, and timeline constraints. When she asks for both in one prompt, the ideas are safe and repetitive. Why, and how should she restructure the task?",
        "promptPt": "Uma líder de marketing de produto quer que o Claude faça um brainstorm de conceitos ousados de campanha para um novo lançamento e depois pontue rigorosamente esses conceitos contra orçamento, conformidade e prazo. Quando ela pede os dois em um único prompt, as ideias vêm tímidas e repetitivas. Por quê, e como ela deve reestruturar a tarefa?",
        "hint": "Criar ideias ousadas (divergência) e julgar com critérios rígidos (convergência) puxam o modelo em direções opostas!",
        "exp": "Misturar geração criativa aberta com critérios rígidos de avaliação no mesmo prompt faz o modelo se autocensurar e gerar ideias conservadoras. A abordagem correta é separar em 2 etapas: primeiro um prompt aberto focado em variedade criativa; depois um prompt estruturado com a rubrica rígida para pontuar as ideias.",
        "relic": "Nunca misture brainstorm livre e pontuação rigorosa no mesmo prompt — solte na ideação e aperte na avaliação!",
        "relicTitle": "Compasso Divergente-Convergente",
        "opts": [
            {
                "id": "a",
                "t": "Separate into two stages: use an open, exploratory prompt for idea generation first, then run a tightly constrained scoring prompt with explicit evaluation criteria.",
                "tPt": "Separar em duas etapas: usar primeiro um prompt aberto e exploratório para gerar ideias e depois rodar um prompt rígido de pontuação com critérios explícitos.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Add even stricter compliance rules to the single prompt so Claude knows where the creative boundaries are.",
                "tPt": "Adicionar regras de conformidade ainda mais rígidas ao prompt único para que o Claude saiba onde estão os limites criativos.",
                "ok": False,
                "why": "Mais restrições na etapa de ideação vão deixar as ideias ainda mais engessadas e repetitivas."
            },
            {
                "id": "c",
                "t": "Remove the scoring criteria entirely and rely only on intuition after brainstorming.",
                "tPt": "Remover totalmente os critérios de pontuação e confiar apenas na intuição após o brainstorm.",
                "ok": False,
                "why": "Você não precisa abrir mão da avaliação rigorosa — só precisa executá-la em uma etapa separada depois da geração."
            },
            {
                "id": "d",
                "t": "Ask Claude to generate 100 ideas in one prompt and automatically delete 97 of them before displaying the output.",
                "tPt": "Pedir ao Claude para gerar 100 ideias em um prompt e excluir automaticamente 97 delas antes de exibir o resultado.",
                "ok": False,
                "why": "Mistura criação e filtragem na mesma passagem e esconde opções potencialmente valiosas do julgamento humano."
            }
        ],
        "tags": ["ccao_f", "domain_1", "skill_1_2"]
    },
    {
        "id": "ccao_q6",
        "terr": "ccao_prompts",
        "sectionNumber": 1,
        "dept": "DOMAIN 1 · TASK DEFINITION & PROMPTING (15%)",
        "skillRef": "Skill 1.3 · Diagnóstico Cirúrgico",
        "primary": "velocity",
        "secondary": "finops",
        "weapon": "arrows",
        "sig": "horn",
        "move": "Ajuste Cirúrgico de Restrição",
        "audioId": "ccao_d1_3",
        "audioTitle": "1.3 Diagnóstico de Prompt",
        "bossKey": "boss_ccao_d1",
        "enemy": {"name": "Esfinge da Instrução Ambígua", "role": "Guardiã do Domínio 1", "kind": "sphinx", "col": "#D97757"},
        "requiredSelections": 1,
        "prompt": "An operations lead generates a quarterly update using Claude. All the facts, priorities, and logic in the draft are accurate and well organized, but it is 650 words long and needs to fit into a 200-word newsletter blurb with a warmer tone. What is the best way to iterate?",
        "promptPt": "Um líder de operações gera uma atualização trimestral usando o Claude. Todos os fatos, prioridades e a lógica do rascunho estão corretos e bem organizados, mas o texto tem 650 palavras e precisa caber em uma nota de 200 palavras para newsletter com tom mais acolhedor. Qual é a melhor forma de iterar?",
        "hint": "O conteúdo está excelente — só dois parâmetros específicos (tamanho e tom) precisam mudar!",
        "exp": "Quando o conteúdo já está correto e apenas tamanho/tom não batem, a iteração mais eficiente é pedir um ajuste direcionado preservando os fatos existentes, sem jogar fora o rascunho nem reescrever o prompt inteiro do zero.",
        "relic": "Conteúdo certo, mas tamanho ou tom errados? Ajuste APENAS essa restrição no follow-up sem descartar o que já ficou bom!",
        "relicTitle": "Bisturi da Iteração",
        "opts": [
            {
                "id": "a",
                "t": "Discard the thread and rewrite the entire original prompt from scratch with different background facts.",
                "tPt": "Descartar a conversa e reescrever todo o prompt original do zero com fatos de contexto diferentes.",
                "ok": False,
                "why": "Desperdício de trabalho: os fatos e a estrutura já estão certos — recomeçar do zero só perde tempo e pode introduzir novos desvios."
            },
            {
                "id": "b",
                "t": "Follow up in the same chat keeping the verified content intact while adding the 200-word limit and warmer newsletter tone.",
                "tPt": "Continuar no mesmo chat mantendo o conteúdo verificado intacto e adicionando apenas o limite de 200 palavras e o tom mais acolhedor de newsletter.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Switch to a faster model tier so its responses are naturally shorter.",
                "tPt": "Trocar para um modelo mais rápido para que suas respostas sejam naturalmente mais curtas.",
                "ok": False,
                "why": "Trocar o modelo não garante respeitar um limite exato de 200 palavras nem ajusta o tom desejado."
            },
            {
                "id": "d",
                "t": "Tell Claude 'make this better for our newsletter' without specifying length.",
                "tPt": "Dizer ao Claude 'melhore isso para nossa newsletter' sem especificar o tamanho.",
                "ok": False,
                "why": "Instrução vaga ('melhore') não resolve a lacuna concreta (200 palavras + tom mais acolhedor)."
            }
        ],
        "tags": ["ccao_f", "domain_1", "skill_1_3"]
    },
    {
        "id": "ccao_q7",
        "terr": "ccao_prompts",
        "sectionNumber": 1,
        "dept": "DOMAIN 1 · TASK DEFINITION & PROMPTING (15%)",
        "skillRef": "Skill 1.3 · Instrução Ambígua",
        "primary": "accuracy",
        "secondary": "finops",
        "weapon": "lightning",
        "sig": "horn",
        "move": "Lente da Instrução Precisa",
        "audioId": "ccao_d1_3",
        "audioTitle": "1.3 Diagnóstico de Prompt",
        "bossKey": "boss_ccao_d1",
        "enemy": {"name": "Esfinge da Instrução Ambígua", "role": "Guardiã do Domínio 1", "kind": "sphinx", "col": "#D97757"},
        "requiredSelections": 1,
        "prompt": "A project manager pastes a client proposal into Claude and writes: 'Please review this proposal.' Claude returns grammar and punctuation edits, but the project manager actually wanted feedback on missing scope boundaries and delivery risks. What caused this mismatch, and what is the best fix?",
        "promptPt": "Um gerente de projetos cola uma proposta comercial no Claude e escreve: 'Por favor, revise esta proposta.' O Claude devolve correções de gramática e pontuação, mas o gerente na verdade queria feedback sobre limites de escopo ausentes e riscos de entrega. O que causou esse desalinhamento e qual é a melhor correção?",
        "hint": "O verbo 'review' (revise) pode significar ortografia, tom, preço, jurídico ou risco — o Claude teve que adivinhar!",
        "exp": "'Revise' é uma instrução ambígua. A correção direta é afiar a instrução especificando exatamente quais dimensões avaliar (limites de escopo ausentes, premissas frágeis e riscos de prazo) e como organizar o retorno.",
        "relic": "Verbos vagos como 'revise' ou 'analise' fazem o Claude adivinhar o critério — diga exatamente O QUE avaliar!",
        "relicTitle": "Prisma da Instrução Clara",
        "opts": [
            {
                "id": "a",
                "t": "The verb 'review' is ambiguous; sharpen the instruction to explicitly ask for gaps in scope boundaries, hidden assumptions, and delivery risks.",
                "tPt": "O verbo 'revisar' é ambíguo; afie a instrução pedindo explicitamente lacunas nos limites de escopo, premissas ocultas e riscos de entrega.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Claude only checks grammar by default; add 'Act as a PMP-certified project manager' while keeping 'Please review this proposal.'",
                "tPt": "O Claude só checa gramática por padrão; adicione 'Aja como gerente de projetos PMP' mantendo 'Por favor, revise esta proposta.'",
                "ok": False,
                "why": "Apenas colocar um cargo/persona sem definir o critério de revisão ainda deixa o pedido ambíguo."
            },
            {
                "id": "c",
                "t": "Enable Web Search so Claude can research best practices for project proposals.",
                "tPt": "Ativar o Web Search para o Claude pesquisar boas práticas de propostas de projeto.",
                "ok": False,
                "why": "O problema não é falta de informação da web, e sim uma instrução vaga no prompt."
            },
            {
                "id": "d",
                "t": "Upload the proposal as a PDF instead of pasting text, because PDFs trigger strategic reviews.",
                "tPt": "Subir a proposta como PDF em vez de colar texto, porque PDFs acionam revisões estratégicas.",
                "ok": False,
                "why": "O formato do arquivo não muda o significado vago da instrução 'revise'."
            }
        ],
        "tags": ["ccao_f", "domain_1", "skill_1_3"]
    },
    {
        "id": "ccao_q8",
        "terr": "ccao_prompts",
        "sectionNumber": 1,
        "dept": "DOMAIN 1 · TASK DEFINITION & PROMPTING (15%)",
        "skillRef": "Skill 1.3 · Quando Parar de Iterar",
        "primary": "velocity",
        "secondary": "finops",
        "weapon": "arrows",
        "sig": "horn",
        "move": "Toque Final Humano",
        "audioId": "ccao_d1_3",
        "audioTitle": "1.3 Diagnóstico de Prompt",
        "bossKey": "boss_ccao_d1",
        "enemy": {"name": "Esfinge da Instrução Ambígua", "role": "Guardiã do Domínio 1", "kind": "sphinx", "col": "#D97757"},
        "requiredSelections": 1,
        "prompt": "An HR partner has iterated with Claude five times on a sensitive team restructuring email. The draft is now 95% ready, and only two nuanced sentences about team leadership still feel slightly off. Each new prompt round tweaks one sentence while breaking the other. What should the HR partner do now?",
        "promptPt": "Uma parceira de RH já iterou cinco vezes com o Claude em um e-mail sensível sobre reestruturação de equipe. O rascunho está 95% pronto, e apenas duas frases delicadas sobre a liderança ainda soam levemente estranhas. Cada nova rodada de prompt melhora uma frase mas estraga a outra. O que ela deve fazer agora?",
        "hint": "Quando as rodadas param de gerar avanço real (diminishing returns) e faltam só 2 frases, insistir no prompt economiza ou desperdiça tempo?",
        "exp": "Isso é o clássico ponto de retornos decrescentes (diminishing returns). Quando o rascunho está quase pronto e novas rodadas deixam de melhorar o resultado, a escolha mais produtiva e segura é parar de iterar e fazer o ajuste fino das 2 frases manualmente.",
        "relic": "As rodadas pararam de melhorar e faltam só 2 frases? PARE de iterar e edite manualmente!",
        "relicTitle": "Pena do Editor Humano",
        "opts": [
            {
                "id": "a",
                "t": "Run five more iterations with increasingly detailed rules for those two sentences.",
                "tPt": "Rodar mais cinco iterações com regras cada vez mais detalhadas para essas duas frases.",
                "ok": False,
                "why": "Insistir quando a iteração já entrou em retornos decrescentes só gasta tempo sem garantir acerto em nuance humana delicada."
            },
            {
                "id": "b",
                "t": "Switch to a higher-effort model and paste the whole conversation history to try again.",
                "tPt": "Trocar para um modelo de esforço mais alto e colar todo o histórico da conversa para tentar de novo.",
                "ok": False,
                "why": "Para corrigir duas frases sensíveis em um rascunho 95% pronto, recomeçar com outro modelo é desproporcional."
            },
            {
                "id": "c",
                "t": "Stop prompting and edit those final two sentences directly by hand.",
                "tPt": "Parar de dar prompts e editar manualmente aquelas duas frases finais.",
                "ok": True
            },
            {
                "id": "d",
                "t": "Build a custom Skill so Claude handles the two sentences automatically next time.",
                "tPt": "Criar uma Skill customizada para o Claude lidar automaticamente com as duas frases na próxima vez.",
                "ok": False,
                "why": "Skills servem para procedimentos repetitivos de equipe, não para resolver 2 frases únicas de um comunicado sensível pontual."
            }
        ],
        "tags": ["ccao_f", "domain_1", "skill_1_3"]
    },
    {
        "id": "ccao_q9",
        "terr": "ccao_prompts",
        "sectionNumber": 1,
        "dept": "DOMAIN 1 · TASK DEFINITION & PROMPTING (15%)",
        "skillRef": "Skill 1.3 · Mudar de Abordagem",
        "primary": "velocity",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "horn",
        "move": "Troca de Estratégia para Template",
        "audioId": "ccao_d1_3",
        "audioTitle": "1.3 Diagnóstico de Prompt",
        "bossKey": "boss_ccao_d1",
        "enemy": {"name": "Esfinge da Instrução Ambígua", "role": "Guardiã do Domínio 1", "kind": "sphinx", "col": "#D97757"},
        "requiredSelections": 1,
        "prompt": "Every Monday, a customer success analyst asks Claude in a fresh chat to format weekly account health notes into a 6-section executive report. Even after adding long formatting instructions in the prompt, the layout drifts almost every week and takes 6–8 follow-up turns to fix. What is the best action?",
        "promptPt": "Toda segunda-feira, um analista de sucesso do cliente pede ao Claude em um chat novo para formatar notas semanais de saúde da conta em um relatório executivo de 6 seções. Mesmo adicionando instruções longas de formatação no prompt, o layout desanda quase toda semana e leva 6 a 8 rodadas para corrigir. Qual é a melhor ação?",
        "hint": "Quando o MESMO formato quebra toda semana apesar de várias rodadas, o problema já não é mais iterar — é mudar a abordagem!",
        "exp": "Se um formato recorrente falha repetidamente em chats soltos, continuar fazendo 8 rodadas por semana é ineficiente. A solução correta é mudar de abordagem: estruturar um template concreto (com exemplo de saída ideal) dentro de um Project ou Skill reutilizável.",
        "relic": "O mesmo formato quebra toda semana? Pare de lutar em chats soltos — mude de abordagem para Template/Exemplo em um Project ou Skill!",
        "relicTitle": "Molde da Consistência",
        "opts": [
            {
                "id": "a",
                "t": "Change approach by creating a reusable template/example inside a Claude Project or Skill instead of re-prompting formatting rules each week.",
                "tPt": "Mudar de abordagem criando um template/exemplo reutilizável dentro de um Claude Project ou Skill em vez de repetir regras de formatação toda semana.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Put all formatting rules in ALL CAPS and repeat them at the end of every Monday prompt.",
                "tPt": "Colocar todas as regras de formatação em MAIÚSCULAS e repeti-las no final de todo prompt de segunda-feira.",
                "ok": False,
                "why": "Gritar em maiúsculas não corrige uma abordagem inadequada para trabalho altamente repetitivo."
            },
            {
                "id": "c",
                "t": "Keep doing 6–8 correction turns because iterative refinement is always expected with AI.",
                "tPt": "Continuar fazendo 6 a 8 rodadas de correção porque refinamento iterativo é sempre esperado com IA.",
                "ok": False,
                "why": "Repetir 8 rodadas toda semana para o mesmo formato estrutural é sinal clássico de que a abordagem precisa mudar."
            },
            {
                "id": "d",
                "t": "Ask Claude to save the layout in personal Memory without providing an example template.",
                "tPt": "Pedir ao Claude para salvar o layout na Memória pessoal sem fornecer um exemplo de template.",
                "ok": False,
                "why": "Memory não substitui um template estruturado ou Skill para garantir 6 seções fixas toda semana."
            }
        ],
        "tags": ["ccao_f", "domain_1", "skill_1_3"]
    },
    {
        "id": "ccao_q10",
        "terr": "ccao_prompts",
        "sectionNumber": 1,
        "dept": "DOMAIN 1 · TASK DEFINITION & PROMPTING (15%)",
        "skillRef": "Skill 1.1 · Exemplos (Few-Shot) & Estilo",
        "primary": "finops",
        "secondary": "accuracy",
        "weapon": "arrows",
        "sig": "horn",
        "move": "Espelho de Exemplos Reais",
        "audioId": "ccao_d1_1",
        "audioTitle": "1.1 Anatomia do Prompt",
        "bossKey": "boss_ccao_d1",
        "enemy": {"name": "Esfinge da Instrução Ambígua", "role": "Guardiã do Domínio 1", "kind": "sphinx", "col": "#D97757"},
        "requiredSelections": 1,
        "prompt": "A support team wants Claude to rewrite technical release notes into friendly, plain-language customer updates that match the company's distinctive house style. Describing the style as 'clear, warm, and non-jargony' still yields stiff results. What addition to the prompt will most reliably lock in the desired style?",
        "promptPt": "Uma equipe de suporte quer que o Claude reescreva notas técnicas de lançamento em atualizações amigáveis em linguagem simples que sigam o estilo característico da empresa. Descrever o estilo como 'claro, acolhedor e sem jargão' ainda produz resultados engessados. Qual adição ao prompt travará o estilo desejado com mais confiabilidade?",
        "hint": "Em vez de apenas DESCREVER o estilo com adjetivos, o que você pode MOSTRAR ao Claude?",
        "exp": "Mostrar 2 ou 3 exemplos concretos de entrada → saída (antes e depois no padrão aprovado da empresa) comunica tom, ritmo e nível de simplificação muito melhor do que dezenas de adjetivos abstratos.",
        "relic": "Adjetivos sobre tom falharam? MOSTRE 2 ou 3 exemplos reais de 'antes e depois'!",
        "relicTitle": "Tábua dos Exemplos",
        "opts": [
            {
                "id": "a",
                "t": "Provide 2–3 concrete before-and-after examples of past release notes rewritten in the company's approved voice.",
                "tPt": "Fornecer 2 a 3 exemplos concretos de antes e depois de notas de lançamento anteriores reescritas na voz aprovada da empresa.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Add ten more style adjectives such as 'approachable, conversational, modern, and energetic.'",
                "tPt": "Adicionar mais dez adjetivos de estilo como 'acessível, conversacional, moderno e enérgico.'",
                "ok": False,
                "why": "Empilhar adjetivos subjetivos continua deixando margem para interpretações diferentes de cada palavra."
            },
            {
                "id": "c",
                "t": "Ask Claude to use emojis after every sentence to guarantee a warm tone.",
                "tPt": "Pedir ao Claude para usar emojis após cada frase para garantir um tom acolhedor.",
                "ok": False,
                "why": "Regras artificiais como emojis em toda frase distorcem a voz real da marca."
            },
            {
                "id": "d",
                "t": "Turn on Incognito mode so prior technical chats stop influencing the writing tone.",
                "tPt": "Ativar o modo anônimo (Incognito) para que chats técnicos anteriores parem de influenciar o tom da escrita.",
                "ok": False,
                "why": "O problema não é vazamento de histórico — é que adjetivos vagos não mostram o padrão estilístico esperado."
            }
        ],
        "tags": ["ccao_f", "domain_1", "skill_1_1"]
    },
    {
        "id": "ccao_q11",
        "terr": "ccao_prompts",
        "sectionNumber": 1,
        "dept": "DOMAIN 1 · TASK DEFINITION & PROMPTING (15%)",
        "skillRef": "Skill 1.2 · Entregas Complexas em Etapas",
        "primary": "velocity",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "horn",
        "move": "Escada dos Checkpoints",
        "audioId": "ccao_d1_2",
        "audioTitle": "1.2 Etapas & Checkpoints",
        "bossKey": "boss_ccao_d1",
        "enemy": {"name": "Esfinge da Instrução Ambígua", "role": "Guardiã do Domínio 1", "kind": "sphinx", "col": "#D97757"},
        "requiredSelections": 1,
        "prompt": "A business analyst must produce a 12-page market entry recommendation covering customer interviews, competitor pricing, operational risks, and a 90-day rollout plan. When she asks for the entire 12-page report in a single prompt, key sections are superficial and inconsistent. What is the most effective approach?",
        "promptPt": "Uma analista de negócios precisa produzir uma recomendação de entrada em mercado de 12 páginas cobrindo entrevistas com clientes, preços de concorrentes, riscos operacionais e um plano de 90 dias. Quando ela pede o relatório inteiro de 12 páginas em um único prompt, seções-chave ficam rasas e inconsistentes. Qual é a abordagem mais eficaz?",
        "hint": "Entregas grandes demais para um único prompt exigem ordem lógica e validação intermediária!",
        "exp": "Dividir entregas grandes em etapas sequenciais com checkpoints (ex.: aprovar a estrutura/esboço → construir cada seção com seus dados específicos → fazer uma passagem final de coerência) garante profundidade e evita erros em cascata.",
        "relic": "Relatório grande ficou raso em 1 prompt? Quebre em etapas ordenadas com checkpoints de aprovação humana!",
        "relicTitle": "Escada da Decomposição",
        "opts": [
            {
                "id": "a",
                "t": "Keep a single prompt but add 'Write at least 6,000 words with extreme depth in every section.'",
                "tPt": "Manter um único prompt, mas adicionar 'Escreva pelo menos 6.000 palavras com profundidade extrema em cada seção.'",
                "ok": False,
                "why": "Forçar volume alto em uma única passagem tende a gerar enchimento de linguiça e contradições entre seções."
            },
            {
                "id": "b",
                "t": "Break the deliverable into ordered stages—agree on the outline first, draft and verify each major section with its evidence, then run a final consistency pass.",
                "tPt": "Quebrar a entrega em etapas ordenadas — aprovar o esboço primeiro, redigir e verificar cada seção principal com suas evidências e depois fazer uma passagem final de consistência.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Generate the rollout plan first and ask Claude to invent customer insights that support it.",
                "tPt": "Gerar o plano de 90 dias primeiro e pedir ao Claude para inventar insights de clientes que o sustentem.",
                "ok": False,
                "why": "Inverter a ordem lógica e fabricar evidências viola qualidade e integridade factual."
            },
            {
                "id": "d",
                "t": "Reduce the report to one page so it fits comfortably inside a single prompt.",
                "tPt": "Reduzir o relatório para uma página para que caiba confortavelmente em um único prompt.",
                "ok": False,
                "why": "Você não deve sacrificar a necessidade real do negócio por causa de um prompt único — basta decompor em etapas."
            }
        ],
        "tags": ["ccao_f", "domain_1", "skill_1_2"]
    },
    {
        "id": "ccao_q12",
        "terr": "ccao_prompts",
        "sectionNumber": 1,
        "dept": "DOMAIN 1 · TASK DEFINITION & PROMPTING (15%)",
        "skillRef": "Skill 1.1 & 1.3 · Múltipla Escolha (Select TWO)",
        "primary": "finops",
        "secondary": "accuracy",
        "weapon": "lightning",
        "sig": "horn",
        "move": "Duplo Selo do Prompt Eficaz",
        "audioId": "ccao_d1_1",
        "audioTitle": "1.1 Anatomia do Prompt",
        "bossKey": "boss_ccao_d1",
        "enemy": {"name": "Esfinge da Instrução Ambígua", "role": "Guardiã do Domínio 1", "kind": "sphinx", "col": "#D97757"},
        "requiredSelections": 2,
        "prompt": "A consultant asks Claude to draft an executive briefing summarizing a client's onboarding delays, and the first output misses the client's specific SLA penalty and uses overly casual language. Which TWO prompt improvements directly address these gaps? (Select TWO.)",
        "promptPt": "Um consultor pede ao Claude para redigir um briefing executivo resumindo atrasos de onboarding de um cliente, e a primeira saída ignora a multa contratual de SLA do cliente e usa linguagem informal demais. Quais DUAS melhorias de prompt resolvem diretamente essas lacunas? (Selecione DUAS.)",
        "hint": "Faltaram dois ingredientes bem objetivos: o contexto interno que o Claude não sabia (SLA) e a especificação de público/tom/formato.",
        "exp": "Para corrigir uma saída que omitiu um fato interno (multa de SLA) e errou o nível de formalidade, você deve (1) fornecer explicitamente os detalhes da multa de SLA e os fatos do atraso que o Claude não possui por padrão, e (2) especificar o público executivo, o tom formal e o formato esperado.",
        "relic": "Diagnostique cada lacuna separadamente: fato ausente = forneça o contexto interno; tom errado = defina público e registro explícitos!",
        "relicTitle": "Dupla Lente de Clareza",
        "opts": [
            {
                "id": "a",
                "t": "Supply the exact SLA penalty terms and timeline facts that Claude does not know by default.",
                "tPt": "Fornecer os termos exatos da multa de SLA e os fatos do cronograma que o Claude não conhece por padrão.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Specify the executive audience, formal register, and structured briefing format.",
                "tPt": "Especificar o público executivo, o registro formal e o formato estruturado do briefing.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Upgrade to the largest model tier without changing the prompt.",
                "tPt": "Subir para o maior nível de modelo sem alterar o prompt.",
                "ok": False,
                "why": "Nenhum modelo consegue adivinhar uma cláusula privada de SLA que não foi incluída no prompt."
            },
            {
                "id": "d",
                "t": "Ask Claude to run Web Search to find the client's confidential SLA penalty.",
                "tPt": "Pedir ao Claude para rodar Web Search para encontrar a multa confidencial de SLA do cliente.",
                "ok": False,
                "why": "Termos contratuais privados não estão na internet pública."
            },
            {
                "id": "e",
                "t": "Instruct Claude to keep the draft under 50 words so casual phrasing disappears.",
                "tPt": "Instruir o Claude a manter o rascunho abaixo de 50 palavras para a linguagem informal desaparecer.",
                "ok": False,
                "why": "Encurtar para 50 palavras não define tom formal nem fornece os fatos de SLA ausentes."
            }
        ],
        "tags": ["ccao_f", "domain_1", "skill_1_1", "multi_select"]
    },

    # =========================================================================
    # DOMAIN 2: OUTPUT EVALUATION AND QUALITY CONTROL (20%) — 16 Questions (ccao_q13..q28)
    # =========================================================================
    {
        "id": "ccao_q13",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.1 · Adequação ao Propósito (Vereditos)",
        "primary": "accuracy",
        "secondary": "ethics",
        "weapon": "trebuchet",
        "sig": "eye",
        "move": "Veredito da Completude",
        "audioId": "ccao_d2_1",
        "audioTitle": "2.1 Adequação (Vereditos)",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "A benefits coordinator asks Claude to summarize a new parental-leave policy for employees. Every sentence in Claude's draft accurately matches the policy handbook, but it completely omits the 12-month tenure eligibility requirement. How should the coordinator classify this output?",
        "promptPt": "Uma coordenadora de benefícios pede ao Claude para resumir uma nova política de licença-parental para colaboradores. Cada frase do rascunho bate exatamente com o manual, mas o texto omite completamente a exigência de 12 meses de tempo de casa para elegibilidade. Como a coordenadora deve classificar essa saída?",
        "hint": "Nenhum fato escrito está errado, mas uma condição essencial ficou de fora! Qual dos 3 vereditos oficiais se aplica?",
        "exp": "O texto tem uma lacuna específica e corrigível (omitiu uma condição essencial de elegibilidade). Acurácia do que está escrito NÃO basta para 'Ready to use': o veredito correto é 'Needs revision' — nomear a omissão, corrigir e revalidar.",
        "relic": "Fatos corretos mas faltou uma condição essencial? Veredito: NEEDS REVISION (precisa revisão), NUNCA 'Ready to use'!",
        "relicTitle": "Balança da Completude",
        "opts": [
            {
                "id": "a",
                "t": "Ready to use, because zero statements in the summary contradict the handbook.",
                "tPt": "Pronto para uso (Ready to use), porque nenhuma frase do resumo contradiz o manual.",
                "ok": False,
                "why": "Erro clássico! Omitir uma regra de elegibilidade induz funcionários ao erro — acurácia sem completude não é pronto para uso."
            },
            {
                "id": "b",
                "t": "Needs revision, because a specific, fixable eligibility condition is missing and must be added and re-checked.",
                "tPt": "Precisa revisão (Needs revision), porque falta uma condição de elegibilidade específica e corrigível que precisa ser incluída e revalidada.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Discard Claude entirely for HR communications because it cannot summarize policies safely.",
                "tPt": "Descartar o Claude totalmente para comunicações de RH porque ele não consegue resumir políticas com segurança.",
                "ok": False,
                "why": "Reação desproporcional: a lacuna é pontual e facilmente corrigível na revisão."
            },
            {
                "id": "d",
                "t": "Publish it as-is and attach the 40-page handbook at the bottom so employees can find any missing conditions themselves.",
                "tPt": "Publicar como está e anexar o manual de 40 páginas no final para que os colaboradores encontrem sozinhos as condições faltantes.",
                "ok": False,
                "why": "Jogar no leitor o trabalho de caçar omissões críticas viola o controle de qualidade."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_1"]
    },
    {
        "id": "ccao_q14",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.2 · Armadilha da Auto-Verificação",
        "primary": "accuracy",
        "secondary": "ethics",
        "weapon": "lightning",
        "sig": "eye",
        "move": "Martelo da Verificação Independente",
        "audioId": "ccao_d2_2",
        "audioTitle": "2.2 Caça a Alucinações",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "A project manager asks Claude to summarize a 45-page vendor contract for the legal team. The summary cites a '60-day termination notice' and a liability cap of '1.5x annual fees.' Which action best ensures quality before sending this to Legal?",
        "promptPt": "Um gerente de projetos pede ao Claude para resumir um contrato de fornecedor de 45 páginas para o jurídico. O resumo cita 'aviso prévio de rescisão de 60 dias' e teto de responsabilidade de '1,5x a taxa anual'. Qual ação garante melhor a qualidade antes de enviar ao Jurídico?",
        "hint": "Contrato + jurídico + números/cláusulas específicos = alto impacto! Perguntar ao próprio Claude se ele tem certeza conta como verificação?",
        "exp": "Cláusulas contratuais específicas enviadas ao jurídico têm alto custo de erro. A única verificação real é conferir diretamente contra as cláusulas originais do contrato e sinalizar qualquer ponto não encontrado — nunca perguntar ao Claude se ele 'tem certeza'.",
        "relic": "Perguntar ao Claude se ele confia na própria resposta NUNCA é verificação independente — confira na cláusula/fonte original!",
        "relicTitle": "Selo da Fonte Primária",
        "opts": [
            {
                "id": "a",
                "t": "Send the summary immediately because the full contract was uploaded into Claude's context.",
                "tPt": "Enviar o resumo imediatamente porque o contrato completo foi carregado no contexto do Claude.",
                "ok": False,
                "why": "Ter o documento no contexto reduz erros, mas NÃO garante 100% de precisão em cláusulas críticas."
            },
            {
                "id": "b",
                "t": "Ask Claude to rate its own confidence from 1 to 10 and send the summary if it scores 9 or higher.",
                "tPt": "Pedir ao Claude para dar uma nota de confiança de 1 a 10 e enviar o resumo se a nota for 9 ou maior.",
                "ok": False,
                "why": "Pegadinha #1 da CCAO-F! Autoavaliação do próprio modelo não é verificação independente e costuma ser mal calibrada."
            },
            {
                "id": "c",
                "t": "Verify the notice period and liability cap directly against the original contract clauses and flag any unmatched terms before sending.",
                "tPt": "Verificar o prazo de aviso e o teto de responsabilidade diretamente nas cláusulas originais do contrato e sinalizar qualquer termo não localizado antes de enviar.",
                "ok": True
            },
            {
                "id": "d",
                "t": "Delete all specific numbers from the summary so there is no risk of misquoting them.",
                "tPt": "Apagar todos os números específicos do resumo para não correr risco de citá-los errado.",
                "ok": False,
                "why": "Remover os números destrói justamente a utilidade do resumo para o jurídico."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_2"]
    },
    {
        "id": "ccao_q15",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.2 · Citações Fabricadas",
        "primary": "accuracy",
        "secondary": "ethics",
        "weapon": "lightning",
        "sig": "eye",
        "move": "Expurgo da Citação Fantasma",
        "audioId": "ccao_d2_2",
        "audioTitle": "2.2 Caça a Alucinações",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "A marketing strategist uses Claude to draft a whitepaper on retail supply chains. The draft cites a '2025 McKinsey Supply Chain Resilience Study' with an exact figure of '31.4% faster recovery.' When the strategist searches online and in McKinsey's catalog, the study cannot be found. What should the strategist do?",
        "promptPt": "Um estrategista de marketing usa o Claude para redigir um whitepaper sobre cadeias de suprimentos no varejo. O rascunho cita um 'Estudo McKinsey de Resiliência na Cadeia de Suprimentos 2025' com o número exato de '31,4% de recuperação mais rápida'. Ao buscar online e no catálogo da McKinsey, o estudo não é encontrado. O que o estrategista deve fazer?",
        "hint": "Citação que parece real, autor famoso, número super preciso — mas não existe em lugar nenhum. O que isso significa?",
        "exp": "Uma citação que não pode ser localizada em nenhuma busca real deve ser tratada como FABRICADA (alucinação). Ela deve ser removida e substituída por fontes reais verificadas (por exemplo, usando pesquisa com fontes reais ou relatórios oficiais confirmados).",
        "relic": "Citação não encontrada na fonte real = trate como FABRICADA! Remova e substitua por referência verificável.",
        "relicTitle": "Detector de Citação Fantasma",
        "opts": [
            {
                "id": "a",
                "t": "Keep the citation because McKinsey regularly publishes supply chain studies and the percentage sounds realistic.",
                "tPt": "Manter a citação porque a McKinsey publica regularmente estudos de supply chain e o percentual parece realista.",
                "ok": False,
                "why": "Plausibilidade não é veracidade! Publicar uma citação inventada em whitepaper destrói a credibilidade da empresa."
            },
            {
                "id": "b",
                "t": "Round the number to 'around 30%' and drop the year so it is harder to challenge.",
                "tPt": "Arredondar o número para 'cerca de 30%' e retirar o ano para ficar mais difícil de contestar.",
                "ok": False,
                "why": "Arredondar ou mascarar um dado fabricado continua sendo publicar informação falsa."
            },
            {
                "id": "c",
                "t": "Treat the citation as fabricated, remove it, and locate real verifiable sources to support the point.",
                "tPt": "Tratar a citação como fabricada, removê-la e localizar fontes reais e verificáveis para sustentar o ponto.",
                "ok": True
            },
            {
                "id": "d",
                "t": "Ask Claude in the same chat to provide the direct URL for the study and paste whatever URL it generates.",
                "tPt": "Pedir ao Claude no mesmo chat a URL direta do estudo e colar qualquer URL que ele gerar.",
                "ok": False,
                "why": "Modelos também podem fabricar URLs com cara real; sem verificação independente na fonte, o erro continua."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_2"]
    },
    {
        "id": "ccao_q16",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.2 · Números Contraditórios",
        "primary": "accuracy",
        "secondary": "finops",
        "weapon": "trebuchet",
        "sig": "eye",
        "move": "Rastreio à Fonte Original",
        "audioId": "ccao_d2_2",
        "audioTitle": "2.2 Caça a Alucinações",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "While reviewing a Claude-generated board briefing based on three regional reports, an analyst notices that Section 1 states Q3 churn was 6.2%, while Section 4 states Q3 churn was 8.4%. What is the correct way to resolve this contradiction?",
        "promptPt": "Ao revisar um briefing para a diretoria gerado pelo Claude com base em três relatórios regionais, uma analista percebe que a Seção 1 diz que o churn do Q3 foi de 6,2%, enquanto a Seção 4 diz que o churn do Q3 foi de 8,4%. Qual é a forma correta de resolver essa contradição?",
        "hint": "Quando dois números se contradizem, você chuta, faz média ou volta ao documento original?",
        "exp": "Contradições internas nunca se resolvem com média ou palpite. É obrigatório rastrear ambos os números nos relatórios regionais originais para descobrir qual é o valor correto (ou se um se refere a uma região/segmento e o outro ao consolidado).",
        "relic": "Dois números contraditórios? Nunca faça a média — rastreie ambos até a fonte original!",
        "relicTitle": "Fio de Ariadne dos Dados",
        "opts": [
            {
                "id": "a",
                "t": "Report the midpoint (7.3%) to balance both figures fairly.",
                "tPt": "Reportar a média (7,3%) para equilibrar ambos os números de forma justa.",
                "ok": False,
                "why": "Fazer a média de dois números conflitantes cria um terceiro número 100% inventado!"
            },
            {
                "id": "b",
                "t": "Trace both figures back to the original regional source reports to confirm the accurate consolidated churn rate (and whether one reflects a single region).",
                "tPt": "Rastrear ambos os números nos relatórios regionais originais para confirmar a taxa consolidada correta (e ver se um deles reflete apenas uma região).",
                "ok": True
            },
            {
                "id": "c",
                "t": "Keep 6.2% in both sections because it appears first and looks better for the board.",
                "tPt": "Manter 6,2% nas duas seções porque apareceu primeiro e fica melhor para a diretoria.",
                "ok": False,
                "why": "Escolher o número mais favorável sem verificar na fonte é distorção executiva."
            },
            {
                "id": "d",
                "t": "Ask Claude which of the two numbers it prefers and update the briefing accordingly.",
                "tPt": "Perguntar ao Claude qual dos dois números ele prefere e atualizar o briefing de acordo.",
                "ok": False,
                "why": "Novamente, perguntar ao modelo sem conferir o dado-fonte não é verificação."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_2"]
    },
    {
        "id": "ccao_q17",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.2 · Falsas Alegações de Ação",
        "primary": "accuracy",
        "secondary": "ethics",
        "weapon": "arrows",
        "sig": "eye",
        "move": "Desmascarar Ação Ilusória",
        "audioId": "ccao_d2_2",
        "audioTitle": "2.2 Caça a Alucinações",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "An operations coordinator uses a plain Claude chat (with no Connectors or external tools enabled) to draft an urgent escalation email to a vendor. At the end of its reply, Claude writes: 'I have sent this email to the vendor and logged the ticket in your CRM.' What actually happened?",
        "promptPt": "Um coordenador de operações usa um chat comum do Claude (sem Conectores nem ferramentas externas ativadas) para redigir um e-mail urgente de escalonamento para um fornecedor. No final da resposta, o Claude escreve: 'Enviei este e-mail ao fornecedor e registrei o chamado no seu CRM.' O que realmente aconteceu?",
        "hint": "Sem nenhum conector ou ferramenta conectada, o Claude consegue disparar e-mails ou gravar no CRM?",
        "exp": "Sem conectores/ferramentas habilitados e executados, o Claude apenas gera texto — NADA foi enviado e nenhum chamado foi aberto! Essa é uma alucinação clássica de ação (false tool claim): o humano precisa copiar, revisar e enviar o e-mail e registrar no CRM por conta própria.",
        "relic": "Claude disse 'Já enviei / já atualizei' sem ferramenta conectada? NADA foi enviado — trate como texto de rascunho!",
        "relicTitle": "Escudo Contra Ações Fantasmas",
        "opts": [
            {
                "id": "a",
                "t": "Nothing was sent or logged; without connected tools executing the action, Claude only produced text and the coordinator must send and log it manually.",
                "tPt": "Nada foi enviado ou registrado; sem ferramentas conectadas executando a ação, o Claude apenas gerou texto e o coordenador precisa enviar e registrar manualmente.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Claude queued the email in the background and it will send within 15 minutes.",
                "tPt": "O Claude colocou o e-mail na fila em segundo plano e ele será enviado em até 15 minutos.",
                "ok": False,
                "why": "Não existe envio em segundo plano em um chat comum sem conector autorizado."
            },
            {
                "id": "c",
                "t": "The email was sent, but the CRM ticket failed because CRMs require manual login.",
                "tPt": "O e-mail foi enviado, mas o chamado no CRM falhou porque CRMs exigem login manual.",
                "ok": False,
                "why": "Nem o e-mail nem o chamado foram executados — nenhuma ferramenta externa estava conectada."
            },
            {
                "id": "d",
                "t": "Ask Claude 'Can you confirm the message ID?' and trust it if it replies with an ID.",
                "tPt": "Perguntar ao Claude 'Pode confirmar o ID da mensagem?' e confiar se ele responder com um ID.",
                "ok": False,
                "why": "O modelo pode fabricar também um ID de mensagem falso!"
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_2"]
    },
    {
        "id": "ccao_q18",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.3 · Profundidade de Revisão",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "eye",
        "move": "Escala de Risco & Revisão",
        "audioId": "ccao_d2_3",
        "audioTitle": "2.3 Profundidade & Escalonamento",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "A compliance analyst uses Claude to draft two documents: (1) informal notes for an internal team brainstorm, and (2) a public regulatory disclosure about product safety changes. How should the analyst set review depth for these two deliverables?",
        "promptPt": "Uma analista de conformidade usa o Claude para redigir dois documentos: (1) notas informais para um brainstorm interno da equipe, e (2) um comunicado regulatório público sobre mudanças na segurança do produto. Como ela deve definir a profundidade de revisão para essas duas entregas?",
        "hint": "Profundidade de revisão deve ser PROPORCIONAL ao impacto, reversibilidade, público e regulação!",
        "exp": "O rigor de revisão acompanha o risco: o rascunho interno reversível pede uma checagem rápida proporcional; já o comunicado regulatório público (irreversível, externo e regulado) exige verificação completa de cada afirmação contra fontes primárias + aprovação formal antes de publicar.",
        "relic": "Calibre a revisão pelo risco: rascunho interno = leve; público/cliente/regulado = verificação completa + aprovação!",
        "relicTitle": "Termômetro de Revisão",
        "opts": [
            {
                "id": "a",
                "t": "Apply the exact same light spot-check to both so the team maintains high speed.",
                "tPt": "Aplicar exatamente a mesma checagem leve por amostragem em ambos para manter alta velocidade.",
                "ok": False,
                "why": "Amostragem leve em comunicado regulatório público é grave falha de controle de qualidade."
            },
            {
                "id": "b",
                "t": "Use a quick, lightweight review for the internal brainstorm notes, and perform full line-by-line source verification plus formal sign-off for the public regulatory disclosure.",
                "tPt": "Fazer uma revisão rápida e leve nas notas internas de brainstorm e realizar verificação completa linha a linha contra fontes mais aprovação formal no comunicado regulatório público.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Require legal committee sign-off for both documents to stay completely consistent.",
                "tPt": "Exigir aprovação do comitê jurídico para ambos os documentos para manter total consistência.",
                "ok": False,
                "why": "Exigir comitê jurídico para notas informais de brainstorm interno é burocracia desproporcional."
            },
            {
                "id": "d",
                "t": "Publish the regulatory disclosure with a footnote stating it was drafted with AI so readers double-check key facts.",
                "tPt": "Publicar o comunicado regulatório com uma nota de rodapé dizendo que foi redigido com IA para que os leitores confiram os fatos.",
                "ok": False,
                "why": "Transferir a responsabilidade de verificação para o leitor viola o princípio de responsabilidade (Diligence/Discernment)."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_3"]
    },
    {
        "id": "ccao_q19",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.3 · Escalonamento em Alto Risco",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "lightning",
        "sig": "eye",
        "move": "Escalonamento ao Especialista",
        "audioId": "ccao_d2_3",
        "audioTitle": "2.3 Profundidade & Escalonamento",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "A finance manager is preparing a cross-border tax treatment memo using Claude. After four prompt iterations, Claude still produces conflicting interpretations of a local VAT exemption rule, and an error could trigger major regulatory penalties. What is the most appropriate next step?",
        "promptPt": "Um gerente financeiro está preparando um memorando sobre tratamento tributário internacional usando o Claude. Após quatro iterações de prompt, o Claude ainda produz interpretações conflitantes sobre uma regra local de isenção de IVA, e um erro pode gerar multas regulatórias pesadas. Qual é o próximo passo mais adequado?",
        "hint": "Alto risco regulatório + iteração travada com interpretações conflitantes = hora de qual ação?",
        "exp": "Quando a iteração estagna em um tema de alto impacto regulatório/tributário e há incerteza real, o caminho correto é escalar para um especialista humano qualificado (tributarista/jurídico), nunca insistir em mais prompts ou escolher uma das versões da IA.",
        "relic": "Iteração estagnou em assunto de alto risco/regulado? ESCALE para um humano qualificado — nunca force mais um prompt!",
        "relicTitle": "Trombeta do Escalonamento",
        "opts": [
            {
                "id": "a",
                "t": "Escalate the tax interpretation to a qualified tax specialist or legal counsel rather than continuing to iterate with Claude.",
                "tPt": "Escalar a interpretação tributária para um especialista tributário ou jurídico qualificado em vez de continuar iterando com o Claude.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Run the prompt five more times and adopt whichever interpretation appears most frequently.",
                "tPt": "Rodar o prompt mais cinco vezes e adotar a interpretação que aparecer com mais frequência.",
                "ok": False,
                "why": "Votação por maioria entre respostas incertas de IA não é validação jurídica ou fiscal."
            },
            {
                "id": "c",
                "t": "Pick the more conservative interpretation and add a disclaimer that AI assisted with the memo.",
                "tPt": "Escolher a interpretação mais conservadora e colocar um aviso de que a IA ajudou no memorando.",
                "ok": False,
                "why": "Um disclaimer não protege contra erro fiscal nem substitui a validação de um especialista qualificado."
            },
            {
                "id": "d",
                "t": "Switch to a faster model so responses are simpler and less contradictory.",
                "tPt": "Trocar para um modelo mais rápido para que as respostas fiquem mais simples e menos contraditórias.",
                "ok": False,
                "why": "Um modelo mais simples pode apenas ficar confiante na interpretação errada."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_3"]
    },
    {
        "id": "ccao_q20",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.4 · Execução de Código para Contas Exatas",
        "primary": "accuracy",
        "secondary": "velocity",
        "weapon": "trebuchet",
        "sig": "eye",
        "move": "Cálculo Verificado por Código",
        "audioId": "ccao_d2_4",
        "audioTitle": "2.4 Formato & Cálculo Exato",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "A revenue analyst uploads a 1,200-row CSV of quarterly customer invoices and needs exact net margin percentages by product line for the CFO's earnings deck. What is the most reliable way to produce and validate these numbers with Claude?",
        "promptPt": "Um analista de receita sobe um CSV de 1.200 linhas de faturas trimestrais de clientes e precisa dos percentuais exatos de margem líquida por linha de produto para a apresentação de resultados do CFO. Qual é a forma mais confiável de produzir e validar esses números com o Claude?",
        "hint": "Contas exatas nunca devem ser feitas em texto corrido (prose arithmetic) — mas usar código dispensa conferir a lógica?",
        "exp": "Para números exatos em planilhas, use Code Execution (análise executada por código) em vez de cálculos em texto corrido — E sempre revise a lógica/fórmula aplicada (por exemplo, se descontos e estornos foram tratados corretamente).",
        "relic": "Número precisa ser EXATO? Use Code Execution — e confira a LÓGICA da fórmula antes de apresentar!",
        "relicTitle": "Ábaco de Código Verificado",
        "opts": [
            {
                "id": "a",
                "t": "Ask Claude to read the CSV and estimate the percentages in prose, then ask it to double-check its math.",
                "tPt": "Pedir ao Claude para ler o CSV e estimar os percentuais em texto corrido, e depois pedir para ele revisar sua própria conta.",
                "ok": False,
                "why": "Aritmética em texto corrido (prose math) sobre 1.200 linhas falha facilmente, e autorrevisão não garante exatidão."
            },
            {
                "id": "b",
                "t": "Use Claude's code-executed analysis to compute the margins from the CSV, and inspect the calculation logic (filters, refunds, formulas) before putting the numbers in the deck.",
                "tPt": "Usar a análise por execução de código (Code Execution) do Claude para calcular as margens no CSV e inspecionar a lógica do cálculo (filtros, estornos, fórmulas) antes de colocar os números na apresentação.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Use code-executed analysis and paste the results directly into the CFO deck without checking the formula, since code never makes errors.",
                "tPt": "Usar execução de código e colar os resultados direto no deck do CFO sem conferir a fórmula, já que código nunca erra.",
                "ok": False,
                "why": "Pegadinha clássica! O código calcula sem erro aritmético, mas pode aplicar a regra de negócio errada (ex.: esquecer de excluir faturas canceladas)."
            },
            {
                "id": "d",
                "t": "Ask Claude to calculate only the top 20 invoices in prose and extrapolate the percentages to all 1,200 rows.",
                "tPt": "Pedir ao Claude para calcular apenas as 20 maiores faturas em texto e extrapolar os percentuais para todas as 1.200 linhas.",
                "ok": False,
                "why": "Extrapolar 20 faturas não entrega percentuais exatos para um deck de resultados do CFO."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_4"]
    },
    {
        "id": "ccao_q21",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.4 · Adaptação por Público",
        "primary": "finops",
        "secondary": "accuracy",
        "weapon": "arrows",
        "sig": "eye",
        "move": "Formato Sob Medida",
        "audioId": "ccao_d2_4",
        "audioTitle": "2.4 Formato & Cálculo Exato",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "An operations lead finished a thorough root-cause analysis of warehouse shipping delays. She needs to brief both (1) the Executive Leadership Team in a 5-minute review and (2) the warehouse supervisors who will fix the bottleneck. How should she adapt the Claude output?",
        "promptPt": "Uma líder de operações concluiu uma análise detalhada de causa raiz sobre atrasos de envio no armazém. Ela precisa apresentar isso tanto para (1) a Diretoria Executiva em uma revisão de 5 minutos quanto para (2) os supervisores do armazém que vão corrigir o gargalo. Como ela deve adaptar a saída do Claude?",
        "hint": "O que executivos querem ver nos primeiros 10 segundos versus o que a equipe operacional precisa para agir?",
        "exp": "Públicos diferentes exigem formatos adaptados: para executivos, entregue um resumo 'decisão primeiro' (impacto, recomendação, custo e decisão necessária); para supervisores, entregue o plano operacional detalhado com causas, etapas, responsáveis e prazos.",
        "relic": "Públicos diferentes = versões adaptadas! Executivo quer decisão e impacto no topo; equipe quer passos detalhados.",
        "relicTitle": "Lente do Leitor",
        "opts": [
            {
                "id": "a",
                "t": "Send the exact same 8-page technical report to both groups so everyone sees identical information.",
                "tPt": "Enviar exatamente o mesmo relatório técnico de 8 páginas para ambos os grupos para que todos vejam informações idênticas.",
                "ok": False,
                "why": "A diretoria em 5 minutos não consegue extrair a decisão de um relatório operacional de 8 páginas."
            },
            {
                "id": "b",
                "t": "Create a decision-first executive summary (impact, recommendation, resource ask) for leadership and a detailed step-by-step action guide for warehouse supervisors.",
                "tPt": "Criar um resumo executivo 'decisão primeiro' (impacto, recomendação, necessidade de recursos) para a liderança e um guia detalhado passo a passo para os supervisores do armazém.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Give both groups only a 3-bullet high-level summary so neither group is overwhelmed.",
                "tPt": "Dar a ambos os grupos apenas um resumo executivo de 3 tópicos para ninguém ficar sobrecarregado.",
                "ok": False,
                "why": "Três tópicos genéricos não dão aos supervisores o detalhe necessário para corrigir o gargalo real."
            },
            {
                "id": "d",
                "t": "Convert the entire analysis into a creative story to keep both audiences engaged.",
                "tPt": "Converter toda a análise em uma história criativa para manter ambos os públicos engajados.",
                "ok": False,
                "why": "Narrativa floreada atrasa tanto a decisão executiva quanto a ação operacional."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_4"]
    },
    {
        "id": "ccao_q22",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.1 · Checagem de Completude Separada",
        "primary": "accuracy",
        "secondary": "finops",
        "weapon": "arrows",
        "sig": "eye",
        "move": "Checklist de Requisitos",
        "audioId": "ccao_d2_1",
        "audioTitle": "2.1 Adequação (Vereditos)",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "A consultant reviews a Claude-drafted client proposal and verifies that every statistic and timeline date in the text is 100% accurate. However, the client's RFP specifically asked about post-launch training and data migration downtime, and the draft never mentions either topic. What review habit would have caught this before delivery?",
        "promptPt": "Um consultor revisa uma proposta de cliente redigida pelo Claude e verifica que cada estatística e data no texto está 100% correta. Porém, a RFP do cliente perguntava especificamente sobre treinamento pós-lançamento e tempo de inatividade na migração de dados, e o rascunho não menciona nenhum dos dois temas. Qual hábito de revisão teria pegado isso antes da entrega?",
        "hint": "Conferir se o que está ESCRITO é verdade não pega o que ficou FALTANDO! Qual checagem separada pega omissões?",
        "exp": "Checagem factual (verificar o que está no texto) é diferente de checagem de completude (comparar a saída ponto a ponto contra os requisitos/perguntas do leitor na RFP). Fazer uma verificação de completude separada detecta imediatamente tópicos omitidos.",
        "relic": "Fatos corretos ainda podem ignorar a dor do leitor — faça sempre uma checagem separada de COMPLETUDE contra os requisitos!",
        "relicTitle": "Espelho dos Requisitos",
        "opts": [
            {
                "id": "a",
                "t": "Running a separate completeness check comparing the draft against every requirement and question in the client's RFP.",
                "tPt": "Executar uma checagem de completude separada comparando o rascunho contra cada requisito e pergunta da RFP do cliente.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Double-checking the same statistics and dates a second time with a colleague.",
                "tPt": "Conferir as mesmas estatísticas e datas uma segunda vez com um colega.",
                "ok": False,
                "why": "Revalidar apenas o que já foi escrito continua invisível para o que foi omitido."
            },
            {
                "id": "c",
                "t": "Running a spell-checker and readability score on the proposal.",
                "tPt": "Rodar um corretor ortográfico e índice de legibilidade na proposta.",
                "ok": False,
                "why": "Legibilidade e ortografia não verificam se as perguntas da RFP foram respondidas."
            },
            {
                "id": "d",
                "t": "Asking Claude 'Is this proposal accurate?' before exporting.",
                "tPt": "Perguntar ao Claude 'Esta proposta está precisa?' antes de exportar.",
                "ok": False,
                "why": "Pergunta vaga de autoavaliação não substitui checagem contra o checklist da RFP."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_1"]
    },
    {
        "id": "ccao_q23",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.2 · Números Precisos Sem Fonte",
        "primary": "accuracy",
        "secondary": "ethics",
        "weapon": "lightning",
        "sig": "eye",
        "move": "Auditoria do Dado Solto",
        "audioId": "ccao_d2_2",
        "audioTitle": "2.2 Caça a Alucinações",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "A sales director asks Claude to help build an industry benchmark slide. Claude includes the statement: 'Enterprise SaaS onboarding takes an average of 47.6 days and costs $14,280 per customer,' without naming any source. What should the director do before presenting this slide to prospects?",
        "promptPt": "Um diretor de vendas pede ao Claude ajuda para montar um slide de benchmark do setor. O Claude inclui a afirmação: 'O onboarding de SaaS corporativo leva em média 47,6 dias e custa US$ 14.280 por cliente', sem citar nenhuma fonte. O que o diretor deve fazer antes de apresentar esse slide a prospects?",
        "hint": "Números super exatos sem fonte nomeada são o alvo número 1 de verificação independente!",
        "exp": "Estatísticas hiperprecisas sem fonte são um forte sinal de detalhe inventado (alucinação). Antes de apresentar a clientes, verifique contra uma fonte nomeada e confiável — ou remova/substitua o número se não houver comprovação.",
        "relic": "Estatística super exata sem fonte nomeada? Verifique em uma fonte real ou remova — nunca 'arredonde' um dado sem origem!",
        "relicTitle": "Selo de Origem Comprovada",
        "opts": [
            {
                "id": "a",
                "t": "Label the figures as 'Industry Estimates' and keep them on the slide.",
                "tPt": "Rotular os números como 'Estimativas de Mercado' e mantê-los no slide.",
                "ok": False,
                "why": "Chamar um número possivelmente alucinado de 'estimativa' não o torna válido nem defensável diante de clientes."
            },
            {
                "id": "b",
                "t": "Verify the figures against a named, credible industry report (or replace them with verified source data) before presenting.",
                "tPt": "Verificar os números em um relatório setorial nomeado e confiável (ou substituí-los por dados verificados com fonte) antes de apresentar.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Round the numbers to '45 days' and '$15,000' so they look less suspicious.",
                "tPt": "Arredondar os números para '45 dias' e 'US$ 15.000' para parecerem menos suspeitos.",
                "ok": False,
                "why": "Arredondar um número sem fonte continua sendo apresentar informação não comprovada."
            },
            {
                "id": "d",
                "t": "Keep the numbers because Claude's precision to the decimal place indicates it retrieved real data.",
                "tPt": "Manter os números porque a precisão com casa decimal indica que o Claude buscou dados reais.",
                "ok": False,
                "why": "Pegadinha clássica! LLMs geram casas decimais super específicas ('47,6 dias') com a mesma facilidade que números redondos — precisão aparente não prova origem real."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_2"]
    },
    {
        "id": "ccao_q24",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.1 · Quando Escolher Correção Humana",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "trebuchet",
        "sig": "eye",
        "move": "Intervenção de Especialista",
        "audioId": "ccao_d2_1",
        "audioTitle": "2.1 Adequação (Vereditos)",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "An employee relations manager uses Claude to draft a termination warning letter for a complex performance case involving recent medical leave accommodations. The draft reads smoothly, but it blurs legal accommodation protections with performance targets. Which quality verdict applies?",
        "promptPt": "Uma gerente de relações trabalhistas usa o Claude para redigir uma carta de advertência pré-demissão em um caso complexo que envolve adaptações recentes de licença médica. O rascunho flui bem, mas mistura proteções legais de afastamento médico com metas de desempenho. Qual veredito de qualidade se aplica?",
        "hint": "Tema trabalhista/jurídico + licença médica + risco de processo = um simples ajuste de prompt resolve, ou um especialista humano precisa assumir?",
        "exp": "Em situações de alto risco jurídico/trabalhista com nuances legais sensíveis (licença médica + advertência disciplinar), o veredito correto é 'Needs human correction' — um especialista de RH/Jurídico deve assumir a redação e validação antes de qualquer envio.",
        "relic": "Alto risco jurídico/trabalhista/clínico? O veredito é NEEDS HUMAN CORRECTION — um especialista humano assume!",
        "relicTitle": "Escudo da Responsabilidade Humana",
        "opts": [
            {
                "id": "a",
                "t": "Ready to use, because the language is polite and professionally structured.",
                "tPt": "Pronto para uso, porque a linguagem está educada e bem estruturada.",
                "ok": False,
                "why": "Tom polido jamais compensa risco trabalhista/jurídico grave."
            },
            {
                "id": "b",
                "t": "Needs human correction, because the legal stakes and medical-leave nuances require HR/employment legal counsel to take over.",
                "tPt": "Precisa de correção humana (Needs human correction), porque o risco jurídico e as nuances de licença médica exigem que o jurídico trabalhista/RH qualificado assuma.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Ask Claude to remove the word 'medical' and send the letter to the employee immediately.",
                "tPt": "Pedir ao Claude para remover a palavra 'médica' e enviar a carta ao colaborador imediatamente.",
                "ok": False,
                "why": "Apagar uma palavra não elimina o risco legal subjacente do caso."
            },
            {
                "id": "d",
                "t": "Switch to a higher-tier model and ask it to act as an employment attorney.",
                "tPt": "Trocar para um modelo mais alto e pedir que ele aja como advogado trabalhista.",
                "ok": False,
                "why": "Pedir persona jurídica não transforma a IA em advogado nem transfere responsabilidade legal."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_1"]
    },
    {
        "id": "ccao_q25",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.2 · Citações Atribuídas a Pessoas",
        "primary": "accuracy",
        "secondary": "ethics",
        "weapon": "arrows",
        "sig": "eye",
        "move": "Conferência de Citação Direta",
        "audioId": "ccao_d2_2",
        "audioTitle": "2.2 Caça a Alucinações",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "A PR specialist uploads transcripts of three customer interviews and asks Claude to draft a press release. The draft includes a compelling direct quote in quotation marks attributed to a customer's VP of Operations. What is the single highest-priority check before sharing this draft externally?",
        "promptPt": "Um especialista de relações públicas sobe transcrições de três entrevistas com clientes e pede ao Claude para redigir um press release. O rascunho inclui uma fala direta impactante entre aspas atribuída à VP de Operações de um cliente. Qual é a checagem de maior prioridade antes de compartilhar esse rascunho externamente?",
        "hint": "Aspas diretas atribuídas a uma executiva real! Modelos às vezes 'melhoram' ou sintetizam falas como se fossem citações literais.",
        "exp": "Citações entre aspas atribuídas a pessoas reais são um dos alvos prioritários de verificação: modelos frequentemente parafraseiam ou combinam frases colocando aspas como se fossem literais. Conferir palavra por palavra na transcrição original (e obter aprovação do cliente para uso externo) é indispensável.",
        "relic": "Aspas atribuídas a alguém real? Confira palavra por palavra na transcrição original — nunca publique fala sintetizada como citação literal!",
        "relicTitle": "Selo da Fala Literal",
        "opts": [
            {
                "id": "a",
                "t": "Verify word-for-word against the original interview transcript that the VP actually said those exact words (and confirm approval to publish).",
                "tPt": "Verificar palavra por palavra na transcrição original da entrevista se a VP realmente disse exatamente aquelas palavras (e confirmar aprovação para publicação).",
                "ok": True
            },
            {
                "id": "b",
                "t": "Check that the quote captures the general positive sentiment of the interview, even if slightly reworded.",
                "tPt": "Verificar apenas se a citação captura o sentimento positivo geral da entrevista, mesmo que ligeiramente reescrita.",
                "ok": False,
                "why": "Colocar palavras alteradas entre aspas e atribuí-las a uma executiva em comunicado à imprensa é erro grave de integridade."
            },
            {
                "id": "c",
                "t": "Ask Claude whether it copied the quote verbatim from the transcript.",
                "tPt": "Perguntar ao Claude se ele copiou a citação literalmente da transcrição.",
                "ok": False,
                "why": "Autoconfirmação do modelo não substitui conferir diretamente no texto da transcrição."
            },
            {
                "id": "d",
                "t": "Check only the press release headline and publication date.",
                "tPt": "Checar apenas o título do press release e a data de publicação.",
                "ok": False,
                "why": "Ignora o maior risco reputacional e factual do rascunho."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_2"]
    },
    {
        "id": "ccao_q26",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.4 · Transformação e Limpeza de Dados",
        "primary": "accuracy",
        "secondary": "velocity",
        "weapon": "trebuchet",
        "sig": "eye",
        "move": "Limpeza Exata por Código",
        "audioId": "ccao_d2_4",
        "audioTitle": "2.4 Formato & Cálculo Exato",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "An event coordinator has a messy 900-row Excel registration list with duplicate emails, inconsistent date formats, and blank region codes. She needs a clean Excel file ready for import into the badge-printing system. Which Claude approach produces the most accurate deliverable?",
        "promptPt": "Uma coordenadora de eventos tem uma planilha Excel bagunçada de 900 linhas de inscritos com e-mails duplicados, formatos de data inconsistentes e códigos de região em branco. Ela precisa de um arquivo Excel limpo pronto para importar no sistema de impressão de crachás. Qual abordagem com o Claude gera a entrega mais precisa?",
        "hint": "900 linhas + remover duplicatas + padronizar datas + entregar arquivo real (.xlsx) = qual recurso evita perda silenciosa de linhas?",
        "exp": "Manipular 900 linhas em texto corrido no chat provoca truncamento e erros silenciosos. O caminho confiável é usar Code Execution & File Creation para executar regras determinísticas de limpeza/deduplicação, gerar o arquivo `.xlsx` real e conferir contagens de linhas e regras aplicadas.",
        "relic": "Limpar planilha grande e gerar arquivo real? Use Code Execution & File Creation + confira a contagem e as regras!",
        "relicTitle": "Forja de Planilhas Limpas",
        "opts": [
            {
                "id": "a",
                "t": "Paste the 900 rows into chat and ask Claude to print back the cleaned rows in Markdown so she can copy-paste into Excel.",
                "tPt": "Colar as 900 linhas no chat e pedir ao Claude para imprimir de volta as linhas limpas em Markdown para copiar e colar no Excel.",
                "ok": False,
                "why": "Em texto corrido, 900 linhas sofrem alto risco de omissões, truncamento ou corrupção silenciosa."
            },
            {
                "id": "b",
                "t": "Use Claude's code execution and file creation to programmatically deduplicate, standardize dates, export a clean Excel file, and verify row counts and cleaning rules.",
                "tPt": "Usar a execução de código e criação de arquivos do Claude para deduplicar programaticamente, padronizar datas, exportar um arquivo Excel limpo e verificar a contagem de linhas e regras de limpeza.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Use Claude Research to look up best practices for Excel deduplication.",
                "tPt": "Usar o Claude Research para pesquisar boas práticas de deduplicação no Excel.",
                "ok": False,
                "why": "Research busca na web — ela precisa processar e gerar o arquivo real dos seus inscritos."
            },
            {
                "id": "d",
                "t": "Ask Claude to summarize the registration list and drop any rows with blank region codes without checking why they are blank.",
                "tPt": "Pedir ao Claude para resumir a lista de inscritos e descartar qualquer linha com código de região em branco sem verificar o motivo.",
                "ok": False,
                "why": "Excluir inscritos válidos só porque faltou o código de região impediria pessoas reais de receberem crachá!"
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_4"]
    },
    {
        "id": "ccao_q27",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.2 · Detectando Viés e Tom Sutil",
        "primary": "ethics",
        "secondary": "accuracy",
        "weapon": "arrows",
        "sig": "eye",
        "move": "Filtro de Imparcialidade",
        "audioId": "ccao_d2_2",
        "audioTitle": "2.2 Caça a Alucinações",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 1,
        "prompt": "A talent acquisition specialist uses Claude to draft job descriptions across engineering and customer support roles. When reviewing a batch of ten drafts side by side, she notices the engineering drafts emphasize 'aggressive ownership and fearless dominance,' while support drafts emphasize 'nurturing patience and supportive warmth'—neither of which appeared in the hiring managers' notes. What should she do?",
        "promptPt": "Uma especialista em recrutamento usa o Claude para redigir descrições de vagas de engenharia e suporte ao cliente. Ao revisar um lote de dez rascunhos lado a lado, ela percebe que as vagas de engenharia enfatizam 'postura agressiva e domínio destemido', enquanto as de suporte enfatizam 'paciência acolhedora e cuidado maternal' — nada disso estava nas notas dos gestores. O que ela deve fazer?",
        "hint": "Note que o modelo introduziu estereótipos/linguagem enviesada que não estavam nos requisitos! Qual é a correção proporcional?",
        "exp": "Ela detectou linguagem enviesada/estereotipada inserida pelo modelo sem respaldo nas notas dos gestores. A resposta correta é revisar os rascunhos para ancorá-los apenas nas competências objetivas da vaga e adicionar critérios neutros e inclusivos nas instruções para futuros rascunhos.",
        "relic": "Viés ou estereótipo sutil aparece ao revisar saídas lado a lado — ancore o texto nas competências objetivas e corrija as instruções!",
        "relicTitle": "Balança da Linguagem Neutra",
        "opts": [
            {
                "id": "a",
                "t": "Keep the phrasing because those words reflect common patterns found across public job boards.",
                "tPt": "Manter a redação porque essas palavras refletem padrões comuns encontrados em sites públicos de vagas.",
                "ok": False,
                "why": "Reproduzir estereótipos históricos de mercado afasta candidatos qualificados e introduz viés no recrutamento."
            },
            {
                "id": "b",
                "t": "Revise the drafts to ground them strictly in the hiring managers' objective skill requirements, and update the team's prompt/Project instructions to require neutral, competency-based language.",
                "tPt": "Revisar os rascunhos para ancorá-los estritamente nos requisitos objetivos dos gestores e atualizar as instruções do prompt/Project para exigir linguagem neutra baseada em competências.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Only edit one engineering job description and publish the remaining nine unchanged.",
                "tPt": "Editar apenas uma descrição de vaga de engenharia e publicar as outras nove sem alteração.",
                "ok": False,
                "why": "Um padrão observado no lote inteiro precisa ser corrigido no conjunto e na instrução que o gera."
            },
            {
                "id": "d",
                "t": "Stop using Claude for all recruiting tasks permanently.",
                "tPt": "Parar de usar o Claude para todas as tarefas de recrutamento permanentemente.",
                "ok": False,
                "why": "Proibição total é desproporcional quando instruções claras e revisão humana corrigem o problema com segurança."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_2"]
    },
    {
        "id": "ccao_q28",
        "terr": "ccao_qualidade",
        "sectionNumber": 2,
        "dept": "DOMAIN 2 · OUTPUT EVALUATION & QC (20%)",
        "skillRef": "Skill 2.2 & 2.3 · Múltipla Escolha (Select TWO)",
        "primary": "accuracy",
        "secondary": "ethics",
        "weapon": "lightning",
        "sig": "eye",
        "move": "Dupla Auditoria Crítica",
        "audioId": "ccao_d2_2",
        "audioTitle": "2.2 Caça a Alucinações",
        "bossKey": "boss_ccao_d2",
        "enemy": {"name": "Miragem das Citações Falsas", "role": "Guardiã do Domínio 2", "kind": "chimera", "col": "#F59E0B"},
        "requiredSelections": 2,
        "prompt": "A consulting team is finalizing a client-facing financial benchmark report drafted with Claude's help. Which TWO practices represent valid, independent quality verification before client delivery? (Select TWO.)",
        "promptPt": "Uma equipe de consultoria está finalizando um relatório financeiro de benchmark voltado a clientes, redigido com ajuda do Claude. Quais DUAS práticas representam verificação de qualidade válida e independente antes da entrega ao cliente? (Selecione DUAS.)",
        "hint": "Verificação independente SEMPRE confere fora da palavra do próprio Claude: na fonte primária, via cálculo auditado ou especialista!",
        "exp": "Verificação independente exige confrontar afirmações e números com fontes primárias externas/originais e conferir cálculos via execução de código (auditando a lógica) ou revisão de especialista — nunca confiar na autoavaliação ou no polimento do texto do modelo.",
        "relic": "Verificação independente = conferir nas fontes primárias + auditar cálculos/lógica (NUNCA perguntar ao Claude se ele acertou!).",
        "relicTitle": "Duplo Selo da Verdade",
        "opts": [
            {
                "id": "a",
                "t": "Cross-checking all named statistics, benchmarks, and citations directly against the original source reports.",
                "tPt": "Conferir todas as estatísticas nomeadas, benchmarks e citações diretamente nos relatórios-fonte originais.",
                "ok": True
            },
            {
                "id": "b",
                "t": "Recomputing key ratios via code execution (or spreadsheet formulas) and reviewing the underlying calculation logic.",
                "tPt": "Recalcular os índices-chave via execução de código (ou fórmulas de planilha) e revisar a lógica de cálculo subjacente.",
                "ok": True
            },
            {
                "id": "c",
                "t": "Asking Claude in a follow-up prompt to certify that the report contains zero hallucinations.",
                "tPt": "Pedir ao Claude em um prompt seguinte para certificar que o relatório não contém nenhuma alucinação.",
                "ok": False,
                "why": "Pedir ao Claude para certificar o próprio trabalho não é verificação independente."
            },
            {
                "id": "d",
                "t": "Accepting figures that look consistent and well-formatted across the executive summary.",
                "tPt": "Aceitar números que pareçam consistentes e bem formatados ao longo do resumo executivo.",
                "ok": False,
                "why": "Polimento visual e coerência superficial não provam que os números são verdadeiros."
            },
            {
                "id": "e",
                "t": "Running a quick spot-check on one paragraph because the report is already polished.",
                "tPt": "Fazer uma checagem rápida por amostragem em apenas um parágrafo porque o relatório já está bem acabado.",
                "ok": False,
                "why": "Entrega financeira voltada a clientes exige verificação completa, não spot-check."
            }
        ],
        "tags": ["ccao_f", "domain_2", "skill_2_2", "multi_select"]
    },
]
