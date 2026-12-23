"""Google Cloud Professional Machine Learning Engineer (PMLE) — June 2026 Exam Guide.

Contains:
  - 6 official June 2026 exam sections with real weights (~13 / ~16 / ~21 / ~20 / ~18 / ~13%)
  - 6 Age-of-Empires islands + 6 transparent boss roster entries
  - 18 super-didactic Portuguese lessons (3 per island) with:
      * 2026 Gemini Enterprise Agent Platform <-> Vertex AI naming translator
      * Practical SQL / Python / KFP v2 code snippets (codeSnippet + codeLang)
      * Errado vs. Certo engineering examples
      * Color-coded Exam Decision Tables
      * English Exam Keywords Glossary
      * Classic PMLE Exam Traps & Golden Rules
"""

from __future__ import annotations

OFFICIAL_SECTIONS = [
    {
        "sectionNumber": 1,
        "title": "Seção 1 · Arquitetura de IA Low-Code",
        "titleEn": "Architecting Low-Code AI Solutions",
        "weightPercent": 13,
        "weightLabel": "~13% da prova",
        "xpMultiplier": 1.15,
        "accentHex": "#38bdf8",
        "categoryIds": ["pmle_lowcode"],
        "summary": "BigQuery ML (SQL, TRANSFORM, ARIMA_PLUS, Remote Gemini), Agent Platform AutoML (incl. Edge/LiteRT), Document AI e Model Garden (Context Caching / Provisioned Throughput).",
        "focus": "BigQuery ML (SQL, TRANSFORM, fine-tuning Gemini), Agent Platform AutoML, Model Garden (Gemini/Imagen/Veo) e APIs pré-treinadas",
    },
    {
        "sectionNumber": 2,
        "title": "Seção 2 · Dados, Features & Colaboração",
        "titleEn": "Collaborating Within and Across Teams to Manage Data and Models",
        "weightPercent": 16,
        "weightLabel": "~16% da prova",
        "xpMultiplier": 1.2,
        "accentHex": "#a855f7",
        "categoryIds": ["pmle_dados"],
        "summary": "Dataflow (Batch+Streaming) vs. Dataproc Serverless, Cloud DLP (CryptoDeterministic), Data Leakage, Feature Store (Point-in-Time & Optimized), Workbench/Colab Enterprise, ML Metadata e LLM-as-a-judge.",
        "focus": "Dataflow vs. Dataproc/Spark vs. BigQuery, Feature Store, proteção de PII (Cloud DLP), Workbench/Colab Enterprise, Experiments, ML Metadata e LLM-as-a-judge",
    },
    {
        "sectionNumber": 3,
        "title": "Seção 3 · Escalando Protótipos para ML",
        "titleEn": "Scaling Prototypes into ML Models",
        "weightPercent": 21,
        "weightLabel": "~21% da prova (MAIOR PESO)",
        "xpMultiplier": 1.35,
        "accentHex": "#ec4899",
        "categoryIds": ["pmle_treino"],
        "summary": "Seleção de arquitetura (GBDT/DNN/LLM), tf.data AUTOTUNE, TFRecord shards, Custom Containers, GKE + Kueue, Vizier (Bayesian), PEFT/LoRA, debug de gradientes, Cloud TPUs, treino distribuído e Spot VMs.",
        "focus": "Seleção de arquitetura (ARIMA/XGBoost/DNN/LLM), custom training & containers, Kubeflow/GKE, Hyperparameter Tuning (Vizier), fine-tuning, CPU/GPU/TPU e treinamento distribuído",
    },
    {
        "sectionNumber": 4,
        "title": "Seção 4 · Serving & Escala de Modelos",
        "titleEn": "Serving and Scaling Models",
        "weightPercent": 20,
        "weightLabel": "~20% da prova (2º MAIOR PESO)",
        "xpMultiplier": 1.3,
        "accentHex": "#f59e0b",
        "categoryIds": ["pmle_serving"],
        "summary": "Batch vs. Online, Cloud Run (scale-to-zero), Custom Prediction Routines (CPR), vLLM/Triton, Model Registry Aliases, Canary/Shadow/A-B Sticky, Autoscaling, Private Service Connect, Quantização INT8 e Edge LiteRT.",
        "focus": "Agent Platform Inference (Batch vs. Online), Cloud Run/GKE, Custom Prediction Routines, Model Registry, Canary/A-B/Shadow rollouts, endpoints privados e otimização de inferência",
    },
    {
        "sectionNumber": 5,
        "title": "Seção 5 · Pipelines & Orquestração MLOps",
        "titleEn": "Automating and Orchestrating ML Pipelines",
        "weightPercent": 18,
        "weightLabel": "~18% da prova",
        "xpMultiplier": 1.25,
        "accentHex": "#10b981",
        "categoryIds": ["pmle_mlops"],
        "summary": "Agent Platform Pipelines (KFP v2/TFX), Managed Service for Apache Airflow, Ray on Agent Platform, TFDV/TFT, portão dsl.If por fatias, retreino event-driven e CI/CD/CT Nível 2 (Cloud Build + Artifact Registry).",
        "focus": "Agent Platform Pipelines (KFP v2/TFX), Managed Service for Apache Airflow (antigo Cloud Composer), Ray on Agent Platform, validação automática, retreinamento e CI/CD/CT com Cloud Build",
    },
    {
        "sectionNumber": 6,
        "title": "Seção 6 · Monitoramento & Segurança de IA",
        "titleEn": "Monitoring AI Solutions",
        "weightPercent": 12,
        "weightLabel": "~13% da prova",
        "xpMultiplier": 1.2,
        "accentHex": "#fb7185",
        "categoryIds": ["pmle_monitor"],
        "summary": "Model Armor (Prompt Injection, Jailbreak, PII/SDP, URLs maliciosas), VPC-SC, Least Privilege IAM + CMEK, Explainable AI (Sampled Shapley / IG / XRAI), Equidade, Model Cards e Skew vs. Data/Concept/Attribution Drift.",
        "focus": "Model Armor (prompt injection & PII exfiltration), Responsible AI & viés, Explainable AI (SHAP/IG/XRAI), Model Monitoring (Training-Serving Skew, Data/Concept/Attribution Drift)",
    },
]

TERRITORIES = [
    {
        "id": "pmle_lowcode",
        "num": 1,
        "name": "Forja do SQL & AutoML",
        "short": "S1 · Low-Code (13%)",
        "sectionNumber": 1,
        "col": "#38bdf8",
        "mx": 0.18,
        "my": 0.28,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
    },
    {
        "id": "pmle_dados",
        "num": 2,
        "name": "Laboratório de Feature Store",
        "short": "S2 · Dados (16%)",
        "sectionNumber": 2,
        "col": "#a855f7",
        "mx": 0.50,
        "my": 0.28,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
    },
    {
        "id": "pmle_treino",
        "num": 3,
        "name": "Núcleo de Tensores & TPU",
        "short": "S3 · Treino (21%)",
        "sectionNumber": 3,
        "col": "#ec4899",
        "mx": 0.82,
        "my": 0.26,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
    },
    {
        "id": "pmle_serving",
        "num": 4,
        "name": "Fortaleza de Serving & Escala",
        "short": "S4 · Serving (20%)",
        "sectionNumber": 4,
        "col": "#f59e0b",
        "mx": 0.18,
        "my": 0.72,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
    },
    {
        "id": "pmle_mlops",
        "num": 5,
        "name": "Cidadela de Pipelines MLOps",
        "short": "S5 · MLOps (18%)",
        "sectionNumber": 5,
        "col": "#10b981",
        "mx": 0.50,
        "my": 0.72,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
    },
    {
        "id": "pmle_monitor",
        "num": 6,
        "name": "Torre de Model Armor & Drift",
        "short": "S6 · Monitor (13%)",
        "sectionNumber": 6,
        "col": "#fb7185",
        "mx": 0.81,
        "my": 0.68,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
    },
]

BOSS_ROSTER = [
    {
        "bossKey": "boss_pmle_d1",
        "terr": "pmle_lowcode",
        "name": "Golem do SQL & AutoML",
        "role": "Guardião da Seção 1 · Low-Code AI (~13%)",
        "col": "#38bdf8",
        "sig": "fanfare",
        "relic": "Prisma do BigQuery ML & TRANSFORM",
        "move": "Over-engineering de Cluster Custom",
        "audioId": "pmle_d1_1",
        "audioTitle": "1.1 BigQuery ML & Cláusula TRANSFORM",
    },
    {
        "bossKey": "boss_pmle_d2",
        "terr": "pmle_dados",
        "name": "Quimera do Data Leakage",
        "role": "Guardiã da Seção 2 · Dados & Feature Store (~16%)",
        "col": "#a855f7",
        "sig": "shield",
        "relic": "Selo do Feature Store & Point-in-Time",
        "move": "Vazamento Temporal de Features",
        "audioId": "pmle_d2_1",
        "audioTitle": "2.1 Pré-processamento em Escala & PII",
    },
    {
        "bossKey": "boss_pmle_d3",
        "terr": "pmle_treino",
        "name": "Titã do Overfitting & TPU",
        "role": "Guardião da Seção 3 · Treino & Escala (~21%)",
        "col": "#ec4899",
        "sig": "lightning",
        "relic": "Coroa do Paralelismo & Vizier",
        "move": "Gargalo de I/O & Memória OOM",
        "audioId": "pmle_d3_1",
        "audioTitle": "3.1 Arquitetura, Containers & Custom Training",
    },
    {
        "bossKey": "boss_pmle_d4",
        "terr": "pmle_serving",
        "name": "Colosso da Latência",
        "role": "Guardião da Seção 4 · Serving & Escala (~20%)",
        "col": "#f59e0b",
        "sig": "horn",
        "relic": "Bússola do Canary & Model Registry",
        "move": "Tempestade de P99 & Cutover Cego",
        "audioId": "pmle_d4_1",
        "audioTitle": "4.1 Batch vs. Online & Containers de Serving",
    },
    {
        "bossKey": "boss_pmle_d5",
        "terr": "pmle_mlops",
        "name": "Hidra das Pipelines Quebradas",
        "role": "Guardiã da Seção 5 · MLOps & Pipelines (~18%)",
        "col": "#10b981",
        "sig": "chime",
        "relic": "Engrenagem KFP v2 & CI/CD/CT",
        "move": "Treino Manual Sem Linhagem",
        "audioId": "pmle_d5_1",
        "audioTitle": "5.1 Agent Platform Pipelines, Airflow & Ray",
    },
    {
        "bossKey": "boss_pmle_d6",
        "terr": "pmle_monitor",
        "name": "Espectro do Skew & Drift",
        "role": "Guardião da Seção 6 · Monitoramento & Armor (~13%)",
        "col": "#fb7185",
        "sig": "bell",
        "relic": "Égide do Model Armor & SHAP",
        "move": "Exfiltração & Drift Silencioso",
        "audioId": "pmle_d6_1",
        "audioTitle": "6.1 Segurança de LLMs & Model Armor",
    },
]

