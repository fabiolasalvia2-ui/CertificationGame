# -*- coding: utf-8 -*-
"""Claude Certified Architect – Foundations (CCAR-F, Official Exam Guide v1.2, Effective Dec 2026).

Contains:
  - 5 official v1.2 domains with exact weights (27 / 18 / 20 / 20 / 15% = 100%)
  - 5 Age-of-Empires islands + 5 Boss Roster entries
  - 15 super-didactic Portuguese lessons (3 per domain), ALL with realistic code snippets
    (Claude Agent SDK Python, MCP JSON & errors, .claude/rules YAML, SKILL.md, Claude Code CI CLI,
    JSON Schema tool_use, Message Batches API, Context Trimming & Provenance),
    Errado vs. Certo engineering examples, Decision Tables, EN->PT Glossaries, Exam Traps & Golden Rules.
"""

from __future__ import annotations

OFFICIAL_SECTIONS = [
    {
        "sectionNumber": 1,
        "title": "Domínio 1 · Arquitetura Agêntica e Orquestração",
        "titleEn": "Agentic Architecture & Orchestration",
        "weightPercent": 27,
        "weightLabel": "27% da prova (MAIOR PESO)",
        "xpMultiplier": 1.35,
        "accentHex": "#E06C43",
        "categoryIds": ["ccar_f_agentes"],
        "summary": (
            "Loop agêntico controlado por stop_reason ('tool_use' vs 'end_turn'), arquitetura hub-and-spoke "
            "coordenador-subagentes com contexto isolado, Task tool + allowedTools, AgentDefinition, "
            "execução paralela de subagentes, hooks determinísticos (PreToolUse/PostToolUse) vs prompts "
            "probabilísticos, prompt chaining vs decomposição dinâmica e gestão de sessões (--resume / fork_session)."
        ),
        "focus": (
            "Agentic loop (stop_reason), hub-and-spoke, contexto isolado de subagentes, Task + AgentDefinition, "
            "paralelismo, hooks determinísticos vs instruções em prompt, handoffs estruturados e fork_session"
        ),
    },
    {
        "sectionNumber": 2,
        "title": "Domínio 2 · Design de Ferramentas e Integração MCP",
        "titleEn": "Tool Design & MCP Integration",
        "weightPercent": 18,
        "weightLabel": "18% da prova",
        "xpMultiplier": 1.2,
        "accentHex": "#F59E0B",
        "categoryIds": ["ccar_f_mcp"],
        "summary": (
            "Descrições de ferramentas como mecanismo primário de seleção, divisão de tools genéricas, "
            "flag MCP isError com metadados estruturados (errorCategory, isRetryable), escopo enxuto de tools "
            "(4–5 em vez de 18), tool_choice (auto / any / forced), .mcp.json com ${ENV_VAR} vs ~/.claude.json, "
            "MCP resources para catálogos read-only e ferramentas nativas (Grep vs Glob, Edit vs Read+Write)."
        ),
        "focus": (
            "Descrições claras de tools, erros estruturados MCP (isError/errorCategory/isRetryable), "
            "escopo de 4–5 tools, tool_choice, .mcp.json vs ~/.claude.json, MCP resources e Grep/Glob/Edit"
        ),
    },
    {
        "sectionNumber": 3,
        "title": "Domínio 3 · Configuração e Fluxos do Claude Code",
        "titleEn": "Claude Code Configuration & Workflows",
        "weightPercent": 20,
        "weightLabel": "20% da prova",
        "xpMultiplier": 1.25,
        "accentHex": "#FB923C",
        "categoryIds": ["ccar_f_code"],
        "summary": (
            "Hierarquia de CLAUDE.md (user ~/.claude/CLAUDE.md vs project .claude/CLAUDE.md vs subdiretório), "
            "@import, .claude/rules/ com YAML frontmatter paths: globs, diagnóstico com /memory, "
            ".claude/commands/ vs ~/.claude/commands/, .claude/skills/ (SKILL.md com context: fork, allowed-tools, "
            "argument-hint), Plan Mode vs Execução Direta, subagente Explore, refinamento iterativo e CI/CD headless (-p, --output-format json, --json-schema, --max-turns, --max-budget-usd, --append-system-prompt, REVIEW.md)."
        ),
        "focus": (
            "Hierarquia CLAUDE.md, @import, .claude/rules/ (paths globs), /memory, Skills (context: fork), "
            "Plan Mode vs Direct Execution, Explore subagent e flags de CI/CD headless"
        ),
    },
    {
        "sectionNumber": 4,
        "title": "Domínio 4 · Engenharia de Prompts e Saída Estruturada",
        "titleEn": "Prompt Engineering & Structured Output",
        "weightPercent": 20,
        "weightLabel": "20% da prova",
        "xpMultiplier": 1.25,
        "accentHex": "#F43F5E",
        "categoryIds": ["ccar_f_prompts"],
        "summary": (
            "Critérios explícitos de revisão vs instruções vagas ('seja conservador'), desativação de categorias "
            "ruidosas de alto falso positivo, 2–4 exemplos few-shot cirúrgicos, tool_use + JSON Schema "
            "(elimina erros sintáticos, NÃO semânticos), campos nullable/opcionais e enums 'unclear'/'other'+detail, "
            "loops de validação-retry com feedback de erro (e quando o retry falha por ausência de dados), "
            "Message Batches API (50% off, 24h, custom_id, sem multi-turn tools) e revisão multi-instância / multi-pass."
        ),
        "focus": (
            "Critérios explícitos, few-shot cirúrgico, tool_use + JSON Schema (sintaxe vs semântica), "
            "campos nullable, validation-retry, Message Batches API e revisão multi-instância / multi-pass"
        ),
    },
    {
        "sectionNumber": 5,
        "title": "Domínio 5 · Gestão de Contexto e Confiabilidade",
        "titleEn": "Context Management & Reliability",
        "weightPercent": 15,
        "weightLabel": "15% da prova",
        "xpMultiplier": 1.15,
        "accentHex": "#14B8A6",
        "categoryIds": ["ccar_f_contexto"],
        "summary": (
            "Riscos da sumarização progressiva, bloco persistente de 'case facts', mitigação de lost-in-the-middle, "
            "trimming de saídas verbosas de tools, gatilhos reais de escalonamento (pedido humano explícito "
            "imediato e lacunas de política — NUNCA sentimento ou autoconfiança do modelo), propagação estruturada "
            "de erros (falha de acesso vs resultado vazio válido), scratchpads + /compact + manifestos de recovery, "
            "amostragem estratificada + calibração por campo, proveniência claim-source e datas/conflitos estatísticos."
        ),
        "focus": (
            "Bloco de case facts, trimming de tools, gatilhos de escalonamento, erro vs vazio válido, "
            "scratchpads + manifestos, amostragem estratificada e proveniência com datas e estatísticas conflitantes"
        ),
    },
]

TERRITORIES = [
    {
        "id": "ccar_f_agentes",
        "num": 1,
        "name": "Cidadela da Orquestração Agêntica",
        "short": "D1 · Agentes (27%)",
        "sectionNumber": 1,
        "col": "#E06C43",
        "mx": 0.17,
        "my": 0.28,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_ccar_mcp",
    },
    {
        "id": "ccar_f_mcp",
        "num": 2,
        "name": "Forja do Protocolo MCP",
        "short": "D2 · MCP & Tools (18%)",
        "sectionNumber": 2,
        "col": "#F59E0B",
        "mx": 0.50,
        "my": 0.28,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_ccao_fluxos",
    },
    {
        "id": "ccar_f_code",
        "num": 3,
        "name": "Bastião do Claude Code",
        "short": "D3 · Claude Code (20%)",
        "sectionNumber": 3,
        "col": "#FB923C",
        "mx": 0.83,
        "my": 0.28,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_ccao_projetos",
    },
    {
        "id": "ccar_f_prompts",
        "num": 4,
        "name": "Templo das Saídas Estruturadas",
        "short": "D4 · Prompts & JSON (20%)",
        "sectionNumber": 4,
        "col": "#F43F5E",
        "mx": 0.30,
        "my": 0.72,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_ccao_prompts",
    },
    {
        "id": "ccar_f_contexto",
        "num": 5,
        "name": "Torre do Contexto & Confiabilidade",
        "short": "D5 · Contexto (15%)",
        "sectionNumber": 5,
        "col": "#14B8A6",
        "mx": 0.68,
        "my": 0.72,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_ccao_qualidade",
    },
]

BOSS_ROSTER = [
    {
        "bossKey": "boss_ccar_f",
        "anchorQId": "ccar_f_q1",
        "terr": "ccar_f_agentes",
        "name": "Arconte do Loop Infinito",
        "role": "Guardião do Domínio 1 · Arquitetura Agêntica (27%)",
        "col": "#E06C43",
        "kind": "archon",
        "sig": "lightning",
        "hp": 100,
        "audioId": "ccar_f_d1_1",
        "audioTitle": "1.1 Loop Agêntico & stop_reason",
        "relic": "Lâmina do stop_reason & Hook Determinístico",
        "move": "Loop Sem Condição de Parada",
    },
    {
        "bossKey": "boss_ccao_d4",
        "anchorQId": "ccar_f_q17",
        "terr": "ccar_f_mcp",
        "name": "Titã das Ferramentas Ambíguas",
        "role": "Guardião do Domínio 2 · Tools & MCP (18%)",
        "col": "#F59E0B",
        "kind": "golem",
        "sig": "horn",
        "hp": 100,
        "audioId": "ccar_f_d2_1",
        "audioTitle": "2.1 Descrições, Escopo & tool_choice",
        "relic": "Forja do Contrato MCP & tool_choice",
        "move": "Sobrecarga de 18 Tools Genéricas",
    },
    {
        "bossKey": "boss_ccao_d5",
        "anchorQId": "ccar_f_q28",
        "terr": "ccar_f_code",
        "name": "Sabotador do CLAUDE.md",
        "role": "Guardião do Domínio 3 · Claude Code & CI/CD (20%)",
        "col": "#FB923C",
        "kind": "specter",
        "sig": "shield",
        "hp": 100,
        "audioId": "ccar_f_d3_1",
        "audioTitle": "3.1 Hierarquia CLAUDE.md, @import & Rules",
        "relic": "Grimório das Rules Globais & Skills Fork",
        "move": "Regra Esquecida no ~/.claude/CLAUDE.md",
    },
    {
        "bossKey": "boss_ccao_d1",
        "anchorQId": "ccar_f_q40",
        "terr": "ccar_f_prompts",
        "name": "Quimera do JSON Quebrado",
        "role": "Guardiã do Domínio 4 · Prompts & Output Estruturado (20%)",
        "col": "#F43F5E",
        "kind": "chimera",
        "sig": "fanfare",
        "hp": 100,
        "audioId": "ccar_f_d4_1",
        "audioTitle": "4.1 Critérios Explícitos & Few-Shot Cirúrgico",
        "relic": "Prisma do JSON Schema & Batch Assíncrono",
        "move": "Erro Semântico Sob Schema Válido",
    },
    {
        "bossKey": "boss_ccao_d2",
        "anchorQId": "ccar_f_q52",
        "terr": "ccar_f_contexto",
        "name": "Colosso da Janela Poluída",
        "role": "Guardião do Domínio 5 · Contexto & Confiabilidade (15%)",
        "col": "#14B8A6",
        "kind": "colossus",
        "sig": "bell",
        "hp": 100,
        "audioId": "ccar_f_d5_1",
        "audioTitle": "5.1 Fatos Persistentes & Trimming de Tools",
        "relic": "Manifesto de Proveniência & Recovery",
        "move": "Sumarização Progressiva Que Apaga Datas",
    },
]