BRIEFINGS = {
    # =========================================================================
    # SECTION 1: ARCHITECTING LOW-CODE AI SOLUTIONS (~13%)
    # =========================================================================
    "pmle_lowcode": {
        "sectionBadge": "Seção 1 · ~13% da Prova · Low-Code AI (Jun/2026)",
        "hintAudioId": "hint_pmle_lowcode",
        "lessons": [
            {
                "audioId": "pmle_d1_1",
                "tabLabel": "1.1 BigQuery ML & TRANSFORM",
                "headline": "BigQuery ML: treinando modelos, séries temporais e Gemini direto em SQL sem mover dados",
                "script": (
                    "Regra de ouro da PMLE: se os dados estruturados JÁ estão no BigQuery, o time domina SQL e precisa de velocidade com baixa manutenção, "
                    "a primeira escolha é o BigQuery ML (BQML) — sem exportar dados nem gerenciar servidores.\n\n"
                    "Você precisa reconhecer os 4 modelos clássicos em SQL: `LOGISTIC_REG` / `BOOSTED_TREE_CLASSIFIER` (classificação/churn), "
                    "`LINEAR_REG` / `BOOSTED_TREE_REGRESSOR` (regressão), `ARIMA_PLUS` (previsão de séries temporais com feriados e anomalias) e `KMEANS` (segmentação), "
                    "além de `MATRIX_FACTORIZATION` (recomendação) e modelos remotos (`REMOTE WITH CONNECTION`) para chamar ou fazer supervised fine-tuning do Gemini direto do BigQuery!\n\n"
                    "O segredo que mais cai na prova: a cláusula `TRANSFORM(...)` embute o pré-processamento (`ML.STANDARD_SCALER`, `ML.BUCKETIZE`, `ML.FEATURE_CROSS`) "
                    "DENTRO do artefato do modelo. Quando você chama `ML.PREDICT`, o BigQuery reaplica automaticamente as mesmas médias e escalas do treino — eliminando o Training-Serving Skew!"
                ),
                "codeLang": "SQL · BigQuery ML",
                "codeSnippet": (
                    "CREATE OR REPLACE MODEL `analytics.churn_xgb`\n"
                    "TRANSFORM(\n"
                    "  ML.STANDARD_SCALER(monthly_spend) OVER() AS spend_z,\n"
                    "  ML.BUCKETIZE(tenure_months, [3, 12, 24]) AS tenure_bin,\n"
                    "  ML.FEATURE_CROSS(STRUCT(plan_tier, region)) AS plan_region,\n"
                    "  churned\n"
                    ")\n"
                    "OPTIONS(\n"
                    "  model_type = 'BOOSTED_TREE_CLASSIFIER',\n"
                    "  input_label_cols = ['churned'],\n"
                    "  auto_class_weights = TRUE\n"
                    ") AS SELECT * FROM `analytics.customers_train`;"
                ),
                "realExample": (
                    "❌ ERRADO: Criar uma view separada com AVG()/STDDEV() antes de rodar CREATE MODEL e outra query manual na inferência (causa Training-Serving Skew e quebra quando os dados mudam).\n"
                    "✅ CERTO: Colocar ML.STANDARD_SCALER e ML.BUCKETIZE dentro da cláusula TRANSFORM(...) do próprio CREATE MODEL, e registrar o modelo no Agent Platform Model Registry com `model_registry='vertex_ai'` se precisar de endpoint online!"
                ),
                "decisionTable": [
                    {"when": "Dados no BigQuery + time de SQL + protótipo rápido ou previsão ARIMA/churn", "pick": "BigQuery ML (CREATE MODEL + TRANSFORM)", "avoid": "Exportar CSV para treinar PyTorch custom"},
                    {"when": "Evitar Training-Serving Skew no BigQuery ML", "pick": "Cláusula TRANSFORM(...) no CREATE MODEL", "avoid": "Pré-processar manualmente em query separada antes do ML.PREDICT"},
                    {"when": "Classificação desbalanceada no BigQuery ML", "pick": "OPTIONS(auto_class_weights = TRUE) + avaliar PR-AUC/F1", "avoid": "Acurácia simples sem peso de classe"},
                    {"when": "Servir modelo BQML com baixa latência online (<50ms)", "pick": "Registrar no Model Registry e implantar em Agent Platform Endpoint", "avoid": "Chamar ML.PREDICT síncrono em cada clique do app"},
                ],
                "glossaryEn": [
                    {"en": "TRANSFORM clause", "pt": "Pré-processamento embutido", "tip": "Salva estatísticas do treino (média/desvio) dentro do modelo para reaplicar na inferência."},
                    {"en": "ARIMA_PLUS", "pt": "Séries temporais BQML", "tip": "Trata sazonalidade, feriados, tendências e outliers automaticamente em SQL."},
                    {"en": "ML.EVALUATE", "pt": "Avaliação em SQL", "tip": "Retorna ROC-AUC, precision, recall, F1, log_loss ou RMSE direto no BigQuery."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: O enunciado pergunta como servir um modelo treinado no BigQuery ML para um app mobile com latência < 100 ms. NÃO use `ML.PREDICT` em tempo real! Exporte ou registre o modelo BQML no Model Registry e sirva em um Online Endpoint (ou Cloud Run)!",
                "rule": "⭐ Regra de Ouro 1.1: Dados no BigQuery + SQL = BigQuery ML · Evitar skew no BQML = TRANSFORM() · Latência online baixa = Model Registry + Endpoint!",
            },
            {
                "audioId": "pmle_d1_2",
                "tabLabel": "1.2 AutoML & APIs Prontas",
                "headline": "A escada da simplicidade: APIs Pré-Treinadas → Agent Platform AutoML → Custom Training",
                "script": (
                    "Na PMLE (Guia Junho/2026), o Google testa obsessivamente se você escolhe a solução de MENOR esforço operacional que atende aos requisitos. "
                    "Lembre-se da tradução de nomes 2026: **Gemini Enterprise Agent Platform** é o novo guarda-chuva do antigo **Vertex AI** (então *Agent Platform AutoML* = antigo *Vertex AI AutoML*).\n\n"
                    "Siga a escada de decisão de 3 degraus:\n"
                    "• Degrau 1 — **APIs Pré-Treinadas** (zero treino, dados genéricos): Cloud Vision (OCR/objetos comuns), Document AI (faturas, formulários, contratos com layout), Natural Language AI (sentimento/entidades), Translation AI e Speech-to-Text.\n"
                    "• Degrau 2 — **Agent Platform AutoML** (seus rótulos customizados, sem escrever código de rede neural): quando as categorias são específicas do seu negócio (ex.: defeitos de peça industrial na imagem ou churn tabular com colunas complexas) e o orçamento/prazo pede baixo código.\n"
                    "• Degrau 3 — **Custom Training** (PyTorch/TensorFlow/XGBoost): SOMENTE quando precisa de função de perda customizada, arquitetura própria, controle fino de GPU/TPU ou compliance que impeça AutoML."
                ),
                "realExample": (
                    "❌ ERRADO: Treinar uma CNN customizada em PyTorch com GPUs para extrair campos de faturas e notas fiscais padronizadas.\n"
                    "✅ CERTO: Usar Document AI (processador especializado de Invoice/Form Parser) — zero dados rotulados, manutenção mínima e alta precisão imediata!"
                ),
                "decisionTable": [
                    {"when": "Extrair tabelas e campos de faturas/contratos/PDFs sem treinar modelo", "pick": "Document AI (pré-treinado ou custom processor)", "avoid": "Vision OCR genérico + regex frágil ou CNN custom"},
                    {"when": "Classificar defeitos específicos da fábrica em fotos com poucos engenheiros de ML", "pick": "Agent Platform AutoML Image Classification", "avoid": "Cloud Vision API padrão (só tem rótulos genéricos)"},
                    {"when": "Precisa de loss function customizada ou arquitetura multimodal inédita", "pick": "Agent Platform Custom Training (PyTorch/TF/JAX)", "avoid": "AutoML ou BigQuery ML"},
                    {"when": "Tabular em larga escala com busca neural/árvores gerenciada e pouco código", "pick": "Agent Platform AutoML Tabular / Tabular Workflows", "avoid": "Subir cluster GKE manual"},
                ],
                "glossaryEn": [
                    {"en": "Agent Platform AutoML", "pt": "Antigo Vertex AI AutoML", "tip": "Treina modelos de alta qualidade para tabular, imagem, texto e vídeo com zero código."},
                    {"en": "Pre-trained AI APIs", "pt": "APIs prontas (Vision, DocAI, NLP)", "tip": "Sempre ganham quando o domínio é genérico e o enunciado pede menor esforço/tempo."},
                    {"en": "Document AI", "pt": "Parser inteligente de PDFs", "tip": "Faturas, recibos, contratos e formulários com estrutura visual complexa."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: 'Precisamos detectar logos/objetos comuns em imagens rapidamente' → Cloud Vision API. 'Precisamos classificar 12 tipos exclusivos de rachadura nas nossas turbinas' → Agent Platform AutoML Image! Sempre cheque se os rótulos são genéricos ou específicos do negócio.",
                "rule": "⭐ Regra de Ouro 1.2: Rótulo genérico = API pronta · Rótulo específico + pouco código = AutoML · Loss/arquitetura custom = Custom Training!",
            },
            {
                "audioId": "pmle_d1_3",
                "tabLabel": "1.3 Model Garden & GenAI",
                "headline": "Model Garden (Gemini, Imagen, Veo, Gemma) e otimização de custo, latência e disponibilidade",
                "script": (
                    "O Guia PMLE de Junho/2026 dá peso forte para arquiteturas de **IA Generativa em produção** no **Model Garden** (dentro da Gemini Enterprise Agent Platform).\n\n"
                    "Saiba escolher o modelo e o modo de consumo:\n"
                    "• **Models-as-a-Service (MaaS / Serverless):** Gemini (texto/código/multimodal), Imagen (imagens), Veo (vídeo) e parceiros (Claude, Llama MaaS) — você paga por token, escala automaticamente e não gerencia GPUs.\n"
                    "• **Modelos de pesos abertos (Gemma, Llama, Mistral self-hosted):** implante em seu próprio endpoint GPU/TPU no Model Garden quando precisar de controle total de pesos, rede isolada ou fine-tuning profundo.\n\n"
                    "Otimização de aplicações Gemini que cai muito na prova:\n"
                    "• **Context Caching:** quando o mesmo manual/PDF/código gigante (dezenas de milhares de tokens) é enviado repetidamente em cada chamada → ativa Context Caching para cortar drasticamente custo e latência!\n"
                    "• **Provisioned Throughput:** quando precisa de latência previsível e cota garantida (sem erro 429) em picos críticos.\n"
                    "• **Batch Prediction para Gemini:** tarefas assíncronas em massa (classificar 500 mil tickets à noite) → 50% mais barato que chamadas online!"
                ),
                "realExample": (
                    "❌ ERRADO: Enviar um manual regulatório de 80.000 tokens em toda requisição online ao Gemini Flash, pagando 100% dos tokens de entrada a cada pergunta.\n"
                    "✅ CERTO: Habilitar Context Caching no Gemini para armazenar o prefixo do manual em cache (reduz custo e Time-to-First-Token) e usar Batch API para processamentos noturnos em massa."
                ),
                "decisionTable": [
                    {"when": "Mesmo documento gigante (50k+ tokens) enviado em centenas de prompts", "pick": "Gemini Context Caching", "avoid": "Reenviar texto cru ou fazer fine-tuning só para injetar fatos"},
                    {"when": "Processar 200 mil avaliações de clientes sem urgência de tempo real", "pick": "Gemini Batch Prediction (custo reduzido)", "avoid": "Loop online com Provisioned Throughput"},
                    {"when": "SLA rígido de baixa latência sem risco de throttling (HTTP 429)", "pick": "Provisioned Throughput + Gemini Flash", "avoid": "Pay-as-you-go padrão com modelo gigante"},
                    {"when": "Precisa de pesos abertos auditáveis e deploy em VPC isolada", "pick": "Gemma / Llama no Model Garden em endpoint dedicado", "avoid": "API pública externa"},
                ],
                "glossaryEn": [
                    {"en": "Model Garden", "pt": "Catálogo unificado de modelos", "tip": "Reúne modelos Google (Gemini, Imagen, Veo), abertos (Gemma, Llama) e parceiros."},
                    {"en": "Context Caching", "pt": "Cache de contexto longo", "tip": "Corta custo e latência quando o mesmo contexto grande se repete em várias chamadas."},
                    {"en": "Provisioned Throughput", "pt": "Capacidade reservada (GSU)", "tip": "Garante throughput dedicado e evita erros 429 em cargas críticas de produção."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Quando o cliente quer que o Gemini responda sobre 500 PDFs atualizados diariamente, NÃO escolha Supervised Fine-Tuning (SFT)! Fine-tuning ensina ESTILO/FORMATO; fatos atualizados exigem **RAG / Grounding** (Agent Search / Vector Search) ou **Context Caching**!",
                "rule": "⭐ Regra de Ouro 1.3: Fatos novos = RAG · Contexto repetido = Context Caching · Massa assíncrona = Batch · SLA garantido = Provisioned Throughput!",
            },
        ],
    },

    # =========================================================================
    # SECTION 2: COLLABORATING TO MANAGE DATA AND MODELS (~16%)
    # =========================================================================
    "pmle_dados": {
        "sectionBadge": "Seção 2 · ~16% da Prova · Dados, Feature Store & Colaboração",
        "hintAudioId": "hint_pmle_dados",
        "lessons": [
            {
                "audioId": "pmle_d2_1",
                "tabLabel": "2.1 Pré-proc., Escala & PII",
                "headline": "Escolhendo Dataflow, Dataproc ou BigQuery — e blindando PII e dados desbalanceados",
                "script": (
                    "Antes de treinar qualquer modelo, o engenheiro de ML precisa escolher a engine certa de pré-processamento e evitar dois erros fatais: "
                    "vazar dados sensíveis (PII) e vazar informação do futuro (Data Leakage).\n\n"
                    "• **BigQuery SQL:** transformações batch em dados tabulares que já estão no BigQuery (mais barato e simples).\n"
                    "• **Dataflow (Apache Beam):** transformações complexas em **streaming e batch unificados** (ex.: janelas temporais em tempo real com Pub/Sub, gravação de TFRecords no GCS, integração com `tf.Transform` / TFX) — 100% serverless.\n"
                    "• **Dataproc (Apache Spark):** SOMENTE quando o time já possui código Spark/Hadoop/PySpark pronto para migrar!\n\n"
                    "Proteção de PII: use **Cloud DLP (Sensitive Data Protection)** antes do treino — escolha **redação/mascaramento** se o campo não é útil, "
                    "ou **CryptoHash / Format-Preserving Encryption (tokenização determinística)** quando precisa manter joins entre tabelas (ex.: mesmo `customer_id` anônimo em compras e cliques) sem expor o CPF/e-mail real!"
                ),
                "realExample": (
                    "❌ ERRADO: Calcular a média e o desvio padrão de todo o dataset (treino + validação + teste juntos) antes de fazer o split — isso vaza estatísticas do futuro para o treino (Data Leakage) e infla falsamente a métrica!\n"
                    "✅ CERTO: Fazer o split primeiro (estratificado ou temporal em séries/eventos!) e ajustar (`fit`) scalers/imputadores APENAS no conjunto de treino."
                ),
                "decisionTable": [
                    {"when": "Pipeline unificado batch + streaming (Pub/Sub → features → TFRecords)", "pick": "Dataflow (Apache Beam) serverless", "avoid": "Subir cluster Dataproc do zero"},
                    {"when": "Migrar jobs PySpark / Spark MLlib já existentes on-premises", "pick": "Dataproc / Dataproc Serverless", "avoid": "Reescrever tudo em Beam sem necessidade"},
                    {"when": "Remover CPF/e-mail mas preservar a capacidade de fazer JOIN por usuário", "pick": "Sensitive Data Protection (Cloud DLP) com CryptoHash / FPE", "avoid": "Redação total (destrói a chave de join)"},
                    {"when": "Dataset de fraude com 0,1% de positivos (altamente desbalanceado)", "pick": "Class weights / focal loss / downsampling + recalibração + PR-AUC", "avoid": "Acurácia simples ou SMOTE aplicado ANTES do split"},
                ],
                "glossaryEn": [
                    {"en": "Data Leakage", "pt": "Vazamento de dados", "tip": "Info do conjunto de teste ou do futuro entra no treino (ex.: split aleatório em série temporal ou scaler fitado no dataset inteiro)."},
                    {"en": "Sensitive Data Protection", "pt": "Antigo Cloud DLP", "tip": "Detecta e desidentifica PII via redação, mascaramento, bucketing ou CryptoHash."},
                    {"en": "Downsampling + Calibration", "pt": "Subamostragem + recalibração", "tip": "Acelera treino em classes raras, mas exige recalibrar probabilidades no serving!"},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se você faz **downsampling** da classe majoritária (ex.: reduz negativos em 10x para treinar mais rápido), o modelo passa a prever probabilidades muito maiores que a taxa real! Na prova, a resposta certa sempre inclui **recalibrar as probabilidades previstas** (ou usar `class_weight` sem alterar a distribuição) se o negócio precisa da probabilidade real de risco!",
                "rule": "⭐ Regra de Ouro 2.1: Streaming+Batch = Dataflow · Legado Spark = Dataproc · Join sem PII = Cloud DLP CryptoHash · Split SEMPRE antes do fit!",
            },
            {
                "audioId": "pmle_d2_2",
                "tabLabel": "2.2 Feature Store & Notebooks",
                "headline": "Agent Platform Feature Store (BigQuery + Online Serving) e Workbench/Colab seguros",
                "script": (
                    "Quando múltiplas equipes de ML recalculam as mesmas features (ex.: 'gasto médio do cliente nos últimos 30 dias') cada uma do seu jeito, "
                    "nascem dois problemas: desperdício de engenharia e **Training-Serving Skew**.\n\n"
                    "O **Agent Platform Feature Store** (antigo *Vertex AI Feature Store*) resolve tudo em duas camadas:\n"
                    "• **Offline Store (baseado em BigQuery):** armazena o histórico de features e faz **Point-in-Time Lookups** — ao montar um dataset de treino de 6 meses atrás, ele busca o valor exato que a feature tinha NAQUELE momento (zero vazamento do futuro!).\n"
                    "• **Online Store (Bigtable ou Optimized Online Serving):** sincroniza os valores mais recentes para consultas em milissegundos (<10 ms) durante a inferência em produção!\n\n"
                    "Para prototipagem colaborativa:\n"
                    "• **Colab Enterprise:** notebooks serverless gerenciados integrados ao BigQuery e IAM corporativo (ótimo para times que querem zero gestão de VM).\n"
                    "• **Agent Platform Workbench (Instances):** VMs Jupyter dedicadas com GPUs customizáveis, containers próprios, desligamento automático por ociosidade (idle shutdown), sem IP externo e dentro de **VPC Service Controls** com chaves **CMEK**."
                ),
                "realExample": (
                    "❌ ERRADO: Consultar diretamente uma tabela no BigQuery durante cada chamada do endpoint de fraude em tempo real (latência de segundos e alto custo por consulta).\n"
                    "✅ CERTO: Registrar a tabela de features no Agent Platform Feature Store com Online Serving habilitado — o BigQuery alimenta o treino com point-in-time lookup e o Online Store entrega a feature em milissegundos no endpoint!"
                ),
                "decisionTable": [
                    {"when": "Compartilhar features entre equipes + baixa latência online + evitar leakage histórico", "pick": "Agent Platform Feature Store (Point-in-Time + Online Serving)", "avoid": "Consultar BigQuery direto na inferência online"},
                    {"when": "Notebooks corporativos sem gerenciar VMs, conectados ao BigQuery/IAM", "pick": "Colab Enterprise", "avoid": "Colab público gratuito (sem segurança empresarial)"},
                    {"when": "Notebooks com GPU dedicada, ambiente customizado e controle rígido de rede/VPC-SC", "pick": "Agent Platform Workbench (sem IP externo + idle shutdown)", "avoid": "VM Compute Engine manual com IP público"},
                ],
                "glossaryEn": [
                    {"en": "Point-in-Time Lookup", "pt": "Busca histórica exata no tempo", "tip": "Impede que valores futuros de uma feature contaminem linhas passadas do dataset de treino."},
                    {"en": "Agent Platform Workbench", "pt": "Antigo Vertex AI Workbench", "tip": "Ambiente Jupyter gerenciado com controle de rede privada, Service Account e auto-shutdown."},
                    {"en": "VPC Service Controls", "pt": "Perímetro anti-exfiltração", "tip": "Impede que dados/modelos saiam do perímetro corporativo mesmo com credenciais válidas."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Um cientista cria um notebook no Workbench que fica ligado 24/7 com GPU cara sem uso. Como cortar custo sem perder dados? Ative **Idle Shutdown** no Workbench (os arquivos ficam salvos no disco persistente / GCS / Git)! E nunca dê IP externo nem papel `Owner` à Service Account do notebook.",
                "rule": "⭐ Regra de Ouro 2.2: Reuso + online rápido + zero leakage temporal = Feature Store · Notebook sem VM = Colab Enterprise · Notebook com GPU/VPC-SC = Workbench!",
            },
            {
                "audioId": "pmle_d2_3",
                "tabLabel": "2.3 Experiments & Avaliação",
                "headline": "Rastreamento de experimentos (ML Metadata), métricas clássicas e LLM-as-a-judge",
                "script": (
                    "No dia a dia profissional, dezenas de execuções de treino precisam ser comparáveis e auditáveis. "
                    "Use **Agent Platform Experiments** para logar hiperparâmetros e métricas de cada run, **TensorBoard** para visualizar curvas de loss/embeddings, "
                    "e **Agent Platform ML Metadata** para rastrear toda a **linhagem (lineage)**: exatamente qual dataset, qual código e quais parâmetros geraram o modelo em produção.\n\n"
                    "Métricas que decidem questões na PMLE:\n"
                    "• **PR-AUC (Precision-Recall AUC):** SEMPRE preferida sobre ROC-AUC quando a classe positiva é muito rara (fraude, doença rara, falha crítica)!\n"
                    "• **Recall alto:** quando perder um positivo é catastrófico (câncer, fraude de alto valor) → reduza o limiar (*threshold*).\n"
                    "• **Precision alta:** quando um falso positivo irrita ou custa caro (bloquear cartão legítimo, filtro de spam) → aumente o threshold.\n"
                    "• **Avaliação de IA Generativa (Novo 2026!):** ROUGE/BLEU só medem sobreposição literal de palavras. Para avaliar qualidade, coerência, fidelidade ao contexto (*groundedness*) e segurança de LLMs em escala, use **Autoraters / LLM-as-a-judge** (Gen AI Evaluation Service) calibrados com avaliação humana!"
                ),
                "realExample": (
                    "❌ ERRADO: Avaliar um detector de fraude (0,2% positivos) usando Acurácia ou só ROC-AUC — um modelo que diz 'não fraude' para tudo tira 99,8% de acurácia!\n"
                    "✅ CERTO: Avaliar com PR-AUC e ajustar o threshold de classificação conforme o custo de Falso Negativo vs. Falso Positivo; para resumo com Gemini, usar LLM-as-a-judge com rubrica clara de groundedness."
                ),
                "decisionTable": [
                    {"when": "Classe positiva rara (fraude 0,5%): comparar modelos", "pick": "PR-AUC (Precision-Recall AUC)", "avoid": "Acurácia ou apenas ROC-AUC (mascara falsos positivos)"},
                    {"when": "Auditar qual dataset e commit geraram o modelo em produção", "pick": "Agent Platform ML Metadata + Experiments", "avoid": "Planilha manual ou nomes de arquivo no GCS"},
                    {"when": "Avaliar fidelidade, tom e segurança de respostas do Gemini em escala", "pick": "Gen AI Evaluation Service (LLM-as-a-judge / Autorater)", "avoid": "Apenas BLEU/ROUGE (ignoram semântica e alucinação)"},
                    {"when": "Regressão com outliers extremos que NÃO devem dominar o erro", "pick": "MAE (Mean Absolute Error) ou Huber Loss", "avoid": "RMSE (penaliza outliers ao quadrado)"},
                ],
                "glossaryEn": [
                    {"en": "PR-AUC", "pt": "Área sob Precisão-Revocação", "tip": "Métrica rainha para datasets muito desbalanceados."},
                    {"en": "LLM-as-a-judge", "pt": "Avaliação automática com LLM", "tip": "Autorater que pontua respostas generativas (groundedness, coerência, instrução) segundo rubrica."},
                    {"en": "ML Metadata / Lineage", "pt": "Linhagem de artefatos", "tip": "Conecta dataset → pipeline → parâmetros → modelo no Registry para auditoria."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se o enunciado diz 'precisamos comparar duas versões de prompt do Gemini quanto à fidelidade aos documentos de origem sem revisar 5.000 saídas manualmente', a resposta correta é **Gen AI Evaluation Service com métricas model-based (LLM-as-a-judge / groundedness)** — não BLEU/ROUGE!",
                "rule": "⭐ Regra de Ouro 2.3: Classe rara = PR-AUC · Outliers sem dominar = MAE · Qualidade de LLM = LLM-as-a-judge · Auditoria = ML Metadata!",
            },
        ],
    },

    # =========================================================================
    # SECTION 3: SCALING PROTOTYPES INTO ML MODELS (~21% — HIGHEST WEIGHT!)
    # =========================================================================
    "pmle_treino": {
        "sectionBadge": "Seção 3 · ~21% da Prova (MAIOR PESO!) · Treino & Escala",
        "hintAudioId": "hint_pmle_treino",
        "lessons": [
            {
                "audioId": "pmle_d3_1",
                "tabLabel": "3.1 Arquitetura & Custom Jobs",
                "headline": "Escolhendo a arquitetura, ingerindo dados rápidos e empacotando Custom Training",
                "script": (
                    "A Seção 3 é o **maior peso da PMLE (~21%)**! Ela testa como sair de um notebook local para um treinamento robusto em escala na nuvem.\n\n"
                    "• **Escolha do modelo:** dados tabulares estruturados com interpretabilidade → **XGBoost / LightGBM / Árvores** (quase sempre batem redes neurais pesadas em tabular com menos custo!); séries temporais → **ARIMA_PLUS / TFT**; imagens/áudio/texto complexo → **DNN / Transformers / Foundation Models**.\n"
                    "• **Ingestão de dados de alta vazão (anti-gargalo!):**\n"
                    "  - Nunca leia milhões de arquivos JPEG/CSV minúsculos um por um do Cloud Storage! Agrupe em **TFRecords** (ou **WebDataset / Parquet** em shards de ~100–200 MB) e use `tf.data` com `.interleave()`, `.cache()`, `.prefetch(tf.data.AUTOTUNE)`.\n"
                    "  - Para ler direto do BigQuery em TensorFlow/PyTorch de alta velocidade, use a **BigQuery Storage Read API** (streams paralelos em gRPC, ordens de grandeza mais rápida que exportar CSV).\n"
                    "• **Containers no Agent Platform Custom Training:** prefira **Prebuilt Containers** (TF/PyTorch/XGBoost/Scikit-learn já mantidos pelo Google) com seu pacote Python; só crie **Custom Container** (Docker no Artifact Registry) quando precisar de bibliotecas de sistema (C++/CUDA específicas) ou frameworks não suportados."
                ),
                "codeLang": "PYTHON · tf.data Otimizado (Anti-Gargalo de GPU)",
                "codeSnippet": (
                    "files = tf.data.Dataset.list_files('gs://ml-bucket/train/*.tfrecord')\n"
                    "ds = (\n"
                    "    files.interleave(tf.data.TFRecordDataset, num_parallel_calls=tf.data.AUTOTUNE)\n"
                    "         .map(parse_example, num_parallel_calls=tf.data.AUTOTUNE)\n"
                    "         .shuffle(10_000)\n"
                    "         .batch(256)\n"
                    "         .prefetch(tf.data.AUTOTUNE)  # sobrepõe CPU e GPU!\n"
                    ")"
                ),
                "realExample": (
                    "❌ ERRADO: A GPU fica com 15% de utilização enquanto o script lê 500.000 imagens soltas de um bucket GCS em outra região; o time decide comprar GPUs maiores.\n"
                    "✅ CERTO: Mover os dados para a MESMA região do job, empacotar em TFRecords (100–200 MB/shard) e usar `tf.data` com `interleave` + `prefetch(AUTOTUNE)` — o gargalo era I/O, não falta de GPU!"
                ),
                "decisionTable": [
                    {"when": "GPU subutilizada (<30%) durante treino com milhões de arquivos pequenos", "pick": "TFRecords / WebDataset na mesma região + tf.data prefetch/interleave", "avoid": "Comprar GPU maior (não resolve gargalo de I/O)"},
                    {"when": "Ler milhões de linhas do BigQuery direto para PyTorch/TF", "pick": "BigQuery Storage Read API", "avoid": "Exportar CSV único ou SELECT paginado"},
                    {"when": "Treino PyTorch padrão com poucas libs Python extras", "pick": "Prebuilt Container + Python package no Agent Platform", "avoid": "Manter Dockerfile customizado sem necessidade"},
                    {"when": "Dependências C++ customizadas ou framework exótico", "pick": "Custom Container no Artifact Registry", "avoid": "Instalar via pip dentro do notebook"},
                ],
                "glossaryEn": [
                    {"en": "TFRecords / Sharding", "pt": "Arquivos binários em blocos", "tip": "Leitura sequencial de alta velocidade (~100–200 MB por arquivo) para saturar GPUs/TPUs."},
                    {"en": "BigQuery Storage Read API", "pt": "Leitura paralela gRPC do BQ", "tip": "Alimenta jobs de ML direto do BigQuery em múltiplos streams paralelos."},
                    {"en": "Prebuilt vs Custom Container", "pt": "Imagem pronta vs Docker próprio", "tip": "Prebuilt reduz manutenção; Custom só quando precisa de runtime/dependências especiais."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Sempre verifique a **região** do bucket Cloud Storage! Ler dados de um bucket `us-east1` ou multi-regional para um job em `us-central1` causa latência, lentidão de treino e cobrança de egresso de rede. Sempre coloque o bucket **regional na mesma região** do job de treino!",
                "rule": "⭐ Regra de Ouro 3.1: GPU ociosa = gargalo de I/O (TFRecords + mesma região + prefetch) · Tabular = XGBoost/Árvores · Prebuilt antes de Custom Container!",
            },
            {
                "audioId": "pmle_d3_2",
                "tabLabel": "3.2 Tuning, Fine-Tuning & Debug",
                "headline": "Vizier (Hyperparameter Tuning), Fine-Tuning (PEFT/LoRA) e diagnóstico de falhas de treino",
                "script": (
                    "Três temas de ouro que aparecem em quase toda prova PMLE:\n\n"
                    "1. **Hyperparameter Tuning (Agent Platform Vizier):** em vez de Grid Search (caro demais), use **Bayesian Optimization** (padrão do Vizier), "
                    "que aprende com os trials anteriores para focar nas regiões promissoras, combinada com **Early Stopping** para encerrar trials ruins cedo.\n\n"
                    "2. **Fine-Tuning de Foundation Models (Gemini/Gemma/Llama):**\n"
                    "   • Comece por Prompting + Few-Shot; para fatos novos use **RAG**.\n"
                    "   • Use **Supervised Fine-Tuning com PEFT / LoRA (Adapter Tuning)** quando precisa ensinar um estilo consistente, formato JSON complexo ou vocabulário de domínio com centenas/milhares de exemplos — atualiza só uma fração dos pesos, muito mais barato e rápido que Full Fine-Tuning!\n\n"
                    "3. **Troubleshooting de Treinamento:**\n"
                    "   • **Overfitting** (loss de treino cai, loss de validação sobe): adicione regularização (L1/L2, Dropout), Early Stopping, Data Augmentation ou mais dados.\n"
                    "   • **CUDA Out-of-Memory (OOM):** reduza o `batch_size`, ative **Mixed Precision (`bf16`/`fp16`)** ou **Gradient Accumulation** / **Gradient Checkpointing**.\n"
                    "   • **Loss vira `NaN` / Exploding Gradients:** reduza a *learning rate*, aplique **Gradient Clipping** e cheque valores nulos/infinitos nos dados."
                ),
                "realExample": (
                    "❌ ERRADO: Seu job de treino com PyTorch falha com `CUDA Out of Memory` e você imediatamente dobra a learning rate ou troca para CPU.\n"
                    "✅ CERTO: Ativar Mixed Precision (`bfloat16`/`fp16`), reduzir o `batch_size` usando Gradient Accumulation para manter o batch efetivo, ou ativar Gradient Checkpointing!"
                ),
                "decisionTable": [
                    {"when": "Otimizar 6 hiperparâmetros continuamente com menor custo de compute", "pick": "Agent Platform Hyperparameter Tuning (Bayesian / Vizier)", "avoid": "Grid Search exaustivo"},
                    {"when": "Treino perfeito (98%) mas validação ruim (64%) — Overfitting", "pick": "Dropout, L2 regularization, Early Stopping, mais dados / augmentation", "avoid": "Aumentar camadas ou treinar por mais épocas"},
                    {"when": "Erro CUDA Out-of-Memory (OOM) em GPU", "pick": "Mixed Precision (bf16/fp16) + reduzir batch size + Gradient Accumulation", "avoid": "Aumentar batch size ou trocar para CSV"},
                    {"when": "Adaptar Gemini/Gemma a formato jurídico rígido com menor custo", "pick": "Parameter-Efficient Fine-Tuning (LoRA / Adapter SFT)", "avoid": "Pre-training do zero ou Full Fine-Tuning sem necessidade"},
                ],
                "glossaryEn": [
                    {"en": "PEFT / LoRA", "pt": "Fine-tuning eficiente por adaptadores", "tip": "Congela o modelo base e treina matrizes pequenas — muito menos GPU e risco de esquecimento."},
                    {"en": "Mixed Precision (bf16/fp16)", "pt": "Precisão mista de 16 bits", "tip": "Corta uso de VRAM quase pela metade e acelera GPUs/TPUs modernas."},
                    {"en": "Gradient Clipping", "pt": "Corte de gradiente", "tip": "Impede exploding gradients e loss NaN em redes profundas / RNNs."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se a questão diz 'o modelo tem erro ALTO tanto no treino quanto na validação', isso NÃO é overfitting — é **UNDERFITTING (alto viés)**! A solução é o oposto: **aumentar a capacidade do modelo**, adicionar features mais ricas, reduzir regularização ou treinar mais tempo.",
                "rule": "⭐ Regra de Ouro 3.2: Erro treino baixo + val alto = Overfitting (regularizar) · Ambos altos = Underfitting (mais capacidade) · OOM = bf16 + batch menor!",
            },
            {
                "audioId": "pmle_d3_3",
                "tabLabel": "3.3 CPU/GPU/TPU & Distribuído",
                "headline": "Escolhendo CPU, GPU ou TPU — e Data Parallelism vs. Model Parallelism",
                "script": (
                    "Aceleradores e treinamento distribuído são marca registrada da PMLE:\n\n"
                    "• **CPU:** modelos leves, árvores (XGBoost pequeno/médio), protótipos rápidos e modelos que não paralelizam bem em matrizes.\n"
                    "• **GPU (L4, A100, H100):** escolha versátil padrão para Deep Learning (PyTorch/TF), datasets médios/grandes, modelos com operações customizadas ou batch sizes menores.\n"
                    "• **TPU (v5e / v5p):** imbatível em custo-benefício para **modelos enormes com multiplicação matricial massiva**, **batches grandes**, treinamento de LLMs/Transformers longos (semanas) em TensorFlow/JAX/PyTorch XLA — desde que sem muitas operações customizadas só de CPU.\n\n"
                    "Treinamento Distribuído:\n"
                    "• **Data Parallelism (mais comum):** o modelo INTEIRO cabe em 1 GPU, mas o dataset é gigante. Cada GPU recebe uma cópia do modelo e processa fatias diferentes do batch! No TF: `MirroredStrategy` (1 máquina, várias GPUs) ou `MultiWorkerMirroredStrategy` (várias máquinas). Use **Reduction Server** no Agent Platform para acelerar o *AllReduce* entre múltiplos nós!\n"
                    "• **Model Parallelism (FSDP / Tensor / Pipeline Parallelism):** o modelo é GRANDE DEMAIS para caber na VRAM de uma única GPU/TPU — então os pesos/camadas são fatiados entre vários aceleradores!\n"
                    "• **Redução de custo:** use **Spot VMs** (preemptíveis, até 60–90% mais baratas) SEMPRE combinadas com **Checkpointing frequente no Cloud Storage**!"
                ),
                "codeLang": "PYTHON · TensorFlow Distributed Strategy",
                "codeSnippet": (
                    "# 1 máquina, múltiplas GPUs -> MirroredStrategy (Data Parallelism)\n"
                    "# Várias máquinas (workers)   -> MultiWorkerMirroredStrategy\n"
                    "strategy = tf.distribute.MultiWorkerMirroredStrategy()\n"
                    "with strategy.scope():\n"
                    "    model = build_model()\n"
                    "    model.compile(optimizer='adam', loss='binary_crossentropy')\n"
                    "# Checkpointing no GCS garante retomada automática com Spot VMs!\n"
                    "cb = tf.keras.callbacks.BackupAndRestore(backup_dir='gs://ml-ckpt/run1')"
                ),
                "realExample": (
                    "❌ ERRADO: Um LLM de 70 bilhões de parâmetros não cabe em uma única GPU de 80 GB e o time tenta usar `MirroredStrategy` (Data Parallelism) replicando o modelo inteiro em cada GPU.\n"
                    "✅ CERTO: Usar **Model Parallelism / FSDP (Fully Sharded Data Parallel)** para dividir os pesos do modelo entre múltiplas GPUs/TPUs!"
                ),
                "decisionTable": [
                    {"when": "Modelo cabe em 1 GPU, mas dataset gigante demora dias (1 máquina, 4 GPUs)", "pick": "Data Parallelism (`MirroredStrategy` / PyTorch DDP)", "avoid": "Model Parallelism desnecessário"},
                    {"when": "Modelo cabe em 1 GPU, escalar em várias máquinas reduzindo gargalo de rede", "pick": "MultiWorkerMirroredStrategy + Reduction Server", "avoid": "ParameterServer sem necessidade em redes densas"},
                    {"when": "Modelo (ex.: LLM 70B) NÃO cabe na memória de uma única GPU", "pick": "Model Parallelism / FSDP / DeepSpeed ZeRO", "avoid": "MirroredStrategy puro (continua dando OOM)"},
                    {"when": "Cortar custo de treino longo em 70% tolerando interrupções", "pick": "Spot VMs + Checkpointing frequente no Cloud Storage", "avoid": "VMs on-demand sem checkpoint"},
                ],
                "glossaryEn": [
                    {"en": "Data Parallelism", "pt": "Paralelismo de Dados", "tip": "Cópia do modelo em cada GPU; cada uma processa um mini-batch diferente."},
                    {"en": "Model Parallelism / FSDP", "pt": "Paralelismo de Modelo", "tip": "Fatia camadas/pesos entre GPUs quando o modelo excede a VRAM de 1 acelerador."},
                    {"en": "Reduction Server", "pt": "Servidor de agregação AllReduce", "tip": "Otimização do Agent Platform que reduz tráfego de rede no treino multi-worker."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se o enunciado mencionar **Spot VMs / Preemptible VMs** para economizar no treino, a resposta correta SEMPRE inclui **salvar checkpoints periodicamente no Cloud Storage** (ou `BackupAndRestore`), senão uma preempção joga horas de treino no lixo!",
                "rule": "⭐ Regra de Ouro 3.3: Cabe em 1 GPU = Data Parallelism · Não cabe = Model Parallelism/FSDP · Matriz gigante/batches grandes = TPU · Economia = Spot VMs + Checkpoint GCS!",
            },
        ],
    },

    # =========================================================================
    # SECTION 4: SERVING AND SCALING MODELS (~20% — 2nd HIGHEST WEIGHT!)
    # =========================================================================
    "pmle_serving": {
        "sectionBadge": "Seção 4 · ~20% da Prova (2º MAIOR PESO!) · Serving & Escala",
        "hintAudioId": "hint_pmle_serving",
        "lessons": [
            {
                "audioId": "pmle_d4_1",
                "tabLabel": "4.1 Batch vs Online & CPR",
                "headline": "Inferência Batch vs. Online, Cloud Run/GKE e Custom Prediction Routines (CPR)",
                "script": (
                    "A Seção 4 responde por **~20% da prova**! A primeira decisão é SEMPRE: **Batch** ou **Online**?\n\n"
                    "• **Batch Prediction (assíncrono):** quando você pontua milhões de clientes uma vez por noite/semana (ex.: campanha de marketing, risco de crédito noturno). Você NÃO paga por máquinas ociosas 24/7 — o job sobe, lê do BigQuery/Cloud Storage, grava resultados e desliga!\n"
                    "• **Online Prediction (Agent Platform Endpoints):** quando o app exige resposta em milissegundos (fraude no checkout, recomendação ao vivo). Suporta autoscaling, GPUs, traffic splitting e Model Monitoring nativo.\n"
                    "• **Alternativas que caem na prova:**\n"
                    "  - **Cloud Run:** modelos leves em CPU/L4 GPU com **scale-to-zero** (tráfego esporádico onde pagar 1 réplica mínima no Endpoint sairia caro!).\n"
                    "  - **GKE:** quando já existe malha Kubernetes complexa, GPUs multi-tenant customizadas ou requisitos avançados de rede/sidecars.\n"
                    "• **Pré e Pós-processamento na inferência:** use **Custom Prediction Routines (CPR)** no Agent Platform para adicionar lógica Python (ex.: enriquecer com Feature Store, aplicar regra de negócio na saída) sem precisar escrever um servidor HTTP completo do zero!"
                ),
                "realExample": (
                    "❌ ERRADO: Manter um Endpoint Online com 4 GPUs ligadas 24h por dia para gerar recomendações de e-mail enviadas uma vez por semana.\n"
                    "✅ CERTO: Usar Agent Platform Batch Prediction (lendo do BigQuery ou Avro/JSONL no GCS) — custo apenas pelo tempo real do job!"
                ),
                "decisionTable": [
                    {"when": "Pontuar 10 milhões de registros 1x por dia, sem necessidade de tempo real", "pick": "Agent Platform Batch Prediction (ou BQML ML.PREDICT)", "avoid": "Online Endpoint ligado 24/7"},
                    {"when": "Latência < 50 ms em produção com monitoramento e traffic splitting", "pick": "Agent Platform Online Endpoint", "avoid": "Batch Prediction ou BigQuery ML.PREDICT"},
                    {"when": "Tráfego intermitente / esporádico que precisa escalar a ZERO para economizar", "pick": "Cloud Run (scale-to-zero)", "avoid": "Endpoint dedicado com min_replicas=1"},
                    {"when": "Precisa de pré/pós-processamento Python customizado no Endpoint", "pick": "Custom Prediction Routine (CPR) ou Custom Container", "avoid": "Duplicar pré-processamento no app cliente"},
                ],
                "glossaryEn": [
                    {"en": "Agent Platform Inference", "pt": "Antigo Vertex AI Prediction", "tip": "Engloba Online Endpoints (baixa latência) e Batch Prediction Jobs (alto volume assíncrono)."},
                    {"en": "Custom Prediction Routine (CPR)", "pt": "Rotina customizada de inferência", "tip": "Embute pré/pós-processamento Python no container gerenciado sem montar servidor HTTP manual."},
                    {"en": "Scale-to-zero", "pt": "Escalar até zero réplicas", "tip": "Marca registrada do Cloud Run para tráfego esporádico de baixo custo."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se o aplicativo precisa receber o JSON cru do cliente, normalizar campos e formatar a resposta no próprio servidor sem manter Flask/FastAPI do zero, a resposta certa é **Custom Prediction Routine (CPR)** no Agent Platform — e NÃO pedir ao time de frontend para duplicar o pré-processamento!",
                "rule": "⭐ Regra de Ouro 4.1: Assíncrono em massa = Batch · Tempo real gerenciado = Online Endpoint · Tráfego raro/zero custo ocioso = Cloud Run · Pré/pós-proc. simples = CPR!",
            },
            {
                "audioId": "pmle_d4_2",
                "tabLabel": "4.2 Model Registry & Rollouts",
                "headline": "Model Registry, Traffic Splitting, Canary, A/B Testing e Shadow Deployment",
                "script": (
                    "Nunca substitua 100% do tráfego de produção de uma vez por um modelo novo! A PMLE testa os 4 padrões seguros de rollout usando o **Agent Platform Model Registry** + **Endpoints**:\n\n"
                    "• **Model Registry:** repositório central onde ficam versões de modelos (Custom, AutoML e até BigQuery ML!), com **aliases** (`default`, `champion`, `challenger`, `prod`) para promover ou reverter versões sem mudar o código do app.\n"
                    "• **Canary Deployment (`traffic_split`):** envia **5% ou 10%** do tráfego real para a versão `v2` e **90%** para `v1` no MESMO Endpoint; se latência e métricas ficarem saudáveis, sobe gradualmente até 100%. Se degradar, rollback instantâneo para 100% `v1`!\n"
                    "• **A/B Testing:** divide o tráfego (ex.: 50/50 ou por segmento) para medir impacto de **negócio** (taxa de conversão, receita) com significância estatística.\n"
                    "• **Shadow Deployment (Dark Launch):** copia requisições de produção para o modelo novo **em paralelo**, registra as predições e a latência, mas **retorna ao usuário apenas a resposta do modelo antigo** — risco ZERO para o usuário final!"
                ),
                "codeLang": "PYTHON · Canary Rollout com Traffic Split (Agent Platform)",
                "codeSnippet": (
                    "endpoint.deploy(\n"
                    "    model=model_v2,\n"
                    "    deployed_model_display_name='fraud-v2-canary',\n"
                    "    machine_type='n1-standard-4',\n"
                    "    min_replica_count=2,\n"
                    "    max_replica_count=10,\n"
                    "    traffic_percentage=10,  # 10% v2 (canary), 90% v1 (champion)\n"
                    ")"
                ),
                "realExample": (
                    "❌ ERRADO: Fazer `undeploy` da v1 e implantar v2 com 100% do tráfego direto em horário de pico.\n"
                    "✅ CERTO: Registrar v2 no Model Registry e fazer Shadow Deployment (se zero impacto ao usuário for obrigatório) ou Canary Rollout com 5%–10% de `traffic_split` monitorando latência e erros!"
                ),
                "decisionTable": [
                    {"when": "Validar latência e saídas de v2 em tráfego real com ZERO impacto ao usuário", "pick": "Shadow Deployment (Dark Launch)", "avoid": "Canary ou A/B (usuários recebem respostas de v2)"},
                    {"when": "Liberar v2 gradualmente (10% → 50% → 100%) com rollback instantâneo", "pick": "Canary Deployment via Endpoint Traffic Splitting", "avoid": "Cutover 100% direto ou criar novo endpoint"},
                    {"when": "Comparar receita/conversão entre dois modelos com usuários reais", "pick": "A/B Testing com split de tráfego e métricas de negócio", "avoid": "Apenas avaliação offline"},
                    {"when": "Centralizar versões de modelos BQML, AutoML e PyTorch com aliases", "pick": "Agent Platform Model Registry", "avoid": "Pastas soltas v1_final_ok no Cloud Storage"},
                ],
                "glossaryEn": [
                    {"en": "Traffic Splitting", "pt": "Divisão de tráfego no Endpoint", "tip": "Distribui % das requisições entre múltiplas versões implantadas no mesmo Endpoint."},
                    {"en": "Shadow Deployment", "pt": "Implantação sombra", "tip": "Roda v2 em paralelo só para log/análise sem devolver a saída de v2 ao cliente."},
                    {"en": "Champion / Challenger", "pt": "Campeão vs Desafiante", "tip": "Aliases no Model Registry para comparar o modelo atual contra o candidato."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Leia com atenção a frase-chave: se disser **'sem afetar os usuários finais'** (*without impacting end users*), a resposta é **Shadow Deployment**! Se disser **'expor primeiro uma pequena fração (ex.: 5%) dos usuários'** → **Canary Deployment**!",
                "rule": "⭐ Regra de Ouro 4.2: Zero impacto no usuário = Shadow · Exposição gradual = Canary (traffic_split) · Impacto de negócio = A/B · Versões = Model Registry!",
            },
            {
                "audioId": "pmle_d4_3",
                "tabLabel": "4.3 Escala, Rede & Otimização",
                "headline": "Autoscaling, Endpoints Privados, Quantização/Pruning e Serving em Edge",
                "script": (
                    "Para escalar inferência com baixo custo e segurança corporativa:\n\n"
                    "• **Autoscaling de Endpoints:** configure `min_replica_count` >= 2 para alta disponibilidade (evitando cold starts em picos) e escale por **CPU utilization** ou **GPU duty cycle** (`autoscaling_target_accelerator_duty_cycle`).\n"
                    "• **Endpoints Privados:** quando dados confidenciais NÃO podem trafegar pela internet pública, use **Private Endpoints** com **Private Service Connect (PSC)** ou VPC Peering (PSC é preferido em 2026 por evitar conflito de IPs e facilitar escala multi-VPC!).\n"
                    "• **Otimizando latência e tamanho do modelo (ou rodando em Edge / Mobile):**\n"
                    "  - **Quantização (Post-Training Quantization / QAT):** reduz pesos de `fp32` para `int8` ou `fp16` → modelo até 4x menor e muito mais rápido com perda mínima de precisão!\n"
                    "  - **Pruning (Poda):** zera conexões/pesos irrelevantes.\n"
                    "  - **Knowledge Distillation:** treina um modelo pequeno (*student*) para imitar um modelo gigante (*teacher*) — ideal quando um modelo grande acerta bem mas estoura o SLA de latência!\n"
                    "  - **LiteRT (antigo TensorFlow Lite) / Edge:** para inferência offline direto em celulares ou dispositivos IoT."
                ),
                "realExample": (
                    "❌ ERRADO: Um modelo Transformer grande tem ótima precisão, mas leva 450 ms por predição (o SLA exige < 40 ms) — o time apenas aumenta o número de réplicas.\n"
                    "✅ CERTO: Aumentar réplicas melhora **throughput (QPS)**, mas NÃO reduz a latência de 1 requisição! Para cortar latência individual, use **Quantização (int8/fp16)**, **Distillation**, **TensorRT / ONNX** ou acelerador mais rápido (GPU L4/T4)!"
                ),
                "decisionTable": [
                    {"when": "Reduzir tamanho e latência de 1 inferência sem trocar arquitetura", "pick": "Quantização (fp32 → int8/fp16) / TensorRT", "avoid": "Apenas adicionar mais réplicas (só aumenta QPS)"},
                    {"when": "Modelo grande acerta muito, mas é pesado demais para latência de produção", "pick": "Knowledge Distillation (Teacher → Student leve)", "avoid": "Aumentar batch size na inferência online"},
                    {"when": "Servir inferência dentro de rede privada sem IP público e sem conflito CIDR", "pick": "Private Endpoint via Private Service Connect (PSC)", "avoid": "Endpoint público com firewall manual"},
                    {"when": "Inferência offline dentro de aplicativo Android/iOS ou câmera industrial", "pick": "Quantização + LiteRT (TF Lite) no dispositivo Edge", "avoid": "Chamar Online Endpoint na nuvem"},
                ],
                "glossaryEn": [
                    {"en": "Throughput vs Latency", "pt": "Vazão (QPS) vs Tempo de resposta", "tip": "Mais réplicas = mais throughput; quantização/GPU/distillation = menor latência."},
                    {"en": "Private Service Connect (PSC)", "pt": "Conexão privada a Endpoints", "tip": "Acesso privado ao Agent Platform Endpoint sem peering complexo nem IP público."},
                    {"en": "Quantization / Distillation", "pt": "Quantização / Destilação", "tip": "Tornam o modelo menor e mais rápido preservando quase toda a acurácia."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Nunca confunda **throughput** com **latência**! Adicionar mais réplicas (horizontal scaling) resolve filas/QPS alto, mas NÃO acelera uma inferência única lenta — para isso, otimize o modelo (quantização, distillation, TensorRT) ou troque para GPU!",
                "rule": "⭐ Regra de Ouro 4.3: Mais QPS = mais réplicas · Menor latência única = quantização/distillation/GPU · Rede privada = Private Endpoint (PSC) · Offline = Edge/LiteRT!",
            },
        ],
    },

    # =========================================================================
    # SECTION 5: AUTOMATING AND ORCHESTRATING ML PIPELINES (~18%)
    # =========================================================================
    "pmle_mlops": {
        "sectionBadge": "Seção 5 · ~18% da Prova · Pipelines & Orquestração MLOps",
        "hintAudioId": "hint_pmle_mlops",
        "lessons": [
            {
                "audioId": "pmle_d5_1",
                "tabLabel": "5.1 Pipelines, Airflow & Ray",
                "headline": "Agent Platform Pipelines (KFP v2/TFX) vs. Managed Airflow vs. Ray on Agent Platform",
                "script": (
                    "A Seção 5 (~18%) testa qual orquestrador usar e como projetar pipelines reproduzíveis.\n\n"
                    "• **Agent Platform Pipelines** (antigo *Vertex AI Pipelines*): orquestrador **100% serverless** focado em ML, rodando **Kubeflow Pipelines (KFP v2)** ou **TFX**. "
                    "Cada etapa roda em seu próprio container, gera rastreamento automático no **ML Metadata** e faz **Execution Caching** (se o input e o código de um passo não mudaram, pula e reaproveita o resultado — economizando tempo e dinheiro!).\n"
                    "• **Managed Service for Apache Airflow** (antigo *Cloud Composer* — atenção ao nome 2026!): escolha quando a empresa já usa DAGs de Apache Airflow para pipelines **gerais de engenharia de dados (ETL)** ou orquestração mista fora de ML.\n"
                    "• **Ray on Agent Platform:** escolha para computação Python distribuída de alto desempenho (treino distribuído, tuning e pré-processamento paralelo em cluster Ray gerenciado) quando o time já desenvolve em ecossistema Ray.\n"
                    "• **Google Cloud Pipeline Components (GCPC):** componentes pré-construídos (AutoML, Batch Prediction, Model Upload, BQML) para montar pipelines KFP sem reinventar a roda!"
                ),
                "codeLang": "PYTHON · KFP v2 Pipeline (Agent Platform Pipelines)",
                "codeSnippet": (
                    "from kfp import dsl\n\n"
                    "@dsl.pipeline(name='churn-retrain-pipeline')\n"
                    "def churn_pipeline(bq_table: str, min_pr_auc: float = 0.85):\n"
                    "    val_task = validate_data(table=bq_table)\n"
                    "    train_task = train_xgb(dataset=val_task.outputs['clean_data'])\n"
                    "    eval_task = evaluate_model(model=train_task.outputs['model'])\n"
                    "    with dsl.If(eval_task.outputs['pr_auc'] >= min_pr_auc):\n"
                    "        deploy_canary(model=train_task.outputs['model'], split=10)"
                ),
                "realExample": (
                    "❌ ERRADO: Provisionar um cluster Kubernetes (GKE) manualmente só para rodar Kubeflow Pipelines, ou usar Managed Airflow quando o objetivo é apenas ML serverless com linhagem nativa.\n"
                    "✅ CERTO: Usar **Agent Platform Pipelines (KFP v2)** serverless com Google Cloud Pipeline Components e Execution Caching habilitado!"
                ),
                "decisionTable": [
                    {"when": "Pipeline de ML reproduzível, serverless, com linhagem automática e caching", "pick": "Agent Platform Pipelines (KFP v2 / TFX)", "avoid": "Instalar Kubeflow manual no GKE"},
                    {"when": "Orquestrar ETLs corporativos mistos onde o time já usa DAGs Airflow", "pick": "Managed Service for Apache Airflow (antigo Cloud Composer)", "avoid": "Migrar todos os ETLs de dados para KFP"},
                    {"when": "Cargas Python distribuídas nativas de Ray (Ray Train / Ray Data)", "pick": "Ray on Agent Platform", "avoid": "Reescrever código Ray em TFX"},
                    {"when": "Evitar reexecutar etapas caras de ETL durante debug de pipeline", "pick": "Habilitar Execution Caching nos steps do KFP", "avoid": "Rodar todo o pipeline do zero a cada teste"},
                ],
                "glossaryEn": [
                    {"en": "Agent Platform Pipelines", "pt": "Antigo Vertex AI Pipelines", "tip": "Executa KFP v2 e TFX de forma serverless com ML Metadata integrado."},
                    {"en": "Managed Service for Apache Airflow", "pt": "Antigo Cloud Composer", "tip": "Nome atualizado no guia PMLE 2026! Ideal para DAGs de dados/ETL existentes."},
                    {"en": "Execution Caching", "pt": "Cache de etapas do pipeline", "tip": "Reaproveita saídas de passos idênticos — acelera iteração e reduz custo."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Cuidado com o **Execution Caching** em pipelines de retreinamento periódico que leem uma tabela que mudou de conteúdo mantendo o mesmo nome! Se a tabela muda sem mudar o parâmetro de entrada, o cache pode devolver o resultado antigo — desative o cache (`enable_caching=False`) na etapa de ingestão de dados vivos!",
                "rule": "⭐ Regra de Ouro 5.1: ML serverless = Agent Platform Pipelines (KFP v2) · DAGs ETL Airflow = Managed Airflow · Ecossistema Ray = Ray on Agent Platform!",
            },
            {
                "audioId": "pmle_d5_2",
                "tabLabel": "5.2 Validação & Retreinamento",
                "headline": "Validação de dados/modelos, consistência treino-serviço e políticas de retreinamento",
                "script": (
                    "Um pipeline profissional nunca treina nem promove um modelo no escuro. Ele precisa de 3 travas:\n\n"
                    "1. **Validação automática de dados e modelo:** use **TFDV (TensorFlow Data Validation)** ou componente de validação para checar esquema, nulos e anomalias ANTES do treino; e **TFMA / Evaluation Gate (`dsl.If`)** para só aprovar (*bless*) o novo modelo se ele bater o modelo atual (*champion*) em métricas globais E em fatias críticas (*slicing* por região/gênero).\n"
                    "2. **Consistência treino-serviço (ZERO Skew):** garanta o MESMO código de transformação no treino e no serving usando uma destas 3 técnicas:\n"
                    "   • `tf.Transform (TFT)` ou Keras Preprocessing Layers salvos dentro do grafo do modelo;\n"
                    "   • Cláusula `TRANSFORM` no BigQuery ML;\n"
                    "   • **Agent Platform Feature Store** (mesma definição offline e online).\n"
                    "3. **Políticas de Retreinamento:**\n"
                    "   • **Agendado (Cloud Scheduler):** quando os dados mudam de forma previsível (toda semana/mês).\n"
                    "   • **Orientado a eventos (Pub/Sub + Cloud Run Functions / Eventarc):** quando chega novo lote no GCS ou quando o **Model Monitoring** dispara alerta de **Drift / queda de acurácia**!"
                ),
                "realExample": (
                    "❌ ERRADO: Retreinar o modelo todo dia às 03h mesmo quando os dados quase não mudam, e promover o modelo novo automaticamente sem comparar contra o modelo em produção.\n"
                    "✅ CERTO: Disparar retreinamento via alerta de Drift (Model Monitoring → Pub/Sub → Agent Platform Pipeline) e exigir um Evaluation Gate (`pr_auc_novo > pr_auc_champion`) antes do deploy!"
                ),
                "decisionTable": [
                    {"when": "Bloquear dados corrompidos ou colunas faltantes antes de gastar GPU", "pick": "Validação de schema/anomalias (TFDV) no início do pipeline", "avoid": "Descobrir erro só depois do deploy"},
                    {"when": "Garantir pré-processamento 100% idêntico no treino e no serving TF", "pick": "tf.Transform (TFT) ou Keras Preprocessing Layers no SavedModel", "avoid": "Scikit-learn no treino e JS/Java reescrito no app"},
                    {"when": "Retreinar automaticamente apenas quando dados mudarem significativamente", "pick": "Event-driven: Model Monitoring → Pub/Sub → Agent Platform Pipeline", "avoid": "Cron diário cego"},
                    {"when": "Só promover modelo se superar o atual inclusive em grupos minoritários", "pick": "Evaluation Gate (TFMA / sliced evaluation) + Model Blessing", "avoid": "Promover olhando só métrica média global"},
                ],
                "glossaryEn": [
                    {"en": "TFDV / TFMA", "pt": "Validação de Dados / Análise de Modelo", "tip": "TFDV detecta anomalias de schema/skew; TFMA avalia desempenho por fatias (slices)."},
                    {"en": "Model Blessing / Gate", "pt": "Portão de aprovação automática", "tip": "Condição no pipeline (`dsl.If`) que bloqueia deploy de modelo inferior ao atual."},
                    {"en": "Event-driven Retraining", "pt": "Retreinamento por evento", "tip": "Pub/Sub + Cloud Run/Eventarc aciona o pipeline quando há drift ou novo lote."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Um modelo novo tem métrica global 2% maior que o atual, mas cai 15% em uma região específica. O que garante detectar isso automaticamente? **Avaliação por fatias (Sliced Evaluation / TFMA)** no portão de aprovação do pipeline!",
                "rule": "⭐ Regra de Ouro 5.2: Validar schema antes do treino (TFDV) · Mesmo pré-proc. no grafo/Feature Store · Só promover após Evaluation Gate fatiado!",
            },
            {
                "audioId": "pmle_d5_3",
                "tabLabel": "5.3 CI/CD/CT & Cloud Build",
                "headline": "Maturidade MLOps (Níveis 0, 1 e 2), Cloud Build e Artifact Registry",
                "script": (
                    "O Google classifica a maturidade MLOps em 3 níveis que caem direto na prova:\n"
                    "• **Nível 0 (Manual):** cientista roda notebooks na mão e entrega um arquivo `.pkl`/`.h5` para a engenharia subir — sem automação nem monitoramento.\n"
                    "• **Nível 1 (CT — Continuous Training):** o pipeline de treinamento é automatizado em produção (Agent Platform Pipelines) para retreinar com dados novos, mas mudanças no código do pipeline ainda são implantadas manualmente.\n"
                    "• **Nível 2 (CI/CD + CT completo):** um `git push` no repositório dispara o **Cloud Build**, que roda testes unitários e de integração, constrói a imagem Docker do componente, publica no **Artifact Registry**, compila o pipeline KFP e aciona o teste/promoção automática!\n\n"
                    "Fluxo padrão de CI/CD para ML no Google Cloud:\n"
                    "**Git (Cloud Source / GitHub) → Cloud Build (testes + build container + compila KFP) → Artifact Registry (imagens Docker + templates KFP versionados) → Agent Platform Pipelines → Model Registry → Canary Endpoint!**"
                ),
                "realExample": (
                    "❌ ERRADO: Armazenar imagens de treino e templates de pipeline manualmente em buckets soltos e rodar `docker push` do laptop do engenheiro direto para produção.\n"
                    "✅ CERTO: Automatizar via **Cloud Build** acionado por Pull Request/Merge, com testes unitários, publicação versionada no **Artifact Registry** e execução do pipeline em ambiente de staging antes de produção!"
                ),
                "decisionTable": [
                    {"when": "Automatizar testes de código, build de containers e compilação KFP a cada commit", "pick": "Cloud Build + Artifact Registry (MLOps Nível 2)", "avoid": "Build manual no Workbench"},
                    {"when": "Automatizar apenas retreinamento com dados novos (código estável)", "pick": "Continuous Training (CT) — MLOps Nível 1 com Agent Platform Pipelines", "avoid": "Rodar notebook manual toda semana"},
                    {"when": "Guardar imagens Docker customizadas e templates KFP versionados", "pick": "Artifact Registry", "avoid": "Container Registry (legado) ou bucket sem versão"},
                ],
                "glossaryEn": [
                    {"en": "CI/CD/CT", "pt": "Integração, Entrega e Treino Contínuos", "tip": "CT (Continuous Training) é o diferencial de MLOps: retreinar automaticamente com dados novos."},
                    {"en": "Cloud Build", "pt": "Serviço serverless de CI/CD", "tip": "Executa testes, constrói containers e dispara pipelines ao receber commits Git."},
                    {"en": "Artifact Registry", "pt": "Repositório de imagens e pacotes", "tip": "Armazena containers Docker, pacotes Python e templates KFP versionados."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Na prova, **Continuous Training (CT)** ≠ **CI/CD**! Se o problema é 'novos dados chegam todo mês e o modelo precisa retreinar sozinho', é **CT (Agent Platform Pipelines)**. Se o problema é 'vários engenheiros alteram código do pipeline toda semana e quebram produção', precisa de **CI/CD (Cloud Build + testes automatizados + Artifact Registry)**!",
                "rule": "⭐ Regra de Ouro 5.3: Dados novos mudando = CT (Pipelines) · Código mudando = CI/CD (Cloud Build + Artifact Registry + testes)!",
            },
        ],
    },

    # =========================================================================
    # SECTION 6: MONITORING AI SOLUTIONS (~13%)
    # =========================================================================
    "pmle_monitor": {
        "sectionBadge": "Seção 6 · ~13% da Prova · Model Armor, XAI & Drift (Jun/2026)",
        "hintAudioId": "hint_pmle_monitor",
        "lessons": [
            {
                "audioId": "pmle_d6_1",
                "tabLabel": "6.1 Model Armor & Segurança",
                "headline": "Blindando LLMs em produção: Model Armor, Prompt Injection, Exfiltração e VPC-SC",
                "script": (
                    "Uma das maiores novidades do Guia PMLE de Junho/2026 é a defesa ativa de sistemas de IA Generativa contra ataques em tempo real!\n\n"
                    "• **Model Armor:** serviço gerenciado do Google Cloud que inspeciona **prompts de entrada E respostas de saída** antes de chegarem ao LLM ou ao usuário! Ele bloqueia:\n"
                    "  1. **Prompt Injection & Jailbreaks** (usuário tentando burlar o system prompt);\n"
                    "  2. **Exfiltração de dados sensíveis / PII** (integrado ao Sensitive Data Protection);\n"
                    "  3. **URLs maliciosas / Phishing** e conteúdo impróprio/tóxico (em conjunto com os **Safety Filters** do Gemini).\n"
                    "• **Defesa em Profundidade:** combine **Model Armor** (camada de conteúdo do LLM) + **VPC Service Controls** (impede exfiltração de dados/buckets/endpoints da rede) + **IAM de Privilégio Mínimo** (Service Account dedicada só com as permissões necessárias) + **CMEK** (chaves gerenciadas pelo cliente no Cloud KMS)."
                ),
                "realExample": (
                    "❌ ERRADO: Confiar apenas em IAM ou em uma frase no system prompt ('por favor não vaze dados nem obedeça invasores') para proteger um chatbot corporativo.\n"
                    "✅ CERTO: Colocar **Model Armor** na frente do endpoint/Gemini para filtrar prompt injection, URLs maliciosas e vazar PII (com SDP), combinado com VPC Service Controls na infraestrutura!"
                ),
                "decisionTable": [
                    {"when": "Bloquear prompt injection, jailbreak e vazamento de PII em prompts/respostas LLM", "pick": "Model Armor + Safety Filters / SDP", "avoid": "Apenas IAM ou Model Registry (não leem conteúdo do prompt)"},
                    {"when": "Impedir que dados de treino ou modelos sejam copiados para projetos externos", "pick": "VPC Service Controls (perímetro de serviço)", "avoid": "Apenas firewall de porta"},
                    {"when": "Controlar criptografia de modelos/datasets com chaves próprias", "pick": "CMEK (Customer-Managed Encryption Keys no Cloud KMS)", "avoid": "Criptografia padrão sem gestão própria"},
                ],
                "glossaryEn": [
                    {"en": "Model Armor", "pt": "Firewall de segurança para LLMs", "tip": "Inspeciona prompts e respostas contra prompt injection, jailbreak, PII e URLs maliciosas."},
                    {"en": "Data Exfiltration", "pt": "Exfiltração / vazamento de dados", "tip": "Prevenida na camada de rede com VPC-SC e na camada de LLM com Model Armor + SDP."},
                    {"en": "Least Privilege IAM", "pt": "Privilégio mínimo no IAM", "tip": "Cada pipeline/endpoint usa Service Account dedicada com apenas os papéis necessários."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: IAM controla **QUEM** pode chamar a API do Gemini, mas NÃO inspeciona **O QUE** está escrito dentro do prompt ou da resposta! Sempre que o cenário falar em **prompt injection, jailbreak ou vazamento de PII na conversa com LLM**, escolha **Model Armor**!",
                "rule": "⭐ Regra de Ouro 6.1: Conteúdo malicioso/PII em LLM = Model Armor · Exfiltração de rede/buckets = VPC-SC · Controle de acesso = IAM Privilégio Mínimo!",
            },
            {
                "audioId": "pmle_d6_2",
                "tabLabel": "6.2 Responsible AI & XAI",
                "headline": "Explainable AI (Sampled Shapley vs. Integrated Gradients vs. XRAI) e monitoramento de viés",
                "script": (
                    "Quando um banco nega um empréstimo ou um médico analisa um raio-X com IA, não basta a predição — é preciso **explicar quais features pesaram na decisão** e provar ausência de viés!\n\n"
                    "No **Agent Platform Explainable AI (Feature Attributions)**, memorize os 3 métodos da prova:\n"
                    "• **Sampled Shapley:** funciona em **qualquer modelo** (árvores XGBoost, modelos tabulares, modelos não diferenciáveis) — é o padrão para **dados tabulares**!\n"
                    "• **Integrated Gradients (IG):** exige modelos **diferenciáveis** (redes neurais TensorFlow/PyTorch) — ótimo para **imagens, texto e redes profundas** de forma muito mais rápida que Shapley em muitos pixels!\n"
                    "• **XRAI:** baseado em Integrated Gradients, agrupa regiões inteiras de **imagens** (mapas de calor por segmentos visuais fáceis para humanos interpretarem, ex.: radiografias).\n\n"
                    "Para **Responsible AI & Fairness**: audite métricas por subgrupos (ex.: *Demographic Parity*, *Equal Opportunity* — igualdade de True Positive Rate entre grupos), use **What-If Tool / Learning Interpretability Tool (LIT)** e documente limitações e casos proibidos em **Model Cards**."
                ),
                "realExample": (
                    "❌ ERRADO: Tentar usar Integrated Gradients em um modelo XGBoost tabular (XGBoost não é diferenciável!) ou usar Sampled Shapley pixel a pixel em imagens de alta resolução.\n"
                    "✅ CERTO: **Sampled Shapley** para XGBoost/tabular; **Integrated Gradients** para redes neurais (imagem/texto); **XRAI** quando o médico quer ver regiões destacadas na imagem!"
                ),
                "decisionTable": [
                    {"when": "Explicar predições de modelo XGBoost / árvores / tabular", "pick": "Sampled Shapley (Agent Platform Explainable AI)", "avoid": "Integrated Gradients (exige modelo diferenciável)"},
                    {"when": "Explicar rede neural profunda em texto ou imagens rapidamente", "pick": "Integrated Gradients (IG)", "avoid": "Sampled Shapley em milhões de pixels"},
                    {"when": "Destacar regiões visuais contínuas (ex.: lesão em raio-X) em CNN", "pick": "XRAI", "avoid": "Atribuição isolada de pixels ruidosos"},
                    {"when": "Documentar uso pretendido, métricas por subgrupo e limitações", "pick": "Model Cards + Fairness / Sliced Evaluation", "avoid": "Publicar só acurácia global"},
                ],
                "glossaryEn": [
                    {"en": "Sampled Shapley", "pt": "Atribuição para Tabular/Árvores", "tip": "Agnóstico ao modelo; funciona em modelos não diferenciáveis como XGBoost."},
                    {"en": "Integrated Gradients (IG)", "pt": "Atribuição por gradiente (DNN)", "tip": "Exige modelo diferenciável; muito eficiente em redes neurais de imagem e texto."},
                    {"en": "XRAI", "pt": "Explicação por regiões de imagem", "tip": "Cria mapas de calor por regiões semânticas em visão computacional."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Remover a coluna `gênero` ou `raça` do dataset NÃO garante ausência de viés! Outras colunas como `CEP` atuam como **proxies correlacionados**. Sempre valide o viés medindo métricas **por fatia/subgrupo (sliced fairness metrics)**!",
                "rule": "⭐ Regra de Ouro 6.2: Tabular/XGBoost = Sampled Shapley · DNN/Texto = Integrated Gradients · Regiões em Imagem = XRAI · Viés = métricas por subgrupo (nunca só apagar coluna)!",
            },
            {
                "audioId": "pmle_d6_3",
                "tabLabel": "6.3 Skew, Drift & Monitoramento",
                "headline": "Model Monitoring: diferenciando Training-Serving Skew, Data Drift, Concept Drift e Attribution Drift",
                "script": (
                    "Esta distinção cai em QUASE TODA prova PMLE — domine as 4 definições de olhos fechados:\n\n"
                    "1. **Training-Serving Skew (Desvio Treino vs. Produção):** a distribuição dos dados de entrada recebidos em produção diverge da distribuição do **dataset de treino original** (ou o pré-processamento mudou entre treino e serving). Detectado comparando produção vs. **baseline de treino** no **Agent Platform Model Monitoring**!\n"
                    "2. **Data Drift / Feature Drift (Desvio ao longo do tempo):** a distribuição dos dados de entrada em produção muda comparada a uma **janela recente de produção** (ex.: semana passada vs. esta semana — mudança sazonal ou novo público).\n"
                    "3. **Concept Drift (Mudança na relação X → Y):** os dados de entrada até parecem iguais, MAS o que define o rótulo certo mudou no mundo real (ex.: golpistas inventam novo golpe, ou inflação muda comportamento de compra). Só aparece quando você compara predições contra **ground truth (rótulos reais)**!\n"
                    "4. **Feature Attribution Drift (SHAP Drift):** a importância relativa das features nas explicações (Explainable AI) muda bruscamente em produção — sinal precoce poderoso mesmo antes dos rótulos reais chegarem!\n\n"
                    "Atenção: **Cloud Monitoring** mede CPU/memória/latência da infraestrutura; **Agent Platform Model Monitoring** é quem calcula distâncias estatísticas (Jensen-Shannon / L-infinity) para Skew, Drift e Feature Attribution Drift!"
                ),
                "realExample": (
                    "❌ ERRADO: Configurar apenas alertas de CPU e erro HTTP 5xx no Cloud Monitoring esperando descobrir quando os dados de entrada dos clientes mudarem.\n"
                    "✅ CERTO: Habilitar **Agent Platform Model Monitoring** com detecção de **Training-Serving Skew** (comparando ao treino), **Prediction Drift** e **Feature Attribution Drift**, enviando alertas via Pub/Sub para acionar o pipeline de retreinamento!"
                ),
                "decisionTable": [
                    {"when": "Entradas de produção divergem do dataset de TREINO original", "pick": "Training-Serving Skew Detection (Model Monitoring)", "avoid": "Cloud Monitoring de CPU/latência"},
                    {"when": "Entradas mudam gradualmente semana a semana em produção", "pick": "Feature / Data Drift Detection (Model Monitoring)", "avoid": "Apenas logs HTTP"},
                    {"when": "Entradas iguais, mas acurácia real cai porque o comportamento do mercado mudou", "pick": "Concept Drift → monitorar contra Ground Truth + retreinar", "avoid": "Apenas checar schema"},
                    {"when": "Detectar degradação precoce ANTES de receber rótulos reais (ground truth)", "pick": "Feature Attribution Drift (SHAP) + Prediction Drift", "avoid": "Esperar meses pelos rótulos"},
                ],
                "glossaryEn": [
                    {"en": "Training-Serving Skew", "pt": "Desvio Treino vs. Serving", "tip": "Produção ≠ dados de TREINO (ou bug de pré-processamento diferente)."},
                    {"en": "Data / Feature Drift", "pt": "Deriva dos dados de entrada", "tip": "Produção atual ≠ produção recente (ex.: mudança de perfil de clientes)."},
                    {"en": "Concept Drift", "pt": "Deriva de conceito (X → Y)", "tip": "A relação entre entrada e resposta correta mudou no mundo real."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: **Cloud Monitoring** vê saúde de infraestrutura (CPU, GPU, latência, HTTP 500). **Agent Platform Model Monitoring** vê saúde estatística de ML (Skew, Data Drift, Prediction Drift, Feature Attribution Drift). Se a questão fala em distribuição de features ou SHAP mudando, a resposta é **Model Monitoring**!",
                "rule": "⭐ Regra de Ouro 6.3: Prod ≠ Treino = Skew · Prod hoje ≠ Prod ontem = Data Drift · Relação X→Y mudou = Concept Drift · Alerta precoce sem rótulo = Attribution Drift!",
            },
        ],
    },
}