BRIEFINGS = {
    # =========================================================================
    # DOMÍNIO 1: AGENTIC ARCHITECTURE & ORCHESTRATION (27% — MAIOR PESO)
    # =========================================================================
    "ccar_f_agentes": {
        "sectionBadge": "Domínio 1 · 27% da Prova (MAIOR PESO) · Arquitetura Agêntica e Orquestração",
        "hintAudioId": "hint_ccar_f_agentes",
        "lessons": [
            {
                "audioId": "ccar_f_d1_1",
                "tabLabel": "1.1 Loop Agêntico & stop_reason",
                "headline": "Como o loop agêntico realmente funciona: controle por stop_reason e escolha entre Prompt Chaining e Decomposição Dinâmica",
                "script": (
                    "O Domínio 1 vale **27% da prova CCAR-F** — é o maior peso do exame! Tudo começa no ciclo de execução "
                    "do loop agêntico com a Claude API.\n\n"
                    "No loop correto, você envia o histórico de mensagens e as ferramentas disponíveis, inspeciona "
                    "**`response.stop_reason`** e decide o próximo passo de forma estruturada:\n"
                    "• Se `stop_reason == \"tool_use\"`: extraia os blocos `tool_use`, execute cada ferramenta localmente ou via MCP, "
                    "adicione a resposta do assistente e os blocos `tool_result` (com o `tool_use_id` correspondente) de volta ao "
                    "histórico `messages` e chame Claude novamente.\n"
                    "• Se `stop_reason == \"end_turn\"`: Claude finalizou o raciocínio e entregou a resposta final — encerre o loop!\n\n"
                    "NUNCA use parsing de texto livre (como procurar `'DONE'` ou `'Final Answer:'`) nem um limite fixo arbitrário "
                    "(ex.: `for _ in range(3)`) como mecanismo principal de parada — limites de segurança (`max_turns`) são apenas "
                    "guardrails contra loops infinitos, jamais o critério normal de conclusão.\n\n"
                    "Outro ponto cobrado na prova: **Prompt Chaining** (etapas sequenciais fixas e previsíveis, ex.: fluxo regulatório "
                    "com 4 passos obrigatórios na mesma ordem) vs. **Decomposição Dinâmica / Adaptativa** (quando o passo 2 depende "
                    "do que o agente descobriu no passo 1, como mapear um repositório legado antes de planejar refatorações)."
                ),
                "codeLang": "Python · Anthropic Agentic Loop",
                "codeSnippet": (
                    "while True:\n"
                    "    response = client.messages.create(\n"
                    "        model=\"claude-sonnet-4-6\",\n"
                    "        max_tokens=4096,\n"
                    "        tools=TOOLS,\n"
                    "        messages=messages,\n"
                    "    )\n"
                    "    messages.append({\"role\": \"assistant\", \"content\": response.content})\n\n"
                    "    if response.stop_reason == \"end_turn\":\n"
                    "        return extract_text(response.content)  # Condição primária de parada\n\n"
                    "    if response.stop_reason == \"tool_use\":\n"
                    "        tool_results = [\n"
                    "            {\"type\": \"tool_result\", \"tool_use_id\": b.id, \"content\": run_tool(b.name, b.input)}\n"
                    "            for b in response.content if b.type == \"tool_use\"\n"
                    "        ]\n"
                    "        messages.append({\"role\": \"user\", \"content\": tool_results})"
                ),
                "realExample": (
                    "❌ ERRADO: Encerrar o loop verificando `if 'CONCLUÍDO' in text:` ou parar após exatamente 2 chamadas de ferramenta sem checar `stop_reason`.\n"
                    "✅ CERTO: Governar o loop exclusivamente via `response.stop_reason` (`'tool_use'` continua com `tool_result` anexado ao histórico; `'end_turn'` encerra), mantendo um `max_turns` apenas como teto de segurança."
                ),
                "decisionTable": [
                    {"when": "Controlar quando o agente deve chamar tools vs encerrar", "pick": "Inspecionar response.stop_reason ('tool_use' vs 'end_turn')", "avoid": "Regex/parsing em texto natural ou contador fixo sem stop_reason"},
                    {"when": "Devolver saída de ferramentas para Claude continuar raciocinando", "pick": "Anexar assistant content + blocos tool_result ao histórico messages", "avoid": "Abrir nova chamada stateless só com o texto do último resultado"},
                    {"when": "Fluxo determinístico com etapas fixas e auditáveis na mesma ordem", "pick": "Prompt Chaining explícito (etapa 1 → 2 → 3)", "avoid": "Agente totalmente aberto que pode pular passos obrigatórios"},
                    {"when": "Refatoração ou pesquisa onde próximos passos dependem de descobertas", "pick": "Decomposição Dinâmica / Adaptativa via agente", "avoid": "Prompt chaining rígido que assume arquivos/subtarefas de antemão"},
                ],
                "glossaryEn": [
                    {"en": "stop_reason", "pt": "Motivo de parada da resposta", "tip": "Valores chave no loop: 'tool_use' (executar tool e continuar) e 'end_turn' (terminar)."},
                    {"en": "tool_result block", "pt": "Bloco de retorno da ferramenta", "tip": "Deve referenciar tool_use_id exato e ser anexado ao histórico de mensagens."},
                    {"en": "Dynamic decomposition", "pt": "Decomposição adaptativa", "tip": "O agente descobre o terreno primeiro e gera subtarefas conforme o que encontra."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: A prova adora oferecer 'adicionar a instrução responda TASK_COMPLETE ao terminar e fazer string match' como distrator! Parsing de texto natural falha quando o modelo cita a palavra no meio do raciocínio — use SEMPRE `response.stop_reason`!",
                "rule": "⭐ Regra de Ouro 1.1: Loop agêntico = `stop_reason == 'tool_use'` vs `'end_turn'` · Ordem fixa previsível = Prompt Chaining · Terreno desconhecido = Decomposição Dinâmica!",
            },
            {
                "audioId": "ccar_f_d1_2",
                "tabLabel": "1.2 Hub-and-Spoke, Task & Paralelismo",
                "headline": "Arquitetura Coordenador-Subagentes (Hub-and-Spoke), contexto isolado, Task tool e execução paralela",
                "script": (
                    "Sistemas multiagente na CCAR-F seguem o padrão **Hub-and-Spoke (Coordenador-Subagentes)**: o **Coordenador** "
                    "decompõe o objetivo, delega subtarefas especializadas, consolida resultados e trata falhas. Os subagentes NÃO "
                    "conversam diretamente entre si — toda comunicação passa pelo Coordenador para garantir observabilidade, "
                    "controle de estado e síntese coerente.\n\n"
                    "REGRA CRÍTICA DE CONTEXTO ISOLADO: **subagentes NÃO herdam automaticamente o histórico de conversa do "
                    "coordenador nem a saída de subagentes irmãos!** Se o subagente de síntese precisa dos achados do subagente "
                    "de pesquisa, o Coordenador deve passar esses dados **explicitamente** no prompt da invocação — preferencialmente "
                    "em formato estruturado que separe conteúdo de metadados (URLs, datas, fontes).\n\n"
                    "No **Claude Agent SDK**, o Coordenador invoca subagentes usando a ferramenta **`Task`** — portanto, **`\"Task\"` "
                    "precisa constar explicitamente em `allowedTools` do coordenador!** Cada subagente é declarado via "
                    "**`AgentDefinition`** (descrição clara, system prompt dedicado e lista enxuta de tools permitidas).\n\n"
                    "Para reduzir latência em pesquisas independentes (ex.: analisar 4 módulos ou 4 fontes simultaneamente), "
                    "o Coordenador deve emitir **múltiplas chamadas `Task` no MESMO turno de resposta** (execução paralela), "
                    "em vez de chamar um subagente por turno sequencialmente!"
                ),
                "codeLang": "Python · Claude Agent SDK (AgentDefinition + Task)",
                "codeSnippet": (
                    "from claude_agent_sdk import AgentDefinition, ClaudeAgentOptions\n\n"
                    "options = ClaudeAgentOptions(\n"
                    "    allowed_tools=[\"Task\", \"Read\"],  # 'Task' é OBRIGATÓRIO para invocar subagentes!\n"
                    "    agents={\n"
                    "        \"web_researcher\": AgentDefinition(\n"
                    "            description=\"Busca fontes externas atuais e retorna fatos estruturados com URLs e datas.\",\n"
                    "            prompt=\"Retorne JSON com claims, source_url e published_date. Não sintetize relatório final.\",\n"
                    "            tools=[\"web_search\", \"fetch_url\"],\n"
                    "        ),\n"
                    "        \"report_synthesizer\": AgentDefinition(\n"
                    "            description=\"Consolida achados estruturados já coletados em relatório executivo.\",\n"
                    "            prompt=\"Use apenas os achados fornecidos explicitamente na entrada. Preserve citações.\",\n"
                    "            tools=[\"Read\"],  # Sem web_search — escopo mínimo!\n"
                    "        ),\n"
                    "    },\n"
                    ")"
                ),
                "realExample": (
                    "❌ ERRADO: Definir subagentes em `agents={...}`, esquecer `'Task'` em `allowed_tools` do coordenador e chamar o subagente de síntese dizendo 'agora escreva o relatório com o que o pesquisador acabou de achar' sem passar os dados.\n"
                    "✅ CERTO: Incluir `'Task'` em `allowed_tools`, emitir múltiplos `Task` em paralelo no mesmo turno para pesquisas independentes e injetar os resultados estruturados explicitamente no prompt do subagente de síntese."
                ),
                "decisionTable": [
                    {"when": "Coordenador não consegue acionar subagentes definidos em AgentDefinition", "pick": "Adicionar 'Task' em allowedTools do coordenador", "avoid": "Aumentar max_tokens ou reescrever o prompt do subagente"},
                    {"when": "Subagente downstream alucina ou ignora descobertas de um subagente anterior", "pick": "Passar achados completos explicitamente no prompt do Task", "avoid": "Assumir que subagentes compartilham histórico de memória"},
                    {"when": "Coletar evidências de 4 fontes independentes com menor latência", "pick": "Emitir 4 chamadas Task no mesmo turno do coordenador (paralelo)", "avoid": "Loop sequencial esperando cada subagente terminar antes do próximo"},
                    {"when": "Organizar comunicação entre 3 subagentes especialistas", "pick": "Hub-and-Spoke (todos reportam ao Coordenador)", "avoid": "Mesh caótico onde subagentes trocam mensagens diretas entre si"},
                ],
                "glossaryEn": [
                    {"en": "Hub-and-spoke", "pt": "Arquitetura coordenador-subagentes", "tip": "Coordenador centraliza decomposição, roteamento, recuperação de erros e síntese."},
                    {"en": "Isolated subagent context", "pt": "Contexto isolado do subagente", "tip": "Subagente nasce limpo — não vê histórico do coordenador nem saídas de irmãos."},
                    {"en": "AgentDefinition", "pt": "Definição declarativa de subagente", "tip": "Especifica description, prompt e tools restritas no Claude Agent SDK."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: O cenário diz que o subagente `synthesizer` gerou dados inventados mesmo depois de o subagente `researcher` ter retornado dados perfeitos. A causa raiz NÃO é temperatura alta: é **contexto isolado**! O coordenador esqueceu de incluir os achados estruturados no prompt passado ao `synthesizer`!",
                "rule": "⭐ Regra de Ouro 1.2: Subagente = contexto isolado (passe dados explícitos) · Invocar subagente exige `'Task'` em `allowedTools` · Paralelismo = múltiplos `Task` no mesmo turno!",
            },
            {
                "audioId": "ccar_f_d1_3",
                "tabLabel": "1.3 Hooks Determinísticos & Sessões",
                "headline": "Programmatic Enforcement (Hooks) vs Prompts Probabilísticos, Handoffs e gestão de sessões (--resume / fork_session)",
                "script": (
                    "Um dos princípios mais cobrados na CCAR-F é a diferença entre **controle probabilístico (prompt)** e "
                    "**controle determinístico (programático / hooks)**.\n\n"
                    "Instruções no system prompt ('nunca reembolse acima de US$ 500 sem aprovação humana' ou 'sempre chame "
                    "`get_customer` antes de `process_refund`') têm taxa de falha não nula sob edge cases ou pressão do usuário! "
                    "Para regras de compliance, limites financeiros ou pré-requisitos obrigatórios, use **hooks programáticos do "
                    "Claude Agent SDK**:\n"
                    "• **`PreToolUse` hook:** intercepta a chamada da ferramenta ANTES da execução — bloqueia determinísticamente "
                    "`process_refund` se `amount > 500` (redirecionando para escalonamento) ou se `get_customer` ainda não foi "
                    "executado na sessão!\n"
                    "• **`PostToolUse` hook:** intercepta e normaliza a saída de ferramentas heterogêneas (ex.: converter Unix "
                    "timestamps para ISO-8601 ou valores em centavos inteiros para formato decimal padrão) ANTES de devolver ao modelo.\n\n"
                    "Na **gestão de sessões** de longo prazo:\n"
                    "• **`--resume <session-name>`:** retoma uma sessão nomeada preservando histórico e contexto anterior.\n"
                    "• **`fork_session`:** cria ramificações independentes a partir de uma mesma linha de base de análise "
                    "(ex.: testar duas arquiteturas concorrentes sem re-escanear o repositório inteiro!).\n"
                    "• **Atenção quando arquivos mudaram:** se outro dev alterou os arquivos desde a sessão anterior, retomar "
                    "cegamente com resultados antigos de ferramentas no histórico causa bugs — prefira iniciar sessão limpa "
                    "injetando um resumo estruturado ou informar explicitamente os arquivos modificados."
                ),
                "codeLang": "Python · Agent SDK PreToolUse & PostToolUse Hooks",
                "codeSnippet": (
                    "async def guard_refund_pre_hook(tool_name: str, tool_input: dict, state: dict):\n"
                    "    if tool_name == \"process_refund\":\n"
                    "        if not state.get(\"customer_verified\"):\n"
                    "            return {\"decision\": \"block\", \"reason\": \"Execute get_customer antes de process_refund.\"}\n"
                    "        if tool_input.get(\"amount_usd\", 0) > 500:\n"
                    "            return {\"decision\": \"block\", \"reason\": \"Reembolso > $500 exige escalonamento humano.\"}\n"
                    "    return {\"decision\": \"allow\"}\n\n"
                    "async def normalize_post_hook(tool_name: str, tool_output: dict):\n"
                    "    if \"created_epoch\" in tool_output:\n"
                    "        tool_output[\"created_iso\"] = epoch_to_iso8601(tool_output.pop(\"created_epoch\"))\n"
                    "    return tool_output"
                ),
                "realExample": (
                    "❌ ERRADO: Colocar 'NUNCA REEMBOLSE ACIMA DE $500 — ISSO É CRÍTICO!!!' em caixa alta no system prompt esperando 100% de garantia em auditoria financeira.\n"
                    "✅ CERTO: Usar um hook `PreToolUse` determinístico que bloqueia qualquer chamada `process_refund` com `amount > 500` ou sem `get_customer` prévio, gerando um handoff estruturado (ID do cliente, valor, causa raiz, ação recomendada) para o atendente humano."
                ),
                "decisionTable": [
                    {"when": "Bloquear reembolsos > $500 ou exigir pré-requisito get_customer com 100% de garantia", "pick": "Hook programático (PreToolUse) no Agent SDK", "avoid": "Apenas reforçar o texto do system prompt em maiúsculas"},
                    {"when": "Padronizar timestamps Unix/centavos retornados por múltiplos sistemas legados", "pick": "Hook PostToolUse transformando o payload antes do modelo ver", "avoid": "Pedir ao LLM para converter matematicamente cada timestamp"},
                    {"when": "Explorar duas abordagens arquiteturais a partir da mesma análise do codebase", "pick": "fork_session a partir da sessão de análise compartilhada", "avoid": "Misturar as duas abordagens na mesma conversa ou reanalisar do zero"},
                    {"when": "Escalonar atendimento complexo para um especialista humano", "pick": "Handoff estruturado (customer_id, causa raiz, valor, ação recomendada)", "avoid": "Despejar o log bruto de 40 turnos sem resumo estruturado"},
                ],
                "glossaryEn": [
                    {"en": "Programmatic enforcement", "pt": "Aplicação determinística por código", "tip": "Hooks garantem 100% de conformidade onde prompts só oferecem probabilidade."},
                    {"en": "PostToolUse hook", "pt": "Interceptador pós-ferramenta", "tip": "Normaliza formatos de saída (datas, moedas, campos) antes de Claude raciocinar."},
                    {"en": "fork_session", "pt": "Bifurcação de sessão", "tip": "Cria branches independentes a partir de um estado de análise compartilhado."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Sempre que a questão mencionar requisito regulatório, limite de reembolso ($500), ou pré-requisito obrigatório de sequência de ferramentas com 'guaranteed compliance / zero violations', descarte imediatamente opções de 'few-shot' ou 'system prompt mais forte' e escolha **hook programático / programmatic enforcement**!",
                "rule": "⭐ Regra de Ouro 1.3: Prompt = probabilístico · Hook = 100% determinístico! PreToolUse bloqueia violações · PostToolUse normaliza saídas · fork_session compara caminhos sem refazer análise!",
            },
        ],
    },

    # =========================================================================
    # DOMÍNIO 2: TOOL DESIGN & MCP INTEGRATION (18%)
    # =========================================================================
    "ccar_f_mcp": {
        "sectionBadge": "Domínio 2 · 18% da Prova · Design de Ferramentas e Integração MCP",
        "hintAudioId": "hint_ccar_f_mcp",
        "lessons": [
            {
                "audioId": "ccar_f_d2_1",
                "tabLabel": "2.1 Descrições, Escopo & tool_choice",
                "headline": "Descrições claras como motor de seleção, divisão de tools genéricas, escopo de 4–5 tools e controle via tool_choice",
                "script": (
                    "Na CCAR-F, **a descrição da ferramenta (tool description) é o mecanismo primário que o LLM usa para "
                    "escolher qual tool chamar**. Descrições vagas ou sobrepostas (ex.: `analyze_content` vs `analyze_document`) "
                    "são a causa #1 de roteamento incorreto.\n\n"
                    "Boas práticas de design de ferramentas:\n"
                    "• Escreva descrições ricas contendo: **propósito exato, formatos de entrada esperados, exemplos de consulta, "
                    "edge cases e fronteiras negativas explícitas** ('NÃO use para consultar pedidos — use `lookup_order`').\n"
                    "• **Divida ferramentas genéricas sobrecarregadas** (ex.: `manage_record` com 15 parâmetros opcionais) em "
                    "ferramentas pequenas e focadas (`get_customer`, `update_shipping_address`).\n"
                    "• **Escopo enxuto (4–5 tools por agente, não 18+):** dar 18 ferramentas a um único agente degrada a precisão "
                    "de seleção e amplia superfície de risco. Restrinja cada subagente ao menor conjunto necessário — por exemplo, "
                    "um agente de síntese não deve receber `web_search` (ou recebe no máximo uma tool restrita `verify_fact`).\n"
                    "• Revise também palavras-chave amplas no system prompt que acionam tools caras sem querer.\n\n"
                    "Domine os 3 modos de **`tool_choice`**:\n"
                    "• `{\"type\": \"auto\"}` — padrão: Claude decide se responde em texto ou chama alguma tool.\n"
                    "• `{\"type\": \"any\"}` — obriga Claude a chamar **alguma** das tools fornecidas (ele escolhe qual).\n"
                    "• `{\"type\": \"tool\", \"name\": \"extract_metadata\"}` (**forced**) — obriga Claude a chamar aquela "
                    "ferramenta específica naquela rodada (ideal para forçar extração estruturada obrigatória antes de prosseguir)."
                ),
                "codeLang": "Python · Tool Description + Forced tool_choice",
                "codeSnippet": (
                    "EXTRACT_TOOL = {\n"
                    "    \"name\": \"extract_invoice_header\",\n"
                    "    \"description\": (\n"
                    "        \"Extrai cabeçalho estruturado de uma fatura (número, data ISO, moeda e CNPJ). \"\n"
                    "        \"Use APENAS na etapa inicial de triagem. NÃO use para aprovar pagamentos ou buscar histórico.\"\n"
                    "    ),\n"
                    "    \"input_schema\": {\n"
                    "        \"type\": \"object\",\n"
                    "        \"properties\": {\"invoice_id\": {\"type\": \"string\"}, \"total_cents\": {\"type\": \"integer\"}},\n"
                    "        \"required\": [\"invoice_id\", \"total_cents\"],\n"
                    "    },\n"
                    "}\n\n"
                    "# Força a execução obrigatória desta tool antes de qualquer resposta em texto:\n"
                    "resp = client.messages.create(\n"
                    "    model=\"claude-sonnet-4-6\", max_tokens=1024, tools=[EXTRACT_TOOL],\n"
                    "    tool_choice={\"type\": \"tool\", \"name\": \"extract_invoice_header\"},\n"
                    "    messages=messages,\n"
                    ")"
                ),
                "realExample": (
                    "❌ ERRADO: Expor 18 ferramentas de CRM/ERP/Slack com descrições de 1 linha ('Busca dados') para o mesmo agente e tentar corrigir erros de seleção apenas com few-shot gigante.\n"
                    "✅ CERTO: Segmentar em 4–5 tools especializadas por papel, enriquecer cada descrição com formato de entrada, exemplos e limites claros ('NÃO use para X'), e usar `tool_choice` forçado quando uma etapa inicial estruturada for obrigatória."
                ),
                "decisionTable": [
                    {"when": "Agente confunde duas tools com nomes parecidos (ex.: analyze_content vs analyze_document)", "pick": "Reescrever descrições com formatos, exemplos e fronteiras explícitas (ou consolidar/renomear)", "avoid": "Adicionar mais 10 tools ou aumentar max_tokens"},
                    {"when": "Agente com 18 tools escolhe mal e invoca ações fora do papel", "pick": "Escopar cada subagente para 4–5 tools focadas no papel (menor privilégio)", "avoid": "Manter todas as 18 tools no mesmo agente"},
                    {"when": "Obrigar Claude a chamar exatamente extract_metadata na primeira rodada", "pick": "tool_choice={'type': 'tool', 'name': 'extract_metadata'}", "avoid": "tool_choice='auto' confiando só no texto do prompt"},
                    {"when": "Obrigar Claude a chamar pelo menos uma tool, deixando ele escolher qual", "pick": "tool_choice={'type': 'any'}", "avoid": "tool_choice='auto' (permite responder só em texto)"},
                ],
                "glossaryEn": [
                    {"en": "Scoped tool access", "pt": "Acesso restrito de ferramentas", "tip": "4–5 tools focadas por agente superam 18+ tools em precisão e segurança."},
                    {"en": "tool_choice: any", "pt": "Escolha obrigatória de alguma tool", "tip": "Garante que o modelo chama uma ferramenta (qualquer uma da lista), sem texto puro."},
                    {"en": "Forced tool_choice", "pt": "Ferramenta específica forçada", "tip": "{'type': 'tool', 'name': '...'} força exatamente aquela tool no turno."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Cuidado com a diferença entre `tool_choice: {'type': 'any'}` e `{'type': 'tool', 'name': 'X'}`! Use `'any'` quando Claude deve chamar *alguma* tool (ex.: roteamento entre 3 ferramentas de classificação) e `'tool'` com `'name'` quando precisa forçar *uma ferramenta específica*!",
                "rule": "⭐ Regra de Ouro 2.1: Descrição clara = #1 na seleção de tools · 4–5 tools por agente (não 18) · `auto` (opcional) vs `any` (qualquer tool) vs `tool` (tool específica)!",
            },
            {
                "audioId": "ccar_f_d2_2",
                "tabLabel": "2.2 Erros MCP, .mcp.json & Resources",
                "headline": "Erros estruturados MCP (isError + metadados), escopo de .mcp.json vs ~/.claude.json e MCP Resources",
                "script": (
                    "Quando uma ferramenta MCP falha, retornar uma string genérica como `'Operation failed'` ou devolver uma lista "
                    "vazia `[]` silencia a causa e leva o agente a **entrar em loops cegos de retry ou afirmar falsamente que "
                    "não existem registros**!\n\n"
                    "O padrão oficial da CCAR-F para erros MCP é sinalizar **`isError: true`** junto com **metadados estruturados**:\n"
                    "• **`errorCategory`**: `'transient'` (timeout/rede), `'validation'` (parâmetro inválido), `'business'` "
                    "(regra de negócio, ex.: prazo de reembolso expirado) ou `'permission'` (acesso negado).\n"
                    "• **`isRetryable`**: booleano explícito (`true` só para falhas transitórias; `false` para regra de negócio "
                    "ou permissão — evitando retries inúteis!).\n"
                    "• Mensagem acionável e resultados parciais se houver.\n\n"
                    "**Escopo de configuração MCP e segredos:**\n"
                    "• **`.mcp.json` (nível de projeto, versionado no Git):** compartilhado por toda a equipe. SEMPRE use "
                    "expansão de variáveis de ambiente (**`${GITHUB_TOKEN}`**) — NUNCA commite chaves literais!\n"
                    "• **`~/.claude.json` (nível de usuário):** servidores MCP pessoais ou experimentais que não devem ir para o repo.\n\n"
                    "**MCP Resources vs Tools:** use **MCP Resources** para expor catálogos **read-only** (esquemas de tabelas SQL, "
                    "índice de documentação, lista de issues) para que o agente consulte o que existe sem desperdiçar múltiplas "
                    "chamadas exploratórias de tools! E prefira servidores MCP da comunidade já maduros (GitHub, Jira, Slack) em "
                    "vez de reescrevê-los do zero — crie servidores MCP customizados apenas para sistemas internos proprietários."
                ),
                "codeLang": "JSON · .mcp.json + MCP Structured isError Payload",
                "codeSnippet": (
                    "// .mcp.json (na raiz do repositório — compartilhado via Git, sem segredos hardcoded)\n"
                    "{\n"
                    "  \"mcpServers\": {\n"
                    "    \"github\": {\n"
                    "      \"command\": \"npx\", \"args\": [\"-y\", \"@modelcontextprotocol/server-github\"],\n"
                    "      \"env\": { \"GITHUB_PERSONAL_ACCESS_TOKEN\": \"${GITHUB_TOKEN}\" }\n"
                    "    }\n"
                    "  }\n"
                    "}\n\n"
                    "// Resposta de erro estruturado retornada por uma MCP tool:\n"
                    "{\n"
                    "  \"isError\": true,\n"
                    "  \"content\": [{\n"
                    "    \"type\": \"text\",\n"
                    "    \"text\": \"{\\\"errorCategory\\\":\\\"business\\\",\\\"isRetryable\\\":false,\\\"message\\\":\\\"Janela de reembolso de 30 dias expirada para o pedido #9821.\\\"}\"\n"
                    "  }]\n"
                    "}"
                ),
                "realExample": (
                    "❌ ERRADO: Retornar `[]` quando o banco de dados dá timeout (o agente conclui que o cliente não tem pedidos!) ou commitar `GITHUB_TOKEN` literal dentro de `.mcp.json`.\n"
                    "✅ CERTO: Retornar `isError: true` com `errorCategory: 'transient'` e `isRetryable: true` em timeouts, colocar servidores de equipe em `.mcp.json` com `${ENV_VAR}` e servidores pessoais em `~/.claude.json`."
                ),
                "decisionTable": [
                    {"when": "Ferramenta MCP falha por timeout de rede vs regra de negócio", "pick": "isError: true + errorCategory ('transient' vs 'business') + isRetryable", "avoid": "String genérica 'Error' ou lista vazia []"},
                    {"when": "Compartilhar MCP server do GitHub/Postgres com o time sem vazar tokens", "pick": ".mcp.json na raiz do repo usando ${ENV_VAR}", "avoid": "~/.claude.json ou segredo hardcoded no .mcp.json"},
                    {"when": "Expor catálogo read-only de schemas de BD e docs para evitar loops exploratórios", "pick": "MCP Resources", "avoid": "Criar 6 tools exploratórias de listagem sequencial"},
                    {"when": "Integrar Claude com GitHub, Jira ou Slack padrão", "pick": "Servidor MCP da comunidade pronto", "avoid": "Construir servidor MCP customizado do zero"},
                ],
                "glossaryEn": [
                    {"en": "isError flag", "pt": "Sinalizador de erro MCP", "tip": "Indica explicitamente ao cliente/modelo que a execução da tool falhou."},
                    {"en": "${ENV_VAR} expansion", "pt": "Expansão de variável de ambiente", "tip": "Permite versionar .mcp.json no Git sem expor credenciais no código."},
                    {"en": "MCP Resources", "pt": "Recursos MCP (read-only)", "tip": "Expõem catálogos de conteúdo/esquemas diretamente para descoberta rápida."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Nunca confunda **resultado vazio válido** (`isError: false`, `records: []` — busca funcionou e não há registros) com **falha de acesso/timeout** (`isError: true`, `errorCategory: 'transient'`). Misturar os dois faz o agente mentir com confiança!",
                "rule": "⭐ Regra de Ouro 2.2: Erro MCP = `isError: true` + `errorCategory` + `isRetryable` · Time = `.mcp.json` com `${ENV_VAR}` · Pessoal = `~/.claude.json` · Catálogo read-only = MCP Resources!",
            },
            {
                "audioId": "ccar_f_d2_3",
                "tabLabel": "2.3 Tools Nativas (Grep, Glob, Edit)",
                "headline": "Dominando as ferramentas embutidas do Claude Code: Grep vs Glob, Edit vs Read+Write e leitura incremental",
                "script": (
                    "O Claude Code traz um conjunto enxuto de ferramentas nativas otimizadas para navegar e editar grandes bases de "
                    "código sem estourar a janela de contexto. A prova testa se você escolhe a ferramenta certa para cada padrão:\n\n"
                    "• **`Grep`** — busca por **CONTEÚDO** (regex/padrões dentro dos arquivos). Ideal para localizar todas as "
                    "chamadas de uma função (`calculateDiscount`), encontrar imports, chaves de tradução ou strings de erro.\n"
                    "• **`Glob`** — busca por **CAMINHO / NOME DE ARQUIVO** (ex.: `**/*.test.tsx`, `src/services/*.ts`). Ideal "
                    "para mapear a estrutura do projeto ou listar arquivos de uma extensão sem ler seu conteúdo.\n"
                    "• **`Edit`** — substituição cirúrgica de um trecho de texto **único** dentro de um arquivo (rápido e seguro "
                    "para mudanças localizadas).\n"
                    "• **`Read` + `Write`** — fallback seguro quando `Edit` falha porque o trecho alvo não é único no arquivo "
                    "(múltiplas ocorrências idênticas) ou quando a mudança reescreve quase todo o arquivo!\n\n"
                    "**Leitura incremental do codebase:** em vez de carregar arquivos inteiros enormes logo de cara, use `Glob` "
                    "para mapear caminhos, `Grep` para localizar pontos de entrada/símbolos exatos e `Read` apenas nos intervalos "
                    "de linhas relevantes — preservando contexto para o raciocínio!"
                ),
                "codeLang": "Workflow · Claude Code Built-in Tools Strategy",
                "codeSnippet": (
                    "# 1. Descobrir arquivos de teste no monorepo (por nome/caminho):\n"
                    "Glob(pattern=\"packages/**/*.test.tsx\")\n\n"
                    "# 2. Encontrar todos os chamadores de uma função obsoleta (por conteúdo):\n"
                    "Grep(pattern=\"legacyComputeTax\\(\", path=\"packages/\")\n\n"
                    "# 3. Ler apenas o trecho ao redor do match encontrado:\n"
                    "Read(file_path=\"packages/billing/tax.ts\", offset=110, limit=45)\n\n"
                    "# 4. Alteração localizada única -> Edit | Match ambíguo ou rewrite amplo -> Read + Write"
                ),
                "realExample": (
                    "❌ ERRADO: Usar `Glob` para procurar onde a função `validateToken` é chamada dentro do código, ou carregar todos os 40 arquivos do diretório `src/` com `Read` antes de buscar.\n"
                    "✅ CERTO: Usar `Grep` para achar referências de conteúdo (`validateToken`), `Glob` para padrões de caminho (`**/*.spec.ts`), `Read` só nas seções relevantes e `Read` + `Write` se `Edit` falhar por match não-único."
                ),
                "decisionTable": [
                    {"when": "Encontrar todos os arquivos que chamam ou importam uma função", "pick": "Grep (busca no conteúdo dos arquivos)", "avoid": "Glob (só olha nomes/caminhos de arquivo)"},
                    {"when": "Listar todos os arquivos de teste ou migrações SQL no repo", "pick": "Glob (ex.: **/*.test.ts ou migrations/*.sql)", "avoid": "Grep varrendo texto de todos os arquivos"},
                    {"when": "Aplicar patch pontual em trecho único de um arquivo grande", "pick": "Edit (substituição direcionada)", "avoid": "Reescrever o arquivo inteiro manualmente sem necessidade"},
                    {"when": "Edit falha porque o trecho alvo aparece repetido em vários lugares ou é um rewrite total", "pick": "Read + contexto mais amplo ou fallback Read + Write", "avoid": "Repetir a mesma chamada Edit idêntica em loop"},
                ],
                "glossaryEn": [
                    {"en": "Grep tool", "pt": "Busca por conteúdo (regex)", "tip": "Localiza símbolos, chamadas de função, imports e mensagens de erro dentro do código."},
                    {"en": "Glob tool", "pt": "Busca por padrão de caminho", "tip": "Encontra arquivos por nome/extensão (ex.: src/**/*.tsx) sem ler conteúdo."},
                    {"en": "Incremental reading", "pt": "Leitura sob demanda", "tip": "Grep para achar linha exata → Read focado, evitando encher o contexto."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: A questão descreve um desenvolvedor querendo achar todos os arquivos que contêm `TODO: deprecate` e oferece `Glob` como opção. Cuidado: `Glob` filtra **nomes de arquivo**, nunca texto interno! Conteúdo = `Grep`; nome/caminho = `Glob`!",
                "rule": "⭐ Regra de Ouro 2.3: Conteúdo = `Grep` · Nome/caminho = `Glob` · Patch único = `Edit` · Match não-único/rewrite = `Read`+`Write` · Leia sempre de forma incremental!",
            },
        ],
    },

    # =========================================================================
    # DOMÍNIO 3: CLAUDE CODE CONFIGURATION & WORKFLOWS (20%)
    # =========================================================================
    "ccar_f_code": {
        "sectionBadge": "Domínio 3 · 20% da Prova · Configuração e Fluxos do Claude Code",
        "hintAudioId": "hint_ccar_f_code",
        "lessons": [
            {
                "audioId": "ccar_f_d3_1",
                "tabLabel": "3.1 CLAUDE.md, @import & Rules",
                "headline": "Hierarquia de CLAUDE.md, modularização com @import, regras por glob em .claude/rules/ e diagnóstico com /memory",
                "script": (
                    "Entender onde moram as instruções do Claude Code é essencial para times inteiros trabalharem com consistência "
                    "— e é questão garantida na CCAR-F!\n\n"
                    "**Hierarquia de 3 níveis do `CLAUDE.md`:**\n"
                    "1. **Usuário (`~/.claude/CLAUDE.md`):** preferências pessoais do dev (atalhos, estilo pessoal). **NÃO** é "
                    "compartilhado via Git!\n"
                    "2. **Projeto (`.claude/CLAUDE.md` ou `CLAUDE.md` na raiz do repo):** convenções da equipe versionadas no Git "
                    "(arquitetura, comandos de teste, padrões de erro).\n"
                    "3. **Subdiretório (`services/payments/CLAUDE.md`):** regras carregadas quando Claude trabalha em arquivos "
                    "daquele subdiretório específico.\n\n"
                    "**Escalando e modularizando sem duplicação:**\n"
                    "• **`@import`:** dentro do `CLAUDE.md`, inclua arquivos compartilhados com `@docs/api-conventions.md` "
                    "para manter fonte única de verdade em vez de colar 600 linhas.\n"
                    "• **`.claude/rules/*.md` com YAML frontmatter `paths:`:** quando uma convenção se aplica a arquivos "
                    "espalhados em vários diretórios (ex.: todos os testes `**/*.test.tsx` ou APIs `src/api/**/*`), crie uma regra "
                    "em `.claude/rules/` com globs `paths:`! Muito superior a duplicar `CLAUDE.md` em 15 subpastas.\n"
                    "• **Comando `/memory`:** primeira ferramenta de diagnóstico quando Claude ignora uma regra — mostra "
                    "exatamente quais arquivos `CLAUDE.md` e rules foram carregados na sessão atual!"
                ),
                "codeLang": "Markdown + YAML · CLAUDE.md (@import) & .claude/rules/testing.md",
                "codeSnippet": (
                    "# .claude/CLAUDE.md (versionado no Git para toda a equipe)\n"
                    "## Padrões de Engenharia\n"
                    "- Rode `pnpm test` antes de concluir qualquer alteração.\n"
                    "@docs/error-handling-standard.md\n"
                    "@docs/security-checklist.md\n\n"
                    "# .claude/rules/react-tests.md (aplicado automaticamente a qualquer teste no monorepo)\n"
                    "---\n"
                    "paths:\n"
                    "  - \"**/*.test.tsx\"\n"
                    "  - \"**/*.spec.tsx\"\n"
                    "---\n"
                    "- Use React Testing Library com queries acessíveis (`getByRole`), nunca seletores de classe CSS.\n"
                    "- Sempre faça mock de chamadas externas via MSW; proibido acesso à rede em testes unitários."
                ),
                "realExample": (
                    "❌ ERRADO: Um tech lead coloca as convenções do time em `~/.claude/CLAUDE.md` (só funciona na máquina dele!) ou copia o mesmo `CLAUDE.md` de testes em 12 pastas diferentes.\n"
                    "✅ CERTO: Rodar `/memory` para diagnosticar arquivos carregados, mover regras de equipe para `.claude/CLAUDE.md` com `@import`, e usar `.claude/rules/*.md` com `paths: [\"**/*.test.tsx\"]` para convenções transversais por glob."
                ),
                "decisionTable": [
                    {"when": "Novo dev entra no projeto e Claude ignora regras que funcionam no laptop do líder", "pick": "Rodar /memory e mover regras de ~/.claude/CLAUDE.md para .claude/CLAUDE.md no Git", "avoid": "Pedir para cada dev copiar manualmente o arquivo pessoal"},
                    {"when": "Aplicar padrão de testes em **/*.test.tsx espalhados por 20 pastas do monorepo", "pick": ".claude/rules/tests.md com YAML frontmatter paths: ['**/*.test.tsx']", "avoid": "Duplicar CLAUDE.md em cada uma das 20 subpastas"},
                    {"when": "CLAUDE.md ficou gigante duplicando specs já existentes em docs/", "pick": "Modularizar com sintaxe @import (ex.: @docs/api-spec.md)", "avoid": "Manter texto duplicado que fica desatualizado"},
                    {"when": "Verificar rapidamente quais arquivos de instrução estão ativos na sessão", "pick": "Executar /memory no Claude Code", "avoid": "Adivinhar ou reiniciar o terminal sem inspecionar"},
                ],
                "glossaryEn": [
                    {"en": ".claude/rules/ paths glob", "pt": "Regras condicionais por caminho", "tip": "Frontmatter YAML paths: aplica instruções a globs como **/*.test.tsx em todo o repo."},
                    {"en": "@import syntax", "pt": "Importação modular no CLAUDE.md", "tip": "Referencia arquivos externos sem copiar/colar documentação."},
                    {"en": "/memory command", "pt": "Diagnóstico de memória/regras", "tip": "Lista exatamente quais CLAUDE.md e rules estão carregados na sessão."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: `CLAUDE.md` em subdiretório funciona para uma pasta específica, mas se o enunciado falar em **arquivos espalhados por todo o repositório** (ex.: `**/*.test.tsx` ou `**/migrations/*.sql`), a resposta certa é SEMPRE **`.claude/rules/` com frontmatter `paths:`**!",
                "rule": "⭐ Regra de Ouro 3.1: Time = `.claude/CLAUDE.md` (Git) · Pessoal = `~/.claude/CLAUDE.md` · Cross-cutting por glob = `.claude/rules/` com `paths:` · Diagnóstico = `/memory`!",
            },
            {
                "audioId": "ccar_f_d3_2",
                "tabLabel": "3.2 Commands, Skills & Plan Mode",
                "headline": "Slash Commands, Skills com SKILL.md (context: fork), Plan Mode vs Execução Direta e Refinamento Iterativo",
                "script": (
                    "Para automações reutilizáveis sem inflar o contexto base do `CLAUDE.md`, o Claude Code oferece dois mecanismos "
                    "complementares:\n"
                    "• **Custom Slash Commands:** `.claude/commands/` (compartilhados via Git com o time) vs `~/.claude/commands/` "
                    "(atalhos pessoais).\n"
                    "• **Skills (`.claude/skills/<nome>/SKILL.md`):** fluxos sob demanda carregados apenas quando relevantes/invocados! "
                    "O frontmatter YAML do `SKILL.md` traz 3 campos cobrados na prova:\n"
                    "  1. **`context: fork`** — executa a skill em um subagente com contexto isolado para que leituras extensas "
                    "e logs verbosos NÃO poluam a conversa principal!\n"
                    "  2. **`allowed-tools`** — restringe estritamente quais ferramentas a skill pode usar (ex.: `[Read, Grep, Glob]` "
                    "para uma auditoria read-only segura).\n"
                    "  3. **`argument-hint`** — orienta o desenvolvedor sobre os parâmetros esperados ao invocar a skill.\n\n"
                    "**Plan Mode vs Execução Direta & Subagente `Explore`:**\n"
                    "• Use **Plan Mode** para refatorações multi-arquivo, mudanças arquiteturais arriscadas, código desconhecido ou "
                    "múltiplas abordagens válidas — explore e alinhe o plano antes de editar!\n"
                    "• Use **Execução Direta** para correções simples, localizadas e inequívocas (ex.: null-check em 1 arquivo com "
                    "stack trace claro).\n"
                    "• Use o subagente **`Explore`** para descobertas verbosas no codebase sem poluir a janela principal.\n"
                    "• Quando prosa ambígua gera bugs sutis, use **refinamento iterativo**: exemplos concretos de entrada/saída, "
                    "**TDD** (escrever testes primeiro e iterar até passar) ou o **padrão entrevista** (pedir que Claude faça "
                    "perguntas esclarecedoras antes de codar)."
                ),
                "codeLang": "Markdown + YAML · .claude/skills/security-audit/SKILL.md",
                "codeSnippet": (
                    "---\n"
                    "name: security-audit\n"
                    "description: Audita um diretório em busca de segredos expostos, SQL injection e rotas sem autenticação.\n"
                    "context: fork\n"
                    "allowed-tools:\n"
                    "  - Read\n"
                    "  - Grep\n"
                    "  - Glob\n"
                    "argument-hint: \"<target-directory>\"\n"
                    "---\n"
                    "# Auditoria de Segurança Somente Leitura\n"
                    "Analise os arquivos em `$ARGUMENTS` e retorne apenas um resumo conciso com arquivo, linha e severidade.\n"
                    "NUNCA modifique arquivos durante a auditoria."
                ),
                "realExample": (
                    "❌ ERRADO: Colocar um checklist de 300 linhas de migração de banco usado 1x por mês dentro do `CLAUDE.md` raiz (consome contexto em toda sessão!) ou rodar uma auditoria verbosa na conversa principal sem `context: fork`.\n"
                    "✅ CERTO: Empacotar o workflow em `.claude/skills/<nome>/SKILL.md` com `context: fork`, `allowed-tools` read-only e `argument-hint`, usando Plan Mode para refatorações complexas e Execução Direta para fixes triviais."
                ),
                "decisionTable": [
                    {"when": "Skill faz muitas leituras verbosas e não deve poluir o contexto principal nem editar arquivos", "pick": "SKILL.md com context: fork e allowed-tools: [Read, Grep, Glob]", "avoid": "Instrução solta no CLAUDE.md raiz sem isolamento"},
                    {"when": "Refatoração de autenticação cruzando 18 arquivos com duas arquiteturas possíveis", "pick": "Plan Mode (explorar e aprovar plano antes de alterar)", "avoid": "Execução Direta alterando arquivos imediatamente"},
                    {"when": "Corrigir um TypeError simples em 2 linhas com stack trace exato", "pick": "Execução Direta (rápida e objetiva)", "avoid": "Plan Mode cerimonioso desnecessário"},
                    {"when": "Requisito ambíguo ou parser complexo gerando falhas em edge cases", "pick": "Exemplos concretos de I/O, TDD ou padrão entrevista antes de implementar", "avoid": "Repetir descrições abstratas em prosa esperando melhorar"},
                ],
                "glossaryEn": [
                    {"en": "context: fork", "pt": "Isolamento de contexto na Skill", "tip": "Roda a skill em subagente isolado; só o resumo final volta à sessão principal."},
                    {"en": "allowed-tools", "pt": "Lista de ferramentas permitidas", "tip": "Frontmatter do SKILL.md que impõe menor privilégio (ex.: read-only)."},
                    {"en": "Explore subagent", "pt": "Subagente de exploração", "tip": "Isola leituras exploratórias extensas do codebase protegendo o contexto principal."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se a questão perguntar por que mover um procedimento ocasional do `CLAUDE.md` para `.claude/skills/`, a razão é **carregamento sob demanda** (evitar poluir o contexto base de toda sessão). E se a skill gera muito output intermediário, adicione **`context: fork`**!",
                "rule": "⭐ Regra de Ouro 3.2: Skills = sob demanda + `context: fork` + `allowed-tools` + `argument-hint` · Complexo/multi-arquivo = Plan Mode · Fix simples = Execução Direta!",
            },
            {
                "audioId": "ccar_f_d3_3",
                "tabLabel": "3.3 Claude Code em CI/CD Headless",
                "headline": "Integrando Claude Code em pipelines CI/CD: -p, saída JSON validada, tetos de custo e revisão independente",
                "script": (
                    "Rodar `claude \"Revise este PR\"` dentro do GitHub Actions ou GitLab CI faz o pipeline **travar** esperando "
                    "entrada interativa! Para pipelines headless/CI, a CCAR-F cobra o domínio exato das flags oficiais:\n\n"
                    "• **`-p` / `--print`:** modo não interativo (headless) — executa a tarefa, imprime o resultado e encerra com código de saída limpo.\n"
                    "• **`--output-format json` + `--json-schema`:** devolve JSON estritamente estruturado pronto para scripts "
                    "postarem comentários inline no PR ou barrarem o merge!\n"
                    "• **`--max-turns` e `--max-budget-usd`:** guardrails obrigatórios em CI para impedir loops descontrolados ou "
                    "gastos imprevistos em PRs gigantes.\n"
                    "• **`--append-system-prompt` vs `--system-prompt`:** use `--append-system-prompt` quando quiser **somar** "
                    "diretrizes de revisão mantendo as capacidades padrão do Claude Code; `--system-prompt` substitui o prompt base!\n\n"
                    "**Duas boas práticas vitais de PR Review em CI:**\n"
                    "1. **Evitar comentários duplicados em novos commits:** forneça o histórico de comentários já postados ou um "
                    "`REVIEW.md` junto com o diff incremental para que Claude não repita apontamentos já feitos.\n"
                    "2. **Isolamento de sessão contra viés de confirmação:** NUNCA peça para a MESMA sessão que gerou o código "
                    "fazer a revisão final! Use uma **instância independente** do Claude para revisar — quem gerou o código "
                    "carrega premissas implícitas no histórico e tende a validar os próprios bugs!"
                ),
                "codeLang": "Bash · GitHub Actions Headless Claude Code CI",
                "codeSnippet": (
                    "claude -p \"Revise o diff do PR usando REVIEW.md e ignore issues já reportados nos comentários anteriores.\" \\\n"
                    "  --output-format json \\\n"
                    "  --json-schema '{\"type\":\"object\",\"properties\":{\"findings\":{\"type\":\"array\"}},\"required\":[\"findings\"]}' \\\n"
                    "  --append-system-prompt \"Reporte apenas bugs de segurança e corretude; ignore estilo.\" \\\n"
                    "  --max-turns 8 \\\n"
                    "  --max-budget-usd 1.50 \\\n"
                    "  > pr_review_output.json"
                ),
                "realExample": (
                    "❌ ERRADO: Executar `claude` interativo no CI sem `-p`, usar `--system-prompt` apagando o comportamento padrão de ferramentas, e pedir para a mesma sessão que escreveu o código aprovar seu próprio PR.\n"
                    "✅ CERTO: Usar `claude -p` com `--output-format json --json-schema`, `--append-system-prompt`, `--max-turns`, `--max-budget-usd`, contexto de comentários anteriores/`REVIEW.md` e uma instância independente para revisão."
                ),
                "decisionTable": [
                    {"when": "Pipeline CI trava aguardando input interativo do Claude Code", "pick": "Passar flag -p (--print) para execução headless", "avoid": "Rodar comando interativo com pipe de echo 'y'"},
                    {"when": "Pipeline precisa ler findings como JSON tipado para comentar em linhas do PR", "pick": "--output-format json combinado com --json-schema", "avoid": "Fazer regex em saída Markdown livre"},
                    {"when": "Adicionar regras de revisão no CI SEM perder instruções padrão do Claude Code", "pick": "--append-system-prompt (preserva o prompt base)", "avoid": "--system-prompt (sobrescreve totalmente o prompt base)"},
                    {"when": "Revisar código gerado pelo próprio Claude eliminando viés de auto-confirmação", "pick": "Invocar uma instância/sessão independente apenas com o diff e critérios", "avoid": "Perguntar na mesma sessão 'revise o código que você acabou de escrever'"},
                ],
                "glossaryEn": [
                    {"en": "-p / --print", "pt": "Modo headless (não interativo)", "tip": "Essencial para scripts e CI/CD; executa e encerra automaticamente."},
                    {"en": "--append-system-prompt", "pt": "Anexar ao system prompt", "tip": "Adiciona diretrizes extras preservando as capacidades nativas do Claude Code."},
                    {"en": "Self-confirmation bias", "pt": "Viés de auto-confirmação", "tip": "A mesma sessão que escreveu o código tende a ignorar seus próprios bugs; use instância separada."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Cuidado com `--system-prompt` vs `--append-system-prompt`! Substituir o system prompt inteiro com `--system-prompt` remove instruções padrão valiosas do Claude Code; para **adicionar** critérios de revisão de CI, prefira **`--append-system-prompt`**!",
                "rule": "⭐ Regra de Ouro 3.3: CI = `claude -p` + `--output-format json` + `--json-schema` + `--max-turns`/`--max-budget-usd` + `--append-system-prompt` + instância revisora independente!",
            },
        ],
    },

    # =========================================================================
    # DOMÍNIO 4: PROMPT ENGINEERING & STRUCTURED OUTPUT (20%)
    # =========================================================================
    "ccar_f_prompts": {
        "sectionBadge": "Domínio 4 · 20% da Prova · Engenharia de Prompts e Saída Estruturada",
        "hintAudioId": "hint_ccar_f_prompts",
        "lessons": [
            {
                "audioId": "ccar_f_d4_1",
                "tabLabel": "4.1 Critérios Explícitos & Few-Shot",
                "headline": "Critérios objetivos vs instruções vagas, contenção de falsos positivos e 2–4 exemplos few-shot cirúrgicos",
                "script": (
                    "Quando um revisor automático ou extrator baseado em Claude gera muitos falsos positivos, a reação instintiva "
                    "da maioria dos times é escrever `'seja conservador'` ou `'reporte apenas bugs de alta confiança'`. "
                    "Na CCAR-F, isso é um **antipadrão clássico**: instruções vagas não definem onde está a fronteira e raramente "
                    "melhoram a precisão!\n\n"
                    "O que realmente funciona em produção:\n"
                    "1. **Critérios explícitos e definições de severidade:** liste exatamente quais categorias reportar (ex.: "
                    "SQL injection, race conditions, null dereference), quais **ignorar** (estilo, renomeação cosmética) e o "
                    "critério concreto de cada nível de severidade.\n"
                    "2. **Desativar temporariamente categorias ruidosas:** se uma categoria específica (ex.: 'micro-otimizações "
                    "de performance') tem 70% de falso positivo e está destruindo a confiança dos devs no bot de PR, **desabilite "
                    "temporariamente essa categoria** para preservar a confiança no restante enquanto refina o prompt dela em paralelo!\n"
                    "3. **2 a 4 exemplos few-shot cirúrgicos:** em vez de escrever páginas de prosa abstrata ou colar 50 exemplos, "
                    "forneça **2–4 exemplos direcionados** mostrando casos limítrofes reais (um bug genuíno vs um padrão aceitável "
                    "que parece suspeito mas NÃO deve ser reportado)."
                ),
                "codeLang": "XML Prompt · Explicit Review Criteria + Targeted Few-Shot",
                "codeSnippet": (
                    "<review_criteria>\n"
                    "  <report>Apenas: (1) vazamento de credenciais, (2) SQL/command injection, (3) bugs de concorrência.</report>\n"
                    "  <skip>NÃO reporte formatação, nomes de variáveis ou micro-otimizações de loop.</skip>\n"
                    "</review_criteria>\n"
                    "<examples>\n"
                    "  <example type=\"false_positive_to_skip\">\n"
                    "    <code>const id = Number(req.params.id); db.query('SELECT * FROM orders WHERE id = $1', [id]);</code>\n"
                    "    <verdict>SKIP: query parametrizada ($1) já previne SQL injection.</verdict>\n"
                    "  </example>\n"
                    "  <example type=\"true_positive_to_report\">\n"
                    "    <code>db.query(`SELECT * FROM orders WHERE status = '${req.query.status}'`);</code>\n"
                    "    <verdict>REPORT (HIGH): interpolação direta de input do usuário em SQL.</verdict>\n"
                    "  </example>\n"
                    "</examples>"
                ),
                "realExample": (
                    "❌ ERRADO: Adicionar 'Por favor, seja muito conservador e só aponte problemas reais com 95% de certeza' e manter ligada uma categoria que gera 80% de ruído.\n"
                    "✅ CERTO: Definir critérios objetivos de incluir/excluir, desabilitar temporariamente a categoria barulhenta para recuperar confiança do time e incluir 2–4 exemplos few-shot cobrindo exatamente os casos limítrofes."
                ),
                "decisionTable": [
                    {"when": "Bot de code review tem muitos falsos positivos em critérios subjetivos", "pick": "Substituir 'seja conservador' por categorias explícitas, severidades concretas e exclusões", "avoid": "Pedir 'alta confiança' ou 'seja mais rigoroso' sem critérios"},
                    {"when": "Uma única categoria ruidosa faz devs ignorarem TODOS os comentários do bot", "pick": "Desabilitar temporariamente a categoria barulhenta enquanto ajusta seu prompt", "avoid": "Desligar todo o sistema de review ou ignorar o ruído"},
                    {"when": "Modelo confunde casos sutis entre bug real e padrão intencional do projeto", "pick": "2–4 exemplos few-shot direcionados mostrando fronteira entre reportar vs ignorar", "avoid": "Colar 50 exemplos genéricos ou 3 páginas de prosa vaga"},
                    {"when": "Aumentar auditabilidade do porquê Claude classificou um item", "pick": "Incluir campo detected_pattern / evidência no output estruturado", "avoid": "Retornar apenas um rótulo seco sem justificativa verificável"},
                ],
                "glossaryEn": [
                    {"en": "Explicit review criteria", "pt": "Critérios explícitos de revisão", "tip": "Definem exatamente o que reportar, o que pular e os critérios de severidade."},
                    {"en": "Targeted few-shot examples", "pt": "Exemplos few-shot direcionados", "tip": "2–4 exemplos de edge cases calibram fronteiras muito melhor que regras vagas."},
                    {"en": "False-positive suppression", "pt": "Contenção de falsos positivos", "tip": "Desativar categorias de baixa precisão protege a confiança dos desenvolvedores."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Sempre desconfie de opções que dizem `'instrua o modelo a ser mais conservador'` ou `'peça um score de confiança > 0.9 no prompt'`. Em ambos os casos, a resposta correta na CCAR-F usa **critérios concretos + 2–4 exemplos few-shot** (ou desabilita categorias com alta taxa de falso positivo)!",
                "rule": "⭐ Regra de Ouro 4.1: Nunca 'seja conservador' → use critérios explícitos + 2–4 few-shot cirúrgicos · Categoria barulhenta = desabilite temporariamente para salvar a confiança do time!",
            },
            {
                "audioId": "ccar_f_d4_2",
                "tabLabel": "4.2 JSON Schema, Nullable & Retry Loop",
                "headline": "tool_use + JSON Schema (sintaxe vs semântica), campos nullable contra alucinação e loops de validação-retry",
                "script": (
                    "Esta é uma das distinções mais cobradas em toda a certificação CCAR-F:\n\n"
                    "**`tool_use` com JSON Schema estrito elimina 100% dos erros de SINTAXE e conformidade de schema** (JSON malformado, "
                    "chaves ausentes, tipos errados), mas **NÃO elimina erros SEMÂNTICOS** (ex.: a soma dos itens não bater com o "
                    "total da fatura, um valor ser colocado no campo errado ou o modelo inventar um número para satisfazer um campo obrigatório)!\n\n"
                    "**Como projetar schemas que evitam alucinação:**\n"
                    "• Torne campos opcionais ou **nullable** (`\"type\": [\"string\", \"null\"]`) quando o documento fonte puder não "
                    "conter a informação — exigir strings não nulas força o modelo a fabricar dados!\n"
                    "• Em enums de classificação, inclua sempre **`\"unclear\"`** ou **`\"other\"`** acompanhado de um campo "
                    "**`other_detail`** (e `detected_pattern`) para que o modelo não force uma categoria errada.\n\n"
                    "**Loop de Validação-Retry com feedback específico:** após receber o JSON, rode validadores programáticos "
                    "(ex.: conferir se `sum(items) == total`). Se falhar, envie o documento original + o JSON anterior + a **mensagem "
                    "exata do erro de validação** para Claude corrigir!\n"
                    "• **QUANDO O RETRY NÃO FUNCIONA:** se a informação exigida simplesmente **NÃO EXISTE no documento fonte**, "
                    "fazer retries só desperdiça tokens e incentiva alucinação! Nesses casos, o schema precisa aceitar `null` e "
                    "sinalizar a ausência para revisão humana."
                ),
                "codeLang": "JSON + Python · Nullable Schema & Semantic Validation-Retry",
                "codeSnippet": (
                    "SCHEMA = {\n"
                    "    \"type\": \"object\",\n"
                    "    \"properties\": {\n"
                    "        \"po_number\": {\"type\": [\"string\", \"null\"]},  # Nullable evita fabricação!\n"
                    "        \"category\": {\"type\": \"string\", \"enum\": [\"software\", \"hardware\", \"other\", \"unclear\"]},\n"
                    "        \"other_detail\": {\"type\": [\"string\", \"null\"]},\n"
                    "        \"detected_pattern\": {\"type\": \"string\"},\n"
                    "        \"line_items_sum\": {\"type\": \"number\"}, \"stated_total\": {\"type\": \"number\"}\n"
                    "    },\n"
                    "    \"required\": [\"po_number\", \"category\", \"detected_pattern\", \"line_items_sum\", \"stated_total\"],\n"
                    "    \"additionalProperties\": False,\n"
                    "}\n"
                    "# Validação semântica pós-extração (schema válido NÃO garante aritmética correta!):\n"
                    "if abs(data[\"line_items_sum\"] - data[\"stated_total\"]) > 0.01:\n"
                    "    retry_with_feedback(doc, data, f\"Erro: soma ({data['line_items_sum']}) != total ({data['stated_total']}).\")"
                ),
                "realExample": (
                    "❌ ERRADO: Definir `po_number` como `{\"type\": \"string\"}` obrigatório sem aceitar `null`, e fazer 5 retries quando a fatura escaneada não tem número de pedido (forçando Claude a inventar `'PO-0001'`).\n"
                    "✅ CERTO: Aceitar `[\"string\", \"null\"]` e enum `'unclear'`/`'other'` + `other_detail`, e usar loop de validação-retry com erro específico SOMENTE para corrigir erros semânticos onde o dado existe na fonte."
                ),
                "decisionTable": [
                    {"when": "JSON sai sempre sintaticamente válido mas soma dos itens diverge do total", "pick": "Validador semântico pós-extração + loop de retry com erro específico", "avoid": "Achar que tornar o JSON Schema mais rígido resolve erros matemáticos"},
                    {"when": "Modelo inventa datas ou códigos ausentes em documentos incompletos", "pick": "Permitir campos nullable/opcionais e enums 'unclear' / 'other' + detail", "avoid": "Manter campos obrigatórios não-nulos e tentar mais retries"},
                    {"when": "Validação falha porque o dado pedido realmente não existe no PDF", "pick": "Não insistir em retry; aceitar null e rotear/sinalizar campo ausente", "avoid": "Loop de 5 retries pedindo 'procure com mais cuidado'"},
                    {"when": "Precisa auditar qual padrão disparou uma classificação estruturada", "pick": "Adicionar campo detected_pattern / evidência no schema da tool", "avoid": "Extrair apenas o rótulo booleano/enum sem rastreabilidade"},
                ],
                "glossaryEn": [
                    {"en": "Syntax vs semantic errors", "pt": "Erros sintáticos vs semânticos", "tip": "JSON Schema zera erros de sintaxe/tipo, mas NÃO impede contradições lógicas ou aritméticas."},
                    {"en": "Nullable fields", "pt": "Campos que aceitam null", "tip": "Permitem reportar ausência real de dados em vez de fabricar valores."},
                    {"en": "Validation-retry loop", "pt": "Ciclo de validação e reenvio", "tip": "Devolve o erro semântico exato para Claude corrigir quando o dado está na fonte."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Uma questão mostra um schema JSON estrito em `tool_use` e pergunta se ele impede que Claude coloque o endereço de entrega no campo de endereço de cobrança ou erre a soma de valores. **NÃO!** JSON Schema só garante estrutura/tipos — erros semânticos exigem validadores + retry com feedback!",
                "rule": "⭐ Regra de Ouro 4.2: JSON Schema = zera SINTAXE (não semântica!) · Evitar fabricação = campos `null` + `'unclear'`/`'other'` · Retry ajuda se o dado está na fonte; se não está, retry falha!",
            },
            {
                "audioId": "ccar_f_d4_3",
                "tabLabel": "4.3 Message Batches API & Multi-Pass",
                "headline": "Message Batches API (50% off, 24h, custom_id), revisão multi-instância e estratégia multi-pass em PRs grandes",
                "script": (
                    "A **Message Batches API** da Anthropic é uma peça-chave de arquitetura de custo/latência na CCAR-F:\n"
                    "• **Benefício:** **50% de desconto** em relação à API síncrona para cargas em lote assíncronas.\n"
                    "• **Janela de SLA:** processamento assíncrono em até **24 horas** (sem garantia de resposta em segundos).\n"
                    "• **Correlação:** cada item recebe um **`custom_id`** único para casar resultados com as entradas e, caso "
                    "alguns itens falhem, você inspeciona os erros e **reenvia APENAS os `custom_id` que falharam** (quebrando em "
                    "chunks se algum estourou limite de contexto) — sem reprocessar o lote inteiro!\n"
                    "• **Restrições críticas:** (1) **NÃO suporta multi-turn tool calling** dentro de uma única requisição de batch; "
                    "(2) **NUNCA use para gates bloqueantes de pre-merge em CI** ou chats interativos — use apenas para cargas "
                    "não-bloqueantes (geração noturna de testes, auditorias semanais, extração em massa).\n\n"
                    "**Revisão Multi-Instância & Multi-Pass para PRs grandes:**\n"
                    "• **Multi-instância independente:** use uma sessão separada para revisar código gerado por outra sessão "
                    "(evita viés de confirmação).\n"
                    "• **Multi-pass em PRs extensos (ex.: 30+ arquivos):** enviar um diff gigante de uma só vez dilui a atenção! "
                    "Faça **Pass 1 (por arquivo)** para análise profunda local e **Pass 2 (integração entre arquivos)** para "
                    "detectar quebras de contrato, interfaces incompatíveis e bugs de fluxo entre módulos."
                ),
                "codeLang": "Python · Anthropic Message Batches API (custom_id)",
                "codeSnippet": (
                    "batch = client.messages.batches.create(\n"
                    "    requests=[\n"
                    "        {\n"
                    "            \"custom_id\": f\"doc-{doc.id}\",  # Correlaciona entrada, saída e reenvio seletivo\n"
                    "            \"params\": {\n"
                    "                \"model\": \"claude-sonnet-4-6\",\n"
                    "                \"max_tokens\": 1024,\n"
                    "                \"messages\": [{\"role\": \"user\", \"content\": f\"Classifique: {doc.text}\"}],\n"
                    "            },\n"
                    "        }\n"
                    "        for doc in nightly_documents\n"
                    "    ]\n"
                    ")\n"
                    "# Após conclusão: filtrar resultados com result.type == 'errored' e reenviar APENAS esses custom_ids!"
                ),
                "realExample": (
                    "❌ ERRADO: Usar Message Batches API como check obrigatório bloqueante antes do merge de um PR (devs esperariam horas!) ou tentar rodar um agente com loop de 5 chamadas de ferramenta dentro de um único item do Batch.\n"
                    "✅ CERTO: Usar API síncrona para checks bloqueantes de PR (com multi-pass em PRs grandes) e Message Batches API (50% off, até 24h) para auditorias noturnas, geração de testes em massa e classificação offline."
                ),
                "decisionTable": [
                    {"when": "Auditoria noturna de 30.000 documentos ou geração de testes sem urgência imediata", "pick": "Message Batches API (50% de desconto, janela de até 24h, custom_id)", "avoid": "Loop síncrono pagando 100% do custo"},
                    {"when": "Check bloqueante de pre-merge no CI onde o dev espera feedback em < 2 min", "pick": "API síncrona / Claude Code -p (NUNCA Batches API)", "avoid": "Message Batches API (até 24h de latência)"},
                    {"when": "Agente precisa chamar ferramentas em múltiplos turnos para resolver cada item", "pick": "Loop agêntico síncrono (Batches não suporta multi-turn tool calling)", "avoid": "Empacotar loop multi-turn na Message Batches API"},
                    {"when": "PR gigante com 35 arquivos sofre perda de qualidade em revisão de passe único", "pick": "Multi-pass: Pass 1 por arquivo + Pass 2 integração cross-file em instância independente", "avoid": "Colar o diff inteiro de 35 arquivos num único prompt"},
                ],
                "glossaryEn": [
                    {"en": "Message Batches API", "pt": "API de lotes assíncronos", "tip": "50% de desconto, SLA de até 24h, usa custom_id; sem multi-turn tool calling."},
                    {"en": "custom_id", "pt": "Identificador de correlação", "tip": "Liga cada requisição de batch à resposta e permite reenviar só falhas."},
                    {"en": "Multi-pass review", "pt": "Revisão em múltiplos passes", "tip": "Pass 1 por arquivo (detalhe) + Pass 2 cross-file (contratos e integração)."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: A prova adora propor 'migre o check bloqueante de pre-merge do CI para a Message Batches API para economizar 50%'. É ARMADILHA! O Batches API pode levar até 24h — só use em fluxos **não bloqueantes** (noturnos/agendados), e lembre que ele **não suporta multi-turn tool calling**!",
                "rule": "⭐ Regra de Ouro 4.3: Batches API = 50% off + 24h + `custom_id` + NUNCA pre-merge bloqueante nem multi-turn tools · PR gigante = Multi-pass (per-file + integração)!",
            },
        ],
    },

    # =========================================================================
    # DOMÍNIO 5: CONTEXT MANAGEMENT & RELIABILITY (15%)
    # =========================================================================
    "ccar_f_contexto": {
        "sectionBadge": "Domínio 5 · 15% da Prova · Gestão de Contexto e Confiabilidade",
        "hintAudioId": "hint_ccar_f_contexto",
        "lessons": [
            {
                "audioId": "ccar_f_d5_1",
                "tabLabel": "5.1 Fatos Persistentes & Trimming",
                "headline": "Riscos da sumarização progressiva, bloco persistente de Case Facts, Lost-in-the-Middle e trimming de tools",
                "script": (
                    "Em sessões longas (atendimento multi-turno ou agentes de engenharia), a degradação do contexto acontece "
                    "silenciosamente. A CCAR-F testa quatro mecanismos essenciais para manter precisão alta:\n\n"
                    "1. **Risco da sumarização progressiva:** resumir repetidamente a conversa em prosa faz desaparecerem "
                    "silenciosamente valores exatos (números de pedido, valores monetários, datas de vencimento, restrições do cliente)!\n"
                    "2. **Bloco persistente de `'case facts'` (estado transacional):** extraia os fatos críticos imutáveis "
                    "(`order_id`, `amount_usd`, `purchase_date`, `policy_tier`) para um bloco estruturado **separado do histórico "
                    "resumido** e injete-o intacto em todas as rodadas!\n"
                    "3. **Mitigação de `'Lost in the Middle'`:** modelos dão mais atenção ao **início** e ao **fim** de contextos "
                    "extensos. Coloque instruções-chave, `<case_facts>` e resumos no topo ou no final com cabeçalhos claros — "
                    "nunca enterrados no meio de 20 documentos brutos!\n"
                    "4. **Trimming de saídas verbosas de ferramentas:** se `get_order` retorna um JSON de 45 campos cheios de "
                    "metadados internos de auditoria, **filtre/recorte o payload para os 5 campos relevantes ANTES de anexar o "
                    "`tool_result` ao histórico** — preservando tokens e relação sinal/ruído!"
                ),
                "codeLang": "Python · Tool Output Trimming + Persistent Case Facts",
                "codeSnippet": (
                    "def trim_order_output(raw_order: dict) -> dict:\n"
                    "    # Descarta 40 campos de auditoria interna antes de entrar no histórico do agente\n"
                    "    keep = (\"order_id\", \"status\", \"total_usd\", \"created_date\", \"return_eligible\")\n"
                    "    return {k: raw_order.get(k) for k in keep}\n\n"
                    "def build_system_with_case_facts(base_prompt: str, case_facts: dict) -> str:\n"
                    "    # Mantém valores exatos intactos no topo (fora da sumarização progressiva)\n"
                    "    return f\"{base_prompt}\\n\\n<case_facts>\\n{json.dumps(case_facts, indent=2)}\\n</case_facts>\""
                ),
                "realExample": (
                    "❌ ERRADO: Deixar `get_customer_history` despejar 15 KB de JSON bruto no histórico e rodar sumarização em prosa a cada 8 turnos — perdendo o valor exato de US$ 147,80 e o ID do pedido.\n"
                    "✅ CERTO: Recortar a saída da tool para os 5 campos necessários antes de anexar ao histórico e manter um bloco `<case_facts>` estruturado e persistente no início/fim do prompt."
                ),
                "decisionTable": [
                    {"when": "Conversa longa resumida perde datas, valores monetários e IDs de pedido", "pick": "Extrair bloco persistente estruturado de 'case facts' fora da sumarização", "avoid": "Resumir o resumo novamente em prosa livre"},
                    {"when": "Ferramenta MCP devolve 40 campos internos que incham o contexto", "pick": "Trimming / projeção para apenas os campos relevantes ANTES de anexar ao histórico", "avoid": "Anexar JSON bruto completo e aumentar a janela"},
                    {"when": "Instruções críticas enterradas no meio de 30 páginas são ignoradas pelo modelo", "pick": "Posicionar fatos/instruções no início ou fim com cabeçalhos explícitos (anti lost-in-the-middle)", "avoid": "Manter documentos brutos longos sem organização hierárquica"},
                    {"when": "Preservar contexto principal durante investigação verbosa", "pick": "Delegar exploração a subagente e receber apenas resumo estruturado", "avoid": "Carregar dezenas de logs brutos na conversa principal"},
                ],
                "glossaryEn": [
                    {"en": "Progressive summarization", "pt": "Sumarização progressiva", "tip": "Resumir em camadas degrada detalhes numéricos, datas e IDs exatos."},
                    {"en": "Case facts block", "pt": "Bloco persistente de fatos", "tip": "Estrutura fixa mantida intacta em cada turno fora do resumo narrativo."},
                    {"en": "Lost in the middle", "pt": "Perdido no meio do contexto", "tip": "Atenção do LLM cai no miolo de prompts extensos; ancore pontos críticos no topo/fim."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Quando o enunciado relata que após 25 turnos o agente esqueceu o valor exato da fatura após compactar o histórico, a solução NÃO é 'aumentar o limite de tokens do resumo' — é manter um **bloco persistente estruturado de `case facts`** imune à sumarização!",
                "rule": "⭐ Regra de Ouro 5.1: Fatos exatos = bloco persistente `case facts` · Saída verbosa de tool = trimming ANTES do histórico · Crítico = topo ou fim (nunca perdido no meio)!",
            },
            {
                "audioId": "ccar_f_d5_2",
                "tabLabel": "5.2 Escalonamento & Erros Multiagente",
                "headline": "Gatilhos confiáveis de escalonamento humano e propagação estruturada de erros em sistemas multiagente",
                "script": (
                    "Projetar quando um agente deve **escalonar para um humano** e como ele propaga falhas decide a confiabilidade "
                    "em produção:\n\n"
                    "**Gatilhos VÁLIDOS de escalonamento:**\n"
                    "• **Pedido explícito do cliente por atendimento humano** → escalone **IMEDIATAMENTE** (com handoff estruturado), "
                    "SEM insistir em tentar resolver mais uma vez antes!\n"
                    "• **Lacuna de política / exceção não coberta** (ex.: pedido de equiparação de preço de concorrente fora da "
                    "política documentada).\n"
                    "• **Incapacidade de avançar** após tentativas limitadas ou bloqueio por pré-requisito.\n\n"
                    "**Gatilhos INVÁLIDOS (pegadinha clássica da prova!):**\n"
                    "• **Score de sentimento do cliente:** um cliente irritado com uma redefinição de senha simples quer solução "
                    "rápida agora, não fila humana; já um cliente educado pode ter uma exceção complexa que exige humano!\n"
                    "• **Autoconfiança reportada pelo próprio LLM** (`'diga de 0 a 100 sua confiança'`): LLMs são descalibrados "
                    "e erram com altíssima confiança aparente!\n\n"
                    "**Propagação estruturada de erros em multiagentes:**\n"
                    "• Nunca esconda uma falha de acesso (HTTP 503, permissão 403, timeout) devolvendo `[]` como se fosse um "
                    "**resultado vazio válido** (zero registros existentes)!\n"
                    "• Nunca aborte todo o pipeline se apenas 1 de 4 subagentes falhar em uma fonte não-bloqueante: retorne "
                    "resultados parciais + lista explícita de **`coverage_gaps`** e metadados de erro estruturados para o coordenador."
                ),
                "codeLang": "JSON · Structured Multi-Agent Partial Result & Error Propagation",
                "codeSnippet": (
                    "{\n"
                    "  \"subagent\": \"regulatory_filings_researcher\",\n"
                    "  \"status\": \"partial_failure\",\n"
                    "  \"records_found\": [],\n"
                    "  \"error\": {\n"
                    "    \"errorCategory\": \"transient\",\n"
                    "    \"isRetryable\": true,\n"
                    "    \"detail\": \"SEC EDGAR endpoint retornou HTTP 503 após 2 tentativas locais.\"\n"
                    "  },\n"
                    "  \"coverage_gaps\": [\"Registros regulatórios 10-K/10-Q não puderam ser consultados; NÃO concluir ausência de riscos.\"]\n"
                    "}"
                ),
                "realExample": (
                    "❌ ERRADO: Programar escalonamento quando `sentiment < -0.5` ou `llm_self_confidence < 0.8`, ou fazer o subagente que sofreu timeout retornar `[]` levando o coordenador a escrever 'Nenhuma ação judicial encontrada'.\n"
                    "✅ CERTO: Escalonar imediatamente quando o usuário pedir humano ou houver lacuna de política, e propagar falhas de acesso separadas de resultados vazios válidos usando `status`, `errorCategory` e `coverage_gaps`."
                ),
                "decisionTable": [
                    {"when": "Cliente diz explicitamente 'quero falar com um atendente humano agora'", "pick": "Escalonar imediatamente com resumo estruturado de handoff", "avoid": "Tentar mais 2 passos de troubleshooting antes de transferir"},
                    {"when": "Definir critérios de escalonamento automático no agente de suporte", "pick": "Pedido humano explícito, lacunas de política e limite de tentativas sem progresso", "avoid": "Score de sentimento ou autoconfiança reportada pelo LLM"},
                    {"when": "1 de 4 subagentes de pesquisa sofre timeout/erro 503", "pick": "Propagar erro estruturado + resultados parciais + coverage_gaps explícitos", "avoid": "Retornar [] silencioso ou abortar toda a pesquisa dos outros 3"},
                    {"when": "Banco de dados respondeu 200 OK com 0 registros vs falhou com erro 503", "pick": "Distinguir explicitamente 'valid_empty' de 'access_failure'", "avoid": "Tratar ambos como lista vazia indiferenciada"},
                ],
                "glossaryEn": [
                    {"en": "Explicit human request", "pt": "Pedido explícito por humano", "tip": "Deve disparar escalonamento imediato — nunca force troubleshooting extra."},
                    {"en": "Access failure vs valid empty", "pt": "Falha de acesso vs vazio válido", "tip": "Timeout/403 significa 'não sabemos', nunca 'não existe registro'."},
                    {"en": "Coverage gaps", "pt": "Lacunas de cobertura", "tip": "Registro explícito do que não pôde ser verificado em uma resposta parcial."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Duas palavras-chave quase sempre indicam alternativas ERRADAS em questões de confiabilidade da CCAR-F: **'sentiment analysis score'** para escalonamento e **'ask Claude to output a confidence percentage'** sem calibração! Descarte ambas na hora!",
                "rule": "⭐ Regra de Ouro 5.2: Pedido por humano = escalone JÁ · NUNCA use sentimento ou autoconfiança bruta · Falha de acesso != vazio válido (reporte `coverage_gaps`)!",
            },
            {
                "audioId": "ccar_f_d5_3",
                "tabLabel": "5.3 Scratchpads, Sampling & Proveniência",
                "headline": "Scratchpads + /compact + Manifestos de Recovery, Amostragem Estratificada e Proveniência com Datas e Conflitos",
                "script": (
                    "Para workflows longos de engenharia ou pipelines de extração/pesquisa em escala, a CCAR-F cobra três pilares "
                    "de confiabilidade:\n\n"
                    "1. **Resiliência de sessões longas (Scratchpad + `/compact` + Crash Recovery Manifest):**\n"
                    "   • Externalize descobertas estruturadas e decisões em **arquivos scratchpad** no disco para sobreviverem a "
                    "compactações.\n"
                    "   • Use **`/compact`** após externalizar fatos críticos para liberar janela de contexto.\n"
                    "   • Mantenha um **manifesto JSON de crash recovery** listando tarefas concluídas, pendentes e caminhos de "
                    "saída — se um job multiagente cair na hora 4, ele retoma exatamente do último checkpoint em vez de recomeçar!\n\n"
                    "2. **Auditoria humana e calibração (Amostragem Estratificada + Calibração por Campo):**\n"
                    "   • 97% de acurácia agregada pode esconder 40% de acurácia em um tipo raro de documento (ex.: formulários "
                    "legados)! Use **amostragem aleatória estratificada por tipo de documento/categoria**.\n"
                    "   • Use **calibração de confiança por campo** baseada em conjunto de validação rotulado para rotear apenas "
                    "campos incertos ou críticos para revisão humana.\n\n"
                    "3. **Proveniência e síntese fiel (Claim-Source + Datas + Conflitos):**\n"
                    "   • Preserve **mapeamentos afirmação → fonte** (`claim`, `source_url`, `excerpt`, `published_date`) ao longo "
                    "de toda a síntese do coordenador.\n"
                    "   • Preserve **datas temporais** (ano fiscal, data de coleta) para não apresentar dado antigo como atual.\n"
                    "   • Quando duas fontes confiáveis trazem **estatísticas conflitantes**, **anote ambas lado a lado** explicando "
                    "diferenças de data ou metodologia — NUNCA tire a média arbitrariamente nem descarte uma em silêncio!"
                ),
                "codeLang": "JSON · Recovery Manifest & Claim-Source Provenance",
                "codeSnippet": (
                    "// crash_recovery_manifest.json\n"
                    "{\n"
                    "  \"run_id\": \"audit-2026-12-20\",\n"
                    "  \"completed\": [{\"module\": \"auth\", \"artifact\": \"scratch/auth_findings.json\"}],\n"
                    "  \"pending\": [\"billing\", \"webhooks\"]\n"
                    "}\n\n"
                    "// Proveniência preservada na síntese com conflito anotado:\n"
                    "{\n"
                    "  \"topic\": \"Adoção de IA corporativa em 2026\",\n"
                    "  \"conflicting_claims\": [\n"
                    "    {\"value\": \"68%\", \"source\": \"Relatório A (Q1 2026)\", \"scope\": \"empresas Fortune 500\"},\n"
                    "    {\"value\": \"41%\", \"source\": \"Pesquisa B (Q3 2026)\", \"scope\": \"PMEs globais\"}\n"
                    "  ],\n"
                    "  \"conflict_note\": \"Metodologias e populações diferentes; mantidos lado a lado sem média artificial.\"\n"
                    "}"
                ),
                "realExample": (
                    "❌ ERRADO: Confiar só na acurácia geral de 96% (escondendo falha em 1 tipo raro de formulário), ou ao encontrar duas fontes dizendo 68% e 41%, escrever 'cerca de 54,5%' sem citar datas nem metodologia.\n"
                    "✅ CERTO: Auditar com amostragem estratificada por tipo + calibração de confiança por campo, usar scratchpads + manifestos de recovery em runs longos, e preservar proveniência claim-source com datas e estatísticas conflitantes anotadas lado a lado."
                ),
                "decisionTable": [
                    {"when": "Pipeline multiagente longo pode sofrer crash no meio de 50 tarefas", "pick": "Scratchpad files + manifesto de crash recovery (completed/pending) + /compact", "avoid": "Manter tudo em memória e reiniciar as 50 tarefas do zero"},
                    {"when": "Acurácia geral é 97%, mas um subtipo raro de formulário pode estar falhando", "pick": "Amostragem aleatória estratificada por tipo de documento + calibração por campo", "avoid": "Amostragem simples aleatória ou olhar só a média global"},
                    {"when": "Duas fontes confiáveis reportam números conflitantes sobre a mesma métrica", "pick": "Anotar ambas lado a lado citando datas, fontes e diferenças metodológicas", "avoid": "Calcular média aritmética ou escolher uma silenciosamente"},
                    {"when": "Síntese de pesquisa precisa ser auditável contra alucinações", "pick": "Mapeamento estruturado claim → source (URL/doc, trecho, data temporal)", "avoid": "Lista solta de links no rodapé sem vínculo por afirmação"},
                ],
                "glossaryEn": [
                    {"en": "Stratified random sampling", "pt": "Amostragem aleatória estratificada", "tip": "Garante representatividade de todos os tipos/subgrupos de documentos na auditoria."},
                    {"en": "Claim-source provenance", "pt": "Proveniência afirmação-fonte", "tip": "Liga cada afirmação específica à fonte exata, trecho e data de publicação."},
                    {"en": "Crash recovery manifest", "pt": "Manifesto de recuperação", "tip": "Arquivo de checkpoint JSON que permite retomar runs interrompidos sem retrabalho."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se duas fontes confiáveis discordam (ex.: 68% vs 41%), a opção tentadora 'calcule a média ponderada ou escolha a mais recente descartando a outra' está ERRADA! A prática correta na CCAR-F é **apresentar ambos os números com suas fontes, datas e diferenças de escopo/metodologia**!",
                "rule": "⭐ Regra de Ouro 5.3: Run longo = Scratchpad + `/compact` + Manifesto · Auditoria = Amostragem Estratificada + Calibração por campo · Conflito de dados = Anote ambos com datas e metodologia!",
            },
        ],
    },
}
