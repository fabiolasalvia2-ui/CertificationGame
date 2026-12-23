# -*- coding: utf-8 -*-
"""Google Cloud Professional Data Engineer (PDE) — 2026 Official 4-Section Exam Guide.

Contains:
  - 4 official 2026 PDE exam sections summing to 100% (22 / 26 / 22 / 30%)
  - 4 Age-of-Empires islands laid out on a balanced 2x2 grid (archipelago_gcp_4)
  - 4 Boss roster entries mapped to existing & PDE-specific boss assets
  - 12 super-didactic Portuguese lessons (3 per island) featuring:
      * Practical BigQuery SQL, Apache Beam Python, Dataform SQLX, Bigtable/Spanner,
        BigLake Iceberg, Dataplex Data Quality & RLS/CLS code snippets
      * Errado vs. Certo data engineering examples
      * Exam Decision Tables (When / Pick / Avoid)
      * English Exam Keywords Glossary
      * Classic PDE Exam Traps & Golden Rules
"""

from __future__ import annotations

OFFICIAL_SECTIONS = [
    {
        "sectionNumber": 1,
        "title": "Seção 1 · Design de Sistemas de Processamento de Dados",
        "titleEn": "Designing Data Processing Systems",
        "weightPercent": 22,
        "weightLabel": "22% da prova",
        "xpMultiplier": 1.2,
        "accentHex": "#06B6D4",
        "categoryIds": ["pde_design"],
        "summary": "Arquitetura Batch vs. Streaming vs. CDC, Data Mesh & Medallion Lakehouse (Bronze/Silver/Gold com BigLake e Apache Iceberg), seleção entre Pub/Sub + Dataflow, Dataproc Serverless, BigQuery, Datastream e Data Fusion, confiabilidade (idempotência, DLQ, exactly-once), evolução de schema e FinOps.",
        "focus": "Arquitetura Lakehouse/Data Mesh, Batch vs. Streaming vs. CDC (Datastream), confiabilidade/idempotência/DLQ, evolução de schema e FinOps",
    },
    {
        "sectionNumber": 2,
        "title": "Seção 2 · Ingestão e Processamento de Dados",
        "titleEn": "Ingesting and Processing Data",
        "weightPercent": 26,
        "weightLabel": "26% da prova (2º MAIOR PESO)",
        "xpMultiplier": 1.25,
        "accentHex": "#38BDF8",
        "categoryIds": ["pde_ingestao"],
        "summary": "Pub/Sub (subscriptions, ordering keys, dead-letter topics, BigQuery/GCS direct subscriptions, schema validation), Dataflow / Apache Beam (Fixed/Sliding/Session Windows, Watermarks, Allowed Lateness, Triggers, Side Inputs, Flex Templates, Shuffle/Streaming Engine), Dataproc (efêmero vs. Serverless Spark, GCS em vez de HDFS, secondary workers), Managed Service for Apache Airflow (antigo Cloud Composer) e Dataform SQL ELT.",
        "focus": "Pub/Sub avançado, Dataflow/Apache Beam (janelas, watermarks e triggers), Dataproc Serverless, Managed Service for Apache Airflow e Dataform",
    },
    {
        "sectionNumber": 3,
        "title": "Seção 3 · Armazenamento e Otimização de Consultas",
        "titleEn": "Storing Data & Query Optimization",
        "weightPercent": 22,
        "weightLabel": "22% da prova",
        "xpMultiplier": 1.2,
        "accentHex": "#A855F7",
        "categoryIds": ["pde_storage"],
        "summary": "BigQuery (Partitioning, Clustering até 4 colunas, Materialized Views, BI Engine, Storage Write API, on-demand vs. Editions autoscaling slots, evitar SELECT * e cross joins, STRUCT/ARRAY), Cloud Bigtable (row key design sem hotspots/salting, tall-narrow vs. short-wide), Cloud Spanner (ACID global, interleaved tables, PK sem hotspot), AlloyDB vs. Cloud SQL e Cloud Storage + BigLake Iceberg.",
        "focus": "BigQuery (particionamento, clustering, slots e SQL tuning), Cloud Bigtable row keys, Cloud Spanner, AlloyDB/Cloud SQL e BigLake Iceberg",
    },
    {
        "sectionNumber": 4,
        "title": "Seção 4 · Preparação, Análise e Governança de Dados",
        "titleEn": "Preparing, Analyzing & Governing Data",
        "weightPercent": 30,
        "weightLabel": "30% da prova (MAIOR PESO)",
        "xpMultiplier": 1.35,
        "accentHex": "#10B981",
        "categoryIds": ["pde_analise_gov"],
        "summary": "BigQuery ML & GenAI no BigQuery (ML.GENERATE_TEXT, vector search/embeddings), Looker / Looker Studio (camada semântica LookML), Dataplex Universal Catalog (linhagem, Auto Data Quality, descoberta), Sensitive Data Protection (Cloud DLP), Authorized Views, Row-Level Access Policies, Column-Level Policy Tags & Dynamic Data Masking, VPC-SC, CMEK e observabilidade.",
        "focus": "BigQuery ML & GenAI/Vector Search, Looker, Dataplex Universal Catalog (linhagem & data quality), Cloud DLP, RLS/CLS, VPC-SC e CMEK",
    },
]

TERRITORIES = [
    {
        "id": "pde_design",
        "num": 1,
        "name": "Arquipélago do Lakehouse & CDC",
        "short": "S1 · Design (22%)",
        "sectionNumber": 1,
        "col": "#06B6D4",
        "mx": 0.27,
        "my": 0.27,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pde_stream",
    },
    {
        "id": "pde_ingestao",
        "num": 2,
        "name": "Cataratas do Streaming & Beam",
        "short": "S2 · Ingestão (26%)",
        "sectionNumber": 2,
        "col": "#38BDF8",
        "mx": 0.74,
        "my": 0.27,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pmle_dados",
    },
    {
        "id": "pde_storage",
        "num": 3,
        "name": "Cofre do BigQuery & Bigtable",
        "short": "S3 · Storage (22%)",
        "sectionNumber": 3,
        "col": "#A855F7",
        "mx": 0.27,
        "my": 0.73,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pmle_lowcode",
    },
    {
        "id": "pde_analise_gov",
        "num": 4,
        "name": "Cidadela do Dataplex & IA",
        "short": "S4 · Análise & Gov (30%)",
        "sectionNumber": 4,
        "col": "#10B981",
        "mx": 0.73,
        "my": 0.73,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pmle_mlops",
    },
]

BOSS_ROSTER = [
    {
        "bossKey": "boss_pde",
        "terr": "pde_design",
        "name": "Leviatã do Lakehouse & CDC",
        "role": "Guardião da Seção 1 · Design de Sistemas (22%)",
        "col": "#06B6D4",
        "sig": "horn",
        "relic": "Bússola do Medallion & CDC Idempotente",
        "move": "Duplicação de Eventos & Over-engineering",
        "audioId": "pde_d1_1",
        "audioTitle": "1.1 Batch, Streaming & CDC",
    },
    {
        "bossKey": "boss_pmle_d2",
        "terr": "pde_ingestao",
        "name": "Quimera das Janelas & Watermarks",
        "role": "Guardiã da Seção 2 · Ingestão & Processamento (26%)",
        "col": "#38BDF8",
        "sig": "lightning",
        "relic": "Ampulheta do Apache Beam & Pub/Sub",
        "move": "Tempestade de Dados Atrasados & Lag",
        "audioId": "pde_d2_1",
        "audioTitle": "2.1 Pub/Sub Avançado & Ingestão Direta",
    },
    {
        "bossKey": "boss_pmle_d1",
        "terr": "pde_storage",
        "name": "Golem do Hotspot & Full Scan",
        "role": "Guardião da Seção 3 · Armazenamento & SQL (22%)",
        "col": "#A855F7",
        "sig": "anvil",
        "relic": "Chave Salgada do Bigtable & Partição BQ",
        "move": "SELECT * Sem Filtro & Row Key Monotônica",
        "audioId": "pde_d3_1",
        "audioTitle": "3.1 BigQuery: Partição, Cluster & Slots",
    },
    {
        "bossKey": "boss_pmle_d5",
        "terr": "pde_analise_gov",
        "name": "Guardião do Dataplex & Policy Tags",
        "role": "Guardião da Seção 4 · Análise & Governança (30%)",
        "col": "#10B981",
        "sig": "shield",
        "relic": "Égide do Dataplex, DLP & RLS/CLS",
        "move": "Exfiltração de PII & Dados Sem Linhagem",
        "audioId": "pde_d4_1",
        "audioTitle": "4.1 BigQuery ML, GenAI & Looker",
    },
]

BRIEFINGS = {
    # =========================================================================
    # SECTION 1: DESIGNING DATA PROCESSING SYSTEMS (22%)
    # =========================================================================
    "pde_design": {
        "sectionBadge": "Seção 1 · 22% da Prova · Design de Sistemas de Dados (2026)",
        "hintAudioId": "hint_pde_design",
        "lessons": [
            {
                "audioId": "pde_d1_1",
                "tabLabel": "1.1 Batch, Streaming & CDC",
                "headline": "Escolhendo a arquitetura certa: ELT no BigQuery, Dataflow, Dataproc Serverless, Datastream e Data Fusion",
                "script": (
                    "A Seção 1 da PDE cobra a habilidade mais valiosa de um Data Engineer sênior: escolher o serviço gerenciado de MENOR atrito operacional que atende aos requisitos de latência, volume e perfil do time.\n\n"
                    "Decore o mapa de seleção rápida do Google Cloud:\n"
                    "• **ELT no BigQuery (Load → SQL/Dataform):** quando dados batch chegam em CSV/JSON/Parquet/Avro no Cloud Storage e as transformações são relacionais em SQL.\n"
                    "• **Pub/Sub + Dataflow (Apache Beam):** quando precisa de **streaming em baixa latência** com transformações complexas, janelas temporais, enriquecimento em voo ou código unificado batch + streaming.\n"
                    "• **Datastream (CDC serverless):** quando precisa replicar continuamente `INSERT`/`UPDATE`/`DELETE` de bancos operacionais (Oracle, MySQL, PostgreSQL, SQL Server, AlloyDB) para o BigQuery ou Cloud Storage com latência de segundos e mínimo impacto na origem.\n"
                    "• **Dataproc / Dataproc Serverless:** quando a equipe já possui jobs **Apache Spark / PySpark / Hive** prontos (migração Hadoop) ou bibliotecas específicas de ecossistema Spark.\n"
                    "• **Cloud Data Fusion:** integração visual no-code/low-code (baseada em CDAP) para conectar dezenas de fontes corporativas (SAP, Salesforce, bancos legados) com times sem perfil de código.\n"
                    "• **Storage Transfer Service:** movimentação em massa de objetos de S3, Azure Blob ou data centers on-premises para o Cloud Storage."
                ),
                "codeLang": "SQL · BigQuery ELT & CDC Staging",
                "codeSnippet": (
                    "-- Padrão Medallion ELT: carga bruta (Bronze) -> tabela particionada curada (Silver)\n"
                    "LOAD DATA OVERWRITE `lakehouse.bronze_orders_stage`\n"
                    "FROM FILES (\n"
                    "  format = 'PARQUET',\n"
                    "  uris = ['gs://corp-landing/orders/dt=2026-12-23/*.parquet']\n"
                    ");\n\n"
                    "-- Para CDC contínuo de PostgreSQL/Oracle -> BigQuery, prefira Datastream:\n"
                    "-- Datastream replica mudanças com metadados _CHANGE_TYPE e _CHANGE_TIMESTAMP\n"
                    "-- aplicando UPSERT/DELETE automaticamente em tabelas BigQuery!"
                ),
                "realExample": (
                    "❌ ERRADO: Construir um script Python agendado que faz `SELECT *` completo no PostgreSQL de produção a cada 15 minutos, travando o banco transacional e perdendo registros deletados.\n"
                    "✅ CERTO: Configurar **Datastream** lendo o write-ahead log (WAL / replicação lógica) do PostgreSQL para enviar eventos CDC continuamente ao BigQuery com impacto mínimo e suporte a `DELETE`!"
                ),
                "decisionTable": [
                    {"when": "Replicar mudanças (CDC) de Oracle/MySQL/Postgres/SQL Server para BigQuery em near real-time", "pick": "Datastream (CDC serverless nativo)", "avoid": "Dumps periódicos com SELECT * ou polling manual em VM"},
                    {"when": "Streaming em tempo real com janelas, joins e código unificado batch+stream", "pick": "Pub/Sub + Dataflow (Apache Beam)", "avoid": "Dataproc cluster 24/7 ou Cloud Functions para alto volume com estado"},
                    {"when": "Migrar jobs Spark/PySpark existentes sem reescrever em Beam", "pick": "Dataproc Serverless for Spark", "avoid": "Reescrever tudo em Dataflow do zero ou manter cluster HDFS ocioso"},
                    {"when": "Conectar SAP/Salesforce/legados via interface visual low-code", "pick": "Cloud Data Fusion", "avoid": "Codificar conectores customizados manualmente em Compute Engine"},
                ],
                "glossaryEn": [
                    {"en": "Change Data Capture (CDC)", "pt": "Captura de mudanças de banco", "tip": "Lê logs de transação (binlog/WAL/redo) via Datastream sem sobrecarregar queries OLTP."},
                    {"en": "ELT vs. ETL", "pt": "Carregar antes de transformar", "tip": "No BigQuery, prefira ELT (carrega raw e transforma em SQL/Dataform) para dados batch tabulares."},
                    {"en": "Dataproc Serverless", "pt": "Spark sem gerenciar clusters", "tip": "Executa batches PySpark/Spark SQL pagando só pela execução, sem criar/desligar VMs."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se o enunciado pede para replicar um banco Oracle ou PostgreSQL para o BigQuery continuamente com 'minimal impact on the source database' e capturando exclusões (`DELETE`), a resposta é SEMPRE **Datastream** — nunca extração batch de tabela inteira nem Cloud Functions fazendo polling!",
                "rule": "⭐ Regra de Ouro 1.1: CDC de banco relacional = Datastream · Streaming stateful = Pub/Sub + Dataflow · Spark legado = Dataproc Serverless · Low-code multi-fonte = Data Fusion!",
            },
            {
                "audioId": "pde_d1_2",
                "tabLabel": "1.2 Data Mesh, Lakehouse & BigLake",
                "headline": "Arquitetura Medallion (Bronze/Silver/Gold), Data Mesh federado e tabelas BigLake Apache Iceberg",
                "script": (
                    "O guia PDE 2026 enfatiza arquiteturas abertas de **Lakehouse** e **Data Mesh** — onde você unifica Data Lake (Cloud Storage em formatos abertos como Parquet e Apache Iceberg) com governança e velocidade de Data Warehouse (BigQuery).\n\n"
                    "Entenda os três pilares que caem na prova:\n"
                    "• **Medallion Architecture:** **Bronze** (dados brutos imutáveis/append-only para reprocessamento), **Silver** (limpos, deduplicados, padronizados e validados) e **Gold** (agregados por domínio de negócio, prontos para BI, Looker e ML).\n"
                    "• **BigLake & Apache Iceberg:** permite consultar arquivos no Cloud Storage (ou até AWS S3 / Azure via BigLake Omni) com **transações ACID**, evolução de schema, time travel e **governança fina de linhas e colunas (RLS/CLS)** — sem dar permissão direta de leitura no bucket GCS ao analista e sem duplicar petabytes para dentro do BigQuery!\n"
                    "• **Data Mesh:** descentraliza a posse dos dados por **domínio de negócio** (Vendas, Logística, Finanças). Cada domínio publica **Data Products** curados (via BigQuery Sharing / Analytics Hub), enquanto o **Dataplex Universal Catalog** garante governança federada, descoberta, linhagem e regras de qualidade comuns."
                ),
                "codeLang": "SQL · BigLake Managed Iceberg Table",
                "codeSnippet": (
                    "-- Tabela BigLake gerenciada em formato aberto Apache Iceberg no Cloud Storage\n"
                    "CREATE TABLE `silver_domain.orders_iceberg` (\n"
                    "  order_id STRING,\n"
                    "  customer_id STRING,\n"
                    "  order_ts TIMESTAMP,\n"
                    "  amount_usd NUMERIC,\n"
                    "  region STRING\n"
                    ")\n"
                    "CLUSTER BY region, customer_id\n"
                    "WITH CONNECTION `us.biglake_gcs_conn`\n"
                    "OPTIONS (\n"
                    "  file_format = 'PARQUET',\n"
                    "  table_format = 'ICEBERG',\n"
                    "  storage_uri = 'gs://corp-lakehouse-silver/orders_iceberg/'\n"
                    ");"
                ),
                "realExample": (
                    "❌ ERRADO: Conceder `roles/storage.objectViewer` no bucket GCS para todos os analistas consultarem arquivos Parquet via External Table comum — qualquer usuário baixa o arquivo inteiro e ignora políticas de coluna/linha.\n"
                    "✅ CERTO: Criar uma **BigLake Table** (ou BigLake Iceberg) usando uma **Cloud Resource Connection**: apenas a Service Account da conexão lê o GCS, enquanto o BigQuery aplica Row-Level Policies, Policy Tags e Dynamic Data Masking aos analistas!"
                ),
                "decisionTable": [
                    {"when": "Consultar Parquet/Iceberg no GCS com BigQuery E Spark, mantendo formato aberto + ACID + RLS/CLS", "pick": "BigLake Tables for Apache Iceberg + Cloud Resource Connection", "avoid": "External Table legada sem BigLake ou copiar tudo para vários silos"},
                    {"when": "Múltiplas áreas de negócio donas dos próprios dados, mas com governança e catálogo unificados", "pick": "Data Mesh com Dataplex Universal Catalog + BigQuery Sharing (Analytics Hub)", "avoid": "Um único time central monolítico gargalando todas as pipelines"},
                    {"when": "Organizar pipeline auditável e reprocessável do dado bruto até o KPI executivo", "pick": "Medallion (Bronze raw -> Silver clean/dedup -> Gold curated)", "avoid": "Transformar destrutivamente em cima do arquivo bruto sem cópia Bronze"},
                ],
                "glossaryEn": [
                    {"en": "BigLake Table", "pt": "Tabela unificada GCS + BigQuery", "tip": "Delega leitura do GCS à Connection e aplica segurança fina de linha/coluna no Data Lake."},
                    {"en": "Apache Iceberg", "pt": "Formato aberto de tabela ACID", "tip": "Traz ACID, schema evolution e time travel sobre Parquet no GCS para BigQuery e Spark."},
                    {"en": "Data Mesh", "pt": "Arquitetura descentralizada por domínio", "tip": "Domínios produzem Data Products com governança federada no Dataplex."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: A prova pergunta como dar acesso SQL a arquivos Parquet no Cloud Storage aplicando **column-level masking** sem dar acesso direto ao bucket GCS. A chave mágica é **BigLake Table + Cloud Resource Connection** (delegação de credenciais) — External Tables padrão exigem permissão de leitura do usuário no bucket!",
                "rule": "⭐ Regra de Ouro 1.2: Formato aberto ACID no GCS para BigQuery + Spark = BigLake Iceberg · Segurança fina sobre arquivos no GCS = BigLake Connection · Domínios autônomos = Data Mesh + Dataplex!",
            },
            {
                "audioId": "pde_d1_3",
                "tabLabel": "1.3 Confiabilidade, Idempotência & FinOps",
                "headline": "Idempotência, Dead-Letter Queues, Schema Evolution, DR e FinOps em arquiteturas de dados",
                "script": (
                    "Sistemas distribuídos de dados falham o tempo todo: mensagens chegam duplicadas, JSONs vêm corrompidos, esquemas ganham novas colunas e custos disparam se não houver guardrails.\n\n"
                    "Domine os 4 pilares de resiliência e FinOps da Seção 1:\n"
                    "• **Idempotência & Exactly-Once efetivo:** sistemas de mensageria (como Pub/Sub por padrão) entregam *at-least-once*. Para nunca duplicar faturamento, projete escritas idempotentes: use **`MERGE` no BigQuery** por chave única (`event_id`), partições com `WRITE_TRUNCATE` no reprocessamento batch, ou **Exactly-Once Delivery** do Pub/Sub combinado com a **BigQuery Storage Write API** / Dataflow.\n"
                    "• **Dead-Letter Queue (DLQ):** nunca deixe um registro malformado (poison pill) travar a pipeline inteira! No Dataflow, use **Tagged Outputs** (side output de erros) gravando registros inválidos em uma tabela/bucket de quarentena; no Pub/Sub, configure **Dead-Letter Topic** com `max-delivery-attempts`.\n"
                    "• **Schema Evolution:** prefira formatos binários com schema embutido (**Avro** ou **Protobuf**) e valide contratos no Pub/Sub Schema Registry ou `schema_update_options` (`ALLOW_FIELD_ADDITION`) no BigQuery.\n"
                    "• **FinOps:** comprima arquivos no GCS (Parquet/Avro), aplique **Lifecycle Rules / Autoclass** no GCS, use BigQuery **Physical Storage Billing** quando os dados comprimem muito (>2x), e defina alertas/quotas (`maximum_bytes_billed`) para evitar queries descontroladas."
                ),
                "codeLang": "SQL · BigQuery Idempotent MERGE (Dedup)",
                "codeSnippet": (
                    "-- Escrita idempotente na camada Silver: reexecutar 10x produz o MESMO resultado!\n"
                    "MERGE `silver.payments` AS T\n"
                    "USING (\n"
                    "  SELECT * EXCEPT(rn) FROM (\n"
                    "    SELECT *, ROW_NUMBER() OVER(\n"
                    "      PARTITION BY payment_id ORDER BY updated_at DESC\n"
                    "    ) AS rn\n"
                    "    FROM `bronze.payments_staging`\n"
                    "    WHERE ingest_date = DATE('2026-12-23')\n"
                    "  ) WHERE rn = 1\n"
                    ") AS S\n"
                    "ON T.payment_id = S.payment_id\n"
                    "WHEN MATCHED AND S.updated_at > T.updated_at THEN\n"
                    "  UPDATE SET status = S.status, amount = S.amount, updated_at = S.updated_at\n"
                    "WHEN NOT MATCHED THEN\n"
                    "  INSERT ROW;"
                ),
                "realExample": (
                    "❌ ERRADO: Reprocessar um job batch usando `WRITE_APPEND` na tabela final sem limpar a partição — cada reexecução dobra a receita nos dashboards.\n"
                    "✅ CERTO: Gravar com **`WRITE_TRUNCATE` na partição específica** (`table$20261223`) em cargas batch diárias ou usar **`MERGE` idempotente** em fluxos incrementais/CDC!"
                ),
                "decisionTable": [
                    {"when": "Registros JSON corrompidos travam retries infinitos na pipeline streaming", "pick": "Dead-Letter Topic (Pub/Sub) ou Tagged Output / DLQ (Dataflow)", "avoid": "Ignorar erro silenciosamente ou deixar a pipeline em crash loop"},
                    {"when": "Reprocessar uma partição diária com garantia de idempotência", "pick": "WRITE_TRUNCATE na partição alvo (table$YYYYMMDD) ou MERGE", "avoid": "WRITE_APPEND repetido sem deduplicação"},
                    {"when": "Tabela BigQuery com alta compressão (>2:1) e baixo churn de Time Travel", "pick": "Physical Storage Billing Model no dataset", "avoid": "Manter Logical Billing pagando por bytes descomprimidos"},
                    {"when": "Evolução segura de contratos de eventos entre produtores e consumidores", "pick": "Avro / Protobuf + Pub/Sub Schema Validation", "avoid": "CSV sem cabeçalho ou JSON sem validação de schema"},
                ],
                "glossaryEn": [
                    {"en": "Idempotency", "pt": "Idempotência", "tip": "Aplicar a mesma operação ou evento 1 vez ou N vezes gera exatamente o mesmo estado final."},
                    {"en": "Dead-Letter Queue (DLQ)", "pt": "Fila de mensagens mortas", "tip": "Isola eventos inválidos (poison pills) para análise posterior sem travar o fluxo principal."},
                    {"en": "Physical vs. Logical Billing", "pt": "Cobrança física vs. lógica no BQ", "tip": "Physical cobra bytes comprimidos + time travel/fail-safe; ganha muito em tabelas bem comprimíveis."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: 'Uma pipeline batch diária falhou na metade e precisa ser reexecutada sem gerar linhas duplicadas.' A solução canônica de idempotência no BigQuery é carregar/escrever com **`WRITE_TRUNCATE` mirando o decorador de partição** (`dataset.table$20261223`) ou aplicar `MERGE` — nunca `WRITE_APPEND`!",
                "rule": "⭐ Regra de Ouro 1.3: Erro de payload não derruba pipeline = DLQ · Reprocessamento seguro = Idempotência (MERGE ou WRITE_TRUNCATE por partição) · Schema rígido = Avro/Protobuf!",
            },
        ],
    },

    # =========================================================================
    # SECTION 2: INGESTING AND PROCESSING DATA (26%)
    # =========================================================================
    "pde_ingestao": {
        "sectionBadge": "Seção 2 · 26% da Prova · Ingestão, Pub/Sub, Dataflow, Dataproc & Airflow",
        "hintAudioId": "hint_pde_ingestao",
        "lessons": [
            {
                "audioId": "pde_d2_1",
                "tabLabel": "2.1 Pub/Sub Avançado & Ingestão Direta",
                "headline": "Pub/Sub: Subscriptions diretas (BigQuery/GCS), Ordering Keys, Dead-Letter Topics e Schema Validation",
                "script": (
                    "O **Pub/Sub** é o sistema nervoso de ingestão em tempo real do Google Cloud — e a prova PDE 2026 testa seus recursos nativos que eliminam código desnecessário!\n\n"
                    "Fique afiado nestes 5 recursos do Pub/Sub:\n"
                    "• **BigQuery Subscription & Cloud Storage Subscription:** se você precisa apenas gravar eventos do Pub/Sub diretamente em uma tabela BigQuery ou em arquivos Avro/texto no GCS **SEM transformações complexas**, use a assinatura direta nativa! Zero Dataflow, menor custo e manutenção zero.\n"
                    "• **Ordering Keys:** por padrão o Pub/Sub não garante ordem. Para entregar mensagens em ordem para a mesma entidade (ex.: `account_id`), publique com a mesma `ordering_key`, habilite **Message Ordering** na subscription e publique na **mesma região**.\n"
                    "• **Dead-Letter Topics:** após `max_delivery_attempts` falhas (ex.: 5), o Pub/Sub encaminha automaticamente a mensagem para o tópico de quarentena (atenção: a Service Account do Pub/Sub precisa de permissão Publisher no tópico DLQ e Subscriber na assinatura original!).\n"
                    "• **Schema Validation (Avro/Protobuf):** bloqueia mensagens fora do contrato já no momento da publicação!\n"
                    "• **Exactly-Once Delivery & Message Filtering:** filtragem server-side por atributos evita entregar mensagens irrelevantes ao consumidor; Exactly-Once evita reentregas após ack confirmado (dentro da mesma região)."
                ),
                "codeLang": "Shell · gcloud Pub/Sub BigQuery Subscription + DLQ",
                "codeSnippet": (
                    "# 1. Criar Schema Avro no Pub/Sub e anexar ao tópico (bloqueia payload inválido na entrada)\n"
                    "gcloud pubsub schemas create orders-avro --type=AVRO --definition-file=order.avsc\n"
                    "gcloud pubsub topics create orders-events --schema=orders-avro --message-encoding=JSON\n\n"
                    "# 2. Assinatura direta para BigQuery (sem precisar de Dataflow!) + Dead-Letter Topic\n"
                    "gcloud pubsub subscriptions create orders-to-bq \\\n"
                    "  --topic=orders-events \\\n"
                    "  --bigquery-table=my-proj:bronze.orders_raw \\\n"
                    "  --use-topic-schema \\\n"
                    "  --dead-letter-topic=orders-dlq \\\n"
                    "  --max-delivery-attempts=5"
                ),
                "realExample": (
                    "❌ ERRADO: Subir um job Dataflow 24/7 só para ler mensagens JSON do Pub/Sub e gravá-las intactas em uma tabela Bronze no BigQuery.\n"
                    "✅ CERTO: Usar uma **Pub/Sub BigQuery Subscription** com `--use-topic-schema` e `--dead-letter-topic` — elimina o custo de workers Dataflow e ingere diretamente com escala automática!"
                ),
                "decisionTable": [
                    {"when": "Gravar mensagens do Pub/Sub no BigQuery ou GCS SEM transformações/agregações", "pick": "Pub/Sub BigQuery Subscription ou Cloud Storage Subscription", "avoid": "Subir pipeline Dataflow 24/7 só para copiar 1:1"},
                    {"when": "Garantir ordem cronológica das atualizações de um mesmo cliente/pedido", "pick": "Pub/Sub Ordering Key + publicar no endpoint regional", "avoid": "Confiar na ordem padrão do Pub/Sub ou usar 1 único ordering key global"},
                    {"when": "Um consumidor específico só quer eventos com region='BR'", "pick": "Pub/Sub Subscription Filter (atributos da mensagem)", "avoid": "Criar dezenas de tópicos duplicados ou filtrar só no consumidor pagando tráfego"},
                    {"when": "Evitar que mensagens inválidas travem a entrega para sempre", "pick": "Schema Validation + Dead-Letter Topic (com IAM da SA do Pub/Sub)", "avoid": "Retry infinito sem limite de tentativas"},
                ],
                "glossaryEn": [
                    {"en": "BigQuery Subscription", "pt": "Assinatura direta Pub/Sub → BQ", "tip": "Grava direto no BigQuery usando Storage Write API sem intermediário Dataflow."},
                    {"en": "Ordering Key", "pt": "Chave de ordenação por entidade", "tip": "Mantém ordem por chave; nunca coloque o mesmo valor em todas as mensagens (gargalo!)."},
                    {"en": "Dead-Letter Topic", "pt": "Tópico de mensagens falhas", "tip": "Recebe mensagens após N falhas de ack; exige IAM na Service Account do serviço Pub/Sub."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Duas pegadinhas amadas pela banca: (1) usar uma única `ordering_key` constante limita o throughput (1 MB/s por chave) — use chaves com boa cardinalidade como `customer_id`; (2) para o Dead-Letter Topic funcionar, é obrigatório conceder IAM `pubsub.publisher` no tópico DLQ e `pubsub.subscriber` na assinatura à Service Account gerenciada do Pub/Sub!",
                "rule": "⭐ Regra de Ouro 2.1: Cópia pura Pub/Sub → BQ/GCS = Direct Subscription · Ordem por entidade = Ordering Key · Contrato na borda = Schema Validation · Falhas = Dead-Letter Topic!",
            },
            {
                "audioId": "pde_d2_2",
                "tabLabel": "2.2 Dataflow & Apache Beam (Windows)",
                "headline": "Apache Beam / Dataflow: Windows, Watermarks, Allowed Lateness, Triggers, Side Inputs e Flex Templates",
                "script": (
                    "Se existe um tópico que GARANTE pontos na Seção 2 da PDE, é o modelo de streaming do **Apache Beam no Dataflow**!\n\n"
                    "Domine os 4 tipos de **Windows** (janelas por *Event Time*, nunca apenas *Processing Time*):\n"
                    "• **Fixed Windows:** fatias fixas sem sobreposição (ex.: receita a cada 5 minutos).\n"
                    "• **Sliding Windows:** médias móveis com sobreposição (ex.: janela de 10 minutos atualizada a cada 1 minuto).\n"
                    "• **Session Windows:** agrupa eventos por usuário/chave separados por um período de inatividade (*gap duration*, ex.: 30 min sem cliques).\n"
                    "• **Global Window:** toda a stream em uma única janela (exige Trigger customizado para emitir resultados em streaming).\n\n"
                    "Como o Dataflow lida com **dados atrasados (Late Data)**?\n"
                    "• **Watermark:** estimativa do sistema de que todos os eventos até o instante T já chegaram.\n"
                    "• **Allowed Lateness:** tempo extra após a watermark em que a janela ainda aceita eventos atrasados sem descartá-los!\n"
                    "• **Triggers + AccumulationMode:** `AfterWatermark(early=..., late=...)` permite emitir resultados parciais antecipados e atualizações tardias (`ACCUMULATING` reemite o total atualizado; `DISCARDING` emite apenas o delta).\n\n"
                    "Otimizações obrigatórias no Dataflow: use **`CombinePerKey`** (combiner local antes do shuffle!) em vez de `GroupByKey` + soma; use **Side Inputs** para tabelas pequenas de lookup; ative **Streaming Engine** (streaming) e **Dataflow Shuffle** (batch) para tirar estado/disco dos workers; e empacote jobs parametrizados como **Flex Templates** (Docker no Artifact Registry)."
                ),
                "codeLang": "Python · Apache Beam Windowing & Late Data",
                "codeSnippet": (
                    "import apache_beam as beam\n"
                    "from apache_beam.transforms.window import FixedWindows\n"
                    "from apache_beam.transforms.trigger import (\n"
                    "    AfterWatermark, AfterProcessingTime, AfterCount, AccumulationMode\n"
                    ")\n\n"
                    "windowed_totals = (\n"
                    "    events\n"
                    "    | 'Window5m' >> beam.WindowInto(\n"
                    "        FixedWindows(300),\n"
                    "        trigger=AfterWatermark(\n"
                    "            early=AfterProcessingTime(60),   # prévia a cada 1 min\n"
                    "            late=AfterCount(1)               # reemite cada evento atrasado\n"
                    "        ),\n"
                    "        allowed_lateness=3600,               # aceita atraso de até 1h\n"
                    "        accumulation_mode=AccumulationMode.ACCUMULATING\n"
                    "    )\n"
                    "    | 'SumPerStore' >> beam.CombinePerKey(sum)  # combina antes do shuffle!\n"
                    ")"
                ),
                "realExample": (
                    "❌ ERRADO: Usar `GroupByKey()` seguido de um `ParDo` para somar milhões de eventos da mesma loja — gera hot key na rede e estoura memória do worker.\n"
                    "✅ CERTO: Usar **`CombinePerKey(sum)`** (com `.with_hot_key_fanout(...)` se houver chave super quente) e habilitar **Streaming Engine** para escalar workers rapidamente sem discos gigantes!"
                ),
                "decisionTable": [
                    {"when": "Detectar sessões de navegação do usuário encerradas após 20 min de inatividade", "pick": "Session Windows (gap=20 min) no Apache Beam", "avoid": "Fixed Windows (quebra uma sessão contínua ao meio)"},
                    {"when": "Sensores móveis offline enviam eventos com até 2 horas de atraso", "pick": "allowed_lateness=7200 + AfterWatermark(late=...) + AccumulationMode", "avoid": "Default (descarta eventos após a watermark)"},
                    {"when": "Enriquecer stream de vendas com pequena tabela de taxas de câmbio (<100 MB)", "pick": "Side Input atualizado periodicamente", "avoid": "CoGroupByKey gigante ou consulta HTTP por evento"},
                    {"when": "Permitir que times de negócio disparem pipeline Beam via console/Airflow sem compilar código", "pick": "Dataflow Flex Template (imagem Docker no Artifact Registry)", "avoid": "Clonar repo e rodar python main.py manualmente na máquina local"},
                ],
                "glossaryEn": [
                    {"en": "Watermark", "pt": "Marca d'água temporal", "tip": "Estima até qual event-time os dados estão completos; dispara o fechamento padrão da janela."},
                    {"en": "Allowed Lateness", "pt": "Tolerância de atraso", "tip": "Mantém o estado da janela vivo após a watermark para incorporar dados atrasados."},
                    {"en": "Streaming Engine", "pt": "Motor de estado gerenciado", "tip": "Move shuffle e estado para fora das VMs workers, reduzindo CPU/disco e acelerando autoscaling."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se a questão diz que eventos móveis chegam 45 minutos atrasados e estão sendo **silenciosamente descartados** pelo Dataflow, a causa é **`allowed_lateness = 0` (padrão)**! Configure `allowed_lateness` suficiente e um late trigger (`AfterWatermark(late=...)`)!",
                "rule": "⭐ Regra de Ouro 2.2: Inatividade = Session Window · Média móvel = Sliding · Atrasados = allowed_lateness + late trigger · Agregação eficiente = CombinePerKey + Streaming Engine!",
            },
            {
                "audioId": "pde_d2_3",
                "tabLabel": "2.3 Dataproc, Airflow & Dataform",
                "headline": "Dataproc (GCS + Serverless + EFM), Managed Service for Apache Airflow (Composer) e Dataform SQLX",
                "script": (
                    "Além do Dataflow, a Seção 2 cobra três engrenagens essenciais de processamento e orquestração no Google Cloud:\n\n"
                    "• **Dataproc (Apache Spark/Hadoop):** regra #1 na nuvem — **desacople computação de armazenamento!** Guarde dados no **Cloud Storage (`gs://`)**, NUNCA no HDFS local dos nós, para poder usar **clusters efêmeros (job-scoped)** ou **Dataproc Serverless for Spark** (zero gestão de cluster!). Em clusters Dataproc que usam **Secondary Workers (Spot/Preemptible)** para cortar custos, habilite **Enhanced Flexibility Mode (EFM)** para que o shuffle fique nos primary workers e uma preempção não force o job inteiro a recomeçar.\n"
                    "• **Managed Service for Apache Airflow (antigo Cloud Composer):** orquestrador gerenciado baseado em DAGs Python para fluxos complexos **multi-serviço** (disparar Dataproc → esperar arquivo no GCS → rodar Dataflow → validar no Dataplex → notificar Slack). Atenção: Airflow **orquestra** tarefas, nunca processa gigabytes na memória do worker Airflow!\n"
                    "• **Dataform:** ferramenta gerenciada e nativa do **BigQuery** para engenharia de dados **SQL-first (ELT)** usando arquivos `.sqlx` versionados em Git, com grafo automático de dependências (`${ref('...')}`), tabelas **incrementais**, documentação e **assertions** de qualidade de dados!"
                ),
                "codeLang": "SQLX · Dataform Incremental Table + Assertion",
                "codeSnippet": (
                    "config {\n"
                    "  type: \"incremental\",\n"
                    "  schema: \"silver\",\n"
                    "  uniqueKey: [\"order_id\"],\n"
                    "  bigquery: {\n"
                    "    partitionBy: \"DATE(order_ts)\",\n"
                    "    clusterBy: [\"region\", \"status\"]\n"
                    "  },\n"
                    "  assertions: {\n"
                    "    uniqueKey: [\"order_id\"],\n"
                    "    nonNull: [\"order_id\", \"order_ts\", \"amount_usd\"]\n"
                    "  }\n"
                    "}\n\n"
                    "SELECT order_id, order_ts, region, status, amount_usd\n"
                    "FROM ${ref(\"bronze\", \"orders_raw\")}\n"
                    "${ when(incremental(), `WHERE order_ts > (SELECT MAX(order_ts) FROM ${self()})`) }"
                ),
                "realExample": (
                    "❌ ERRADO: Manter um cluster Dataproc ligado 24/7 com dados gravados no HDFS local e escrever um DAG no Airflow que baixa 50 GB para o worker Pandas processar.\n"
                    "✅ CERTO: Mover os dados para o **Cloud Storage**, rodar Spark via **Dataproc Serverless** (ou cluster efêmero com EFM + Spot workers) e usar o **Managed Service for Apache Airflow** apenas com operadores leves (`DataprocCreateBatchOperator`, `BigQueryInsertJobOperator`)!"
                ),
                "decisionTable": [
                    {"when": "Transformações 100% SQL dentro do BigQuery com Git, dependências e testes", "pick": "Dataform (SQLX incremental + assertions)", "avoid": "Subir ambiente Managed Airflow caro só para rodar 10 queries SQL no BQ"},
                    {"when": "Orquestrar fluxo complexo entre GCS, Dataproc, Dataflow, BigQuery e APIs externas", "pick": "Managed Service for Apache Airflow (antigo Cloud Composer)", "avoid": "Cron jobs em VM ou processar dados pesados dentro do PythonOperator"},
                    {"when": "Reduzir custo de batch PySpark no Dataproc sem perder dados ao desligar", "pick": "Armazenar no GCS + Dataproc Serverless (ou cluster efêmero + Spot + EFM)", "avoid": "Cluster persistente 24/7 armazenando tabelas no HDFS"},
                    {"when": "Orquestração serverless leve de chamadas HTTP/APIs de curta duração", "pick": "Cloud Workflows + Cloud Scheduler", "avoid": "Cluster Airflow completo só para encadear 3 webhooks"},
                ],
                "glossaryEn": [
                    {"en": "Managed Service for Apache Airflow", "pt": "Antigo Cloud Composer", "tip": "Orquestrador gerenciado de DAGs Python — delegue o trabalho pesado a BigQuery/Dataflow/Dataproc."},
                    {"en": "Dataform", "pt": "ELT SQL gerenciado no BigQuery", "tip": "Alternativa nativa ao dbt dentro do BigQuery: SQLX, incremental merges, Git e assertions."},
                    {"en": "Enhanced Flexibility Mode (EFM)", "pt": "Modo de shuffle resiliente no Dataproc", "tip": "Mantém dados de shuffle nos primary workers para tolerar perda de Spot/secondary workers."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se o enunciado diz que um time de analistas SQL quer gerenciar 80 transformações encadeadas **somente dentro do BigQuery**, com controle de versão Git, testes de chave única (`assertions`) e custo operacional mínimo → escolha **Dataform**, não Airflow nem Dataflow!",
                "rule": "⭐ Regra de Ouro 2.3: Dataproc = GCS (zero HDFS) + Serverless/Efêmero + EFM · Multi-sistema DAGs = Managed Airflow · ELT 100% SQL no BigQuery = Dataform!",
            },
        ],
    },

    # =========================================================================
    # SECTION 3: STORING DATA & QUERY OPTIMIZATION (22%)
    # =========================================================================
    "pde_storage": {
        "sectionBadge": "Seção 3 · 22% da Prova · BigQuery, Bigtable, Spanner, AlloyDB & GCS",
        "hintAudioId": "hint_pde_storage",
        "lessons": [
            {
                "audioId": "pde_d3_1",
                "tabLabel": "3.1 BigQuery: Partição, Cluster & Slots",
                "headline": "Arquitetura colunar do BigQuery: Partitioning, Clustering, Materialized Views, BI Engine e Editions Slots",
                "script": (
                    "O **BigQuery** é o coração da PDE: armazena dados em formato colunar (**Capacitor**) separado do motor de execução (**Dremel**).\n\n"
                    "Domine os 5 aceleradores de custo e performance do BigQuery:\n"
                    "• **Partitioning (Particionamento):** divide a tabela em segmentos independentes por **Time-unit** (`DATE`/`TIMESTAMP`), **Ingestion time** (`_PARTITIONTIME`) ou **Integer range** (até 10.000 partições). Ative `require_partition_filter = TRUE` para bloquear queries sem filtro de partição!\n"
                    "• **Clustering (Clusterização):** ordena os blocos de dados dentro de cada partição por **até 4 colunas** (em ordem decrescente de frequência de filtro!). Excelente para filtros de alta cardinalidade (`customer_id`, `country`, `event_type`) e `GROUP BY`.\n"
                    "• **Materialized Views:** pré-calculam agregações (`SUM`, `COUNT`, `AVG`) com **auto-refresh** e **Smart Tuning** (o BigQuery redireciona automaticamente queries feitas na tabela base para a view materializada!).\n"
                    "• **BI Engine:** camada de cache em memória para dashboards (Looker/Looker Studio) responderem em **sub-segundo**.\n"
                    "• **Ingestão & Preço de Computação:** use **BigQuery Storage Write API** para streaming de alto throughput com **exactly-once** (mais barata e rápida que a Legacy Streaming API `insertAll`). Em computação, escolha **On-demand** (por TiB escaneado) para cargas esporádicas ou **BigQuery Editions (Standard/Enterprise/Enterprise Plus)** com **autoscaling slots** (e baseline opcional) para previsibilidade e alto volume!"
                ),
                "codeLang": "SQL · BigQuery Partition + Cluster + Materialized View",
                "codeSnippet": (
                    "CREATE TABLE `gold.clickstream` (\n"
                    "  event_ts TIMESTAMP,\n"
                    "  country STRING,\n"
                    "  customer_id STRING,\n"
                    "  page_path STRING,\n"
                    "  revenue NUMERIC\n"
                    ")\n"
                    "PARTITION BY DATE(event_ts)\n"
                    "CLUSTER BY country, customer_id\n"
                    "OPTIONS (\n"
                    "  partition_expiration_days = 365,\n"
                    "  require_partition_filter = TRUE\n"
                    ");\n\n"
                    "-- Materialized View: auto-refresh + Smart Tuning para dashboards executivos\n"
                    "CREATE MATERIALIZED VIEW `gold.mv_daily_country_rev`\n"
                    "PARTITION BY event_date\n"
                    "AS SELECT DATE(event_ts) AS event_date, country, SUM(revenue) AS total_rev\n"
                    "FROM `gold.clickstream` GROUP BY 1, 2;"
                ),
                "realExample": (
                    "❌ ERRADO: Particionar uma tabela por `customer_id` (milhões de clientes estouram o limite de 10.000 partições!) ou usar a Legacy Streaming API (`tabledata.insertAll`) quando precisa de exactly-once e menor custo.\n"
                    "✅ CERTO: **Particionar por `DATE(event_ts)`** com `require_partition_filter = TRUE`, **Clusterizar por `(country, customer_id)`** e ingerir streaming via **BigQuery Storage Write API**!"
                ),
                "decisionTable": [
                    {"when": "Queries filtram sempre por data E por tenant_id/country (alta cardinalidade)", "pick": "PARTITION BY DATE(ts) + CLUSTER BY tenant_id, country", "avoid": "Integer-range partitioning em milhões de tenants"},
                    {"when": "Impedir analistas de escanearem 5 anos inteiros por acidente", "pick": "OPTIONS(require_partition_filter = TRUE) + maximum_bytes_billed", "avoid": "Apenas pedir no Slack para lembrarem do WHERE"},
                    {"when": "Dashboards repetitivos com latência sub-segundo sobre dados agregados", "pick": "Materialized Views + BigQuery BI Engine", "avoid": "Rodar GROUP BY bruto sobre 50 TB a cada clique no dashboard"},
                    {"when": "Volume alto e contínuo de queries com orçamento previsível e picos", "pick": "BigQuery Editions com Autoscaling Slots (Enterprise)", "avoid": "On-demand ilimitado sem controle de custo"},
                ],
                "glossaryEn": [
                    {"en": "Partition Pruning", "pt": "Poda de partições", "tip": "BigQuery lê só as partições filtradas no WHERE (evite aplicar funções na coluna particionada!)."},
                    {"en": "Storage Write API", "pt": "API moderna de escrita BQ", "tip": "Suporta exatamente-uma-vez (exactly-once), gRPC de alta vazão e menor custo que insertAll."},
                    {"en": "BigQuery Editions", "pt": "Modelo de capacidade por Slots", "tip": "Standard, Enterprise e Enterprise Plus com autoscaling de slots sob demanda."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Filtrar `WHERE EXTRACT(YEAR FROM event_ts) = 2026` ou `WHERE TIMESTAMP_TRUNC(...)` pode **impedir o partition pruning** em colunas particionadas! Sempre compare diretamente a coluna (`WHERE event_ts >= '2026-01-01' AND event_ts < '2027-01-01'`) — e lembre que `LIMIT 10` em `SELECT *` **NÃO reduz** os bytes cobrados no modo On-Demand!",
                "rule": "⭐ Regra de Ouro 3.1: Data = Partition · Até 4 filtros de alta cardinalidade = Cluster · Sub-segundo = MV + BI Engine · Streaming moderno = Storage Write API!",
            },
            {
                "audioId": "pde_d3_2",
                "tabLabel": "3.2 Otimização SQL & Modelagem Nested",
                "headline": "Performance SQL no BigQuery: STRUCT/ARRAY, evitando SELECT *, Cross Joins, Skew e Time Travel",
                "script": (
                    "Mesmo uma tabela bem particionada vira um desastre de performance e custo se as consultas SQL violarem as boas práticas de motores colunares distribuídos.\n\n"
                    "Regras de ouro de SQL Optimization no BigQuery:\n"
                    "• **Nunca use `SELECT *`:** em armazenamento colunar, cada coluna extra lida multiplica os bytes escaneados! Use apenas as colunas necessárias (ou `SELECT * EXCEPT(...)` só se realmente precisa da maioria). E lembre: **`LIMIT` não reduz bytes escaneados**!\n"
                    "• **Desnormalize com `STRUCT` e `ARRAY` (Nested & Repeated):** em vez de fazer um `JOIN` caro toda hora entre `orders` (1 bilhão de linhas) e `order_items` (5 bilhões), armazene `items` como um **`ARRAY<STRUCT<...>>`** dentro de `orders`! Isso elimina shuffles distribuídos mantendo armazenamento eficiente, consultado via `UNNEST(items)`.\n"
                    "• **Combata Data Skew & Join Explosivo:** no **Query Execution Graph**, se um único worker leva 95% do tempo (Max >> Avg), há **skew** (ex.: milhões de registros com `user_id = NULL` ou `'unknown'` indo para o mesmo shard no `JOIN`/`GROUP BY`). Filtre nulos/chaves inválidas antes do `JOIN`, coloque a **maior tabela à esquerda** no `JOIN`, e evite `CROSS JOIN` / `ORDER BY` sem `LIMIT` no meio da query.\n"
                    "• **Funções aproximadas e recuperação:** use `APPROX_COUNT_DISTINCT()` (HyperLogLog++) quando 1% de erro é aceitável (muito mais rápido que `COUNT(DISTINCT)` exato), e **Time Travel (`FOR SYSTEM_TIME AS OF`)** para recuperar dados deletados acidentalmente nos últimos 7 dias (padrão)!"
                ),
                "codeLang": "SQL · BigQuery Nested STRUCT/ARRAY + Time Travel",
                "codeSnippet": (
                    "-- Modelagem Nested & Repeated: zero JOIN entre pedido e itens!\n"
                    "SELECT\n"
                    "  o.order_id,\n"
                    "  o.customer.tier AS customer_tier,\n"
                    "  SUM(item.qty * item.unit_price) AS order_total,\n"
                    "  APPROX_COUNT_DISTINCT(o.customer.id) AS approx_buyers\n"
                    "FROM `gold.orders_nested` AS o,\n"
                    "  UNNEST(o.items) AS item\n"
                    "WHERE o.order_date BETWEEN '2026-12-01' AND '2026-12-23'\n"
                    "GROUP BY 1, 2;\n\n"
                    "-- Recuperar tabela após DELETE acidental há 2 horas usando Time Travel:\n"
                    "CREATE OR REPLACE TABLE `gold.orders_restored` AS\n"
                    "SELECT * FROM `gold.orders_nested`\n"
                    "FOR SYSTEM_TIME AS OF TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 2 HOUR);"
                ),
                "realExample": (
                    "❌ ERRADO: Executar `SELECT * FROM huge_table LIMIT 100` para espiar dados, ou deixar `user_id IS NULL` entrar em um `JOIN` entre duas tabelas de 10 bilhões de linhas (gerando explosão cartesiana e erro `Resources exceeded during query execution`).\n"
                    "✅ CERTO: Usar o **Preview** gratuito da tabela (sem rodar query), filtrar `WHERE user_id IS NOT NULL` antes do `JOIN`, e modelar relações 1:N frequentes como **`ARRAY<STRUCT>`**!"
                ),
                "decisionTable": [
                    {"when": "JOIN frequente entre Orders (1B) e Order_Items (5B) está lento e consumindo slots", "pick": "Desnormalizar como ARRAY<STRUCT> (Nested & Repeated) + UNNEST", "avoid": "Manter 3FN estrita com JOIN distribuído em toda consulta"},
                    {"when": "Execution Graph mostra Max time 100x maior que Avg time em um JOIN", "pick": "Investigar Data Skew (filtrar NULL/chaves quentes antes do JOIN)", "avoid": "Apenas aumentar slots esperando resolver skew de 1 chave"},
                    {"when": "Alguém executou DELETE sem WHERE há 3 horas no BigQuery", "pick": "Time Travel (FOR SYSTEM_TIME AS OF) dentro da janela de 2–7 dias", "avoid": "Reprocessar 5 anos de histórico do zero"},
                    {"when": "Precisa contar visitantes únicos em 50 bilhões de eventos com margem <1%", "pick": "APPROX_COUNT_DISTINCT() (HyperLogLog++)", "avoid": "COUNT(DISTINCT user_id) exato estourando shuffle"},
                ],
                "glossaryEn": [
                    {"en": "Nested & Repeated (STRUCT/ARRAY)", "pt": "Colunas aninhadas e repetidas", "tip": "Pré-faz o JOIN no armazenamento colunar — elimina shuffle de rede no BigQuery."},
                    {"en": "Data Skew", "pt": "Desbalanceamento de partição/chave", "tip": "Uma chave (como NULL) concentra quase todos os dados em 1 único worker no shuffle."},
                    {"en": "Time Travel", "pt": "Viagem no tempo (até 7 dias)", "tip": "Consulta estado passado da tabela via FOR SYSTEM_TIME AS OF; após isso há Fail-safe (7d, suporte)."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se uma query com `ORDER BY` gigante sem `LIMIT` falha com `Resources exceeded during query execution`, é porque a ordenação global força todos os dados para um único nó! Remova `ORDER BY` de subqueries intermediárias e só ordene no resultado final com `LIMIT`!",
                "rule": "⭐ Regra de Ouro 3.2: Zero SELECT * · 1:N quente = ARRAY<STRUCT> + UNNEST · Max >> Avg no plano = Data Skew · Delete acidental <7d = Time Travel!",
            },
            {
                "audioId": "pde_d3_3",
                "tabLabel": "3.3 Bigtable, Spanner, AlloyDB & GCS",
                "headline": "Escolhendo o banco operacional certo: Cloud Bigtable (Row Keys), Cloud Spanner, AlloyDB, Cloud SQL e GCS",
                "script": (
                    "A Seção 3 cobra com precisão cirúrgica quando escolher cada serviço de armazenamento do Google Cloud — especialmente **Cloud Bigtable** e **Cloud Spanner**!\n\n"
                    "• **Cloud Bigtable (NoSQL Wide-Column, API HBase):** para volumes massivos (**TB a PB**), séries temporais, IoT, telemetria, AdTech e Feature Store online com **latência < 10 ms** e milhões de ops/s. **NÃO suporta SQL nem transações multi-linha!** O segredo nº 1 da prova é o **Row Key Design**: NUNCA comece a row key com timestamp crescente, ID sequencial ou domínio fixo (`com.google`) — isso envia todas as escritas para o mesmo nó (**hotspotting**)! Prefira **`entity_id#reversed_timestamp`** (ex.: `sensor42#9999998299`), salting ou domínio invertido, e prefira tabelas **tall and narrow** (1 evento por linha) em vez de short and wide. Para isolar analytics (Batch/Dataflow) de tráfego online, use **replicação com 2 clusters e App Profiles separados**!\n"
                    "• **Cloud Spanner (NewSQL globalmente distribuído):** único banco relacional com **escala horizontal ilimitada + consistência externa forte (ACID global via TrueTime)**. Use **Interleaved Tables (`INTERLEAVE IN PARENT`)** para co-localizar linhas filhas com o pai no mesmo split e **evite chaves primárias monotônicas** (use UUIDv4 ou **Bit-Reversed Sequences**).\n"
                    "• **AlloyDB vs. Cloud SQL:** **Cloud SQL** para bancos relacionais regionais padrão (MySQL/Postgres/SQL Server até dezenas de TB). **AlloyDB for PostgreSQL** para cargas PostgreSQL de altíssima performance e **HTAP** (transacional + analítico rápido com **Columnar Engine** integrada).\n"
                    "• **Cloud Storage (GCS):** objetos/Data Lake com classes **Standard / Nearline (30d) / Coldline (90d) / Archive (365d)** ou **Autoclass** automático quando o padrão de acesso é imprevisível."
                ),
                "codeLang": "SQL & Python · Bigtable Row Key + Spanner Interleaving",
                "codeSnippet": (
                    "# Cloud Bigtable: evitando hotspot em séries temporais IoT!\n"
                    "# RUIM: f\"{epoch_ts}#{device_id}\" -> TODAS as escritas batem no último tablet!\n"
                    "# BOM:  entidade de alta cardinalidade primeiro + timestamp invertido (mais recente no topo)\n"
                    "MAX_TS = 9999999999\n"
                    "row_key = f\"{device_id}#{MAX_TS - int(event_epoch_sec):010d}\"\n\n"
                    "-- Cloud Spanner: evitar hotspot com UUID/Bit-Reversed + co-localizar filhos (Interleaved)\n"
                    "CREATE TABLE Orders (\n"
                    "  order_id STRING(36) NOT NULL,  -- UUIDv4 evita hotspot sequencial!\n"
                    "  customer_id STRING(36) NOT NULL,\n"
                    "  created_at TIMESTAMP\n"
                    ") PRIMARY KEY (order_id);\n\n"
                    "CREATE TABLE OrderItems (\n"
                    "  order_id STRING(36) NOT NULL,\n"
                    "  item_seq INT64 NOT NULL,\n"
                    "  sku STRING(64)\n"
                    ") PRIMARY KEY (order_id, item_seq),\n"
                    "  INTERLEAVE IN PARENT Orders ON DELETE CASCADE;"
                ),
                "realExample": (
                    "❌ ERRADO: Usar Cloud Bigtable para um sistema financeiro global que exige `JOIN` SQL e transações ACID multi-conta, ou usar `AUTO_INCREMENT` como chave primária em uma tabela de alta escrita no Cloud Spanner.\n"
                    "✅ CERTO: Usar **Cloud Spanner** com **UUIDv4 / Bit-Reversed Sequence** e **Interleaved Tables** para transações globais ACID, e reservar o **Cloud Bigtable** (com row key `device#rev_ts` + App Profiles isolados) para séries temporais IoT/telemetria em petabytes!"
                ),
                "decisionTable": [
                    {"when": "Séries temporais IoT/telemetria/AdTech (TB–PB), <10ms, sem SQL/JOIN", "pick": "Cloud Bigtable (row key: entity#rev_ts, tall-narrow)", "avoid": "BigQuery (latência alta para ponto) ou Cloud SQL (não escala a PB)"},
                    {"when": "Banco transacional SQL globalmente distribuído com consistência ACID forte", "pick": "Cloud Spanner (UUIDv4/bit-reversed PK + Interleaved Tables)", "avoid": "Cloud SQL regional ou Bigtable (sem ACID multi-linha)"},
                    {"when": "PostgreSQL crítico exigindo 4x+ performance OLTP + relatórios HTAP rápidos", "pick": "AlloyDB for PostgreSQL (com Columnar Engine)", "avoid": "Migrar app PostgreSQL complexo para NoSQL"},
                    {"when": "Arquivos no GCS com padrão de acesso imprevisível para reduzir custo", "pick": "Cloud Storage Autoclass", "avoid": "Mover manualmente para Archive pagando taxa de leitura precoce"},
                ],
                "glossaryEn": [
                    {"en": "Hotspotting", "pt": "Sobrecarga em um único nó/tablet", "tip": "Causado por chaves monotônicas (timestamp/sequencial) no Bigtable e no Spanner."},
                    {"en": "Tall-Narrow Table", "pt": "Tabela alta e estreita (Bigtable)", "tip": "1 evento por linha em vez de milhares de colunas por linha; facilita scans e evita limite de tamanho."},
                    {"en": "Interleaved Tables", "pt": "Tabelas intercaladas no Spanner", "tip": "Armazena linhas filhas fisicamente junto ao pai para acelerar JOINs hierárquicos."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: O **Key Visualizer** do Cloud Bigtable mostra uma **linha diagonal brilhante** atravessando o gráfico ao longo do tempo! O que isso significa na prova? **Row Key monotônica** (como timestamp no início ou ID sequencial) concentrando todo o tráfego em um único tablet por vez! Solução: redesenhar a row key colocando um prefixo bem distribuído (ou salting) antes do timestamp!",
                "rule": "⭐ Regra de Ouro 3.3: IoT/PB/<10ms sem SQL = Bigtable (entity#rev_ts) · ACID SQL Global = Spanner (UUID + Interleave) · Postgres HTAP = AlloyDB · Lake frio imprevisível = GCS Autoclass!",
            },
        ],
    },

    # =========================================================================
    # SECTION 4: PREPARING, ANALYZING & GOVERNING DATA (30% — LARGEST!)
    # =========================================================================
    "pde_analise_gov": {
        "sectionBadge": "Seção 4 · 30% da Prova (MAIOR PESO!) · Análise, IA, Dataplex & Governança",
        "hintAudioId": "hint_pde_analise_gov",
        "lessons": [
            {
                "audioId": "pde_d4_1",
                "tabLabel": "4.1 BigQuery ML, GenAI & Looker",
                "headline": "BigQuery ML, GenAI & Vector Search em SQL e a diferença estratégica entre Looker e Looker Studio",
                "script": (
                    "A Seção 4 vale **30% da prova** (maior peso do exame PDE 2026!) e conecta engenharia de dados ao consumo inteligente por **BI, ML e IA Generativa**.\n\n"
                    "• **BigQuery ML (BQML):** capacita times SQL a treinar modelos (`LOGISTIC_REG`, `BOOSTED_TREE_CLASSIFIER`, `ARIMA_PLUS`, `KMEANS`) sem tirar os dados do warehouse! Use `TRANSFORM(...)` para embutir normalização e evitar skew.\n"
                    "• **GenAI & Vector Search no BigQuery:** crie um **Remote Model** conectado ao Gemini (`REMOTE WITH CONNECTION`) para resumir/classificar milhões de textos em SQL via **`ML.GENERATE_TEXT`**; e gere vetores com **`ML.GENERATE_EMBEDDING`** + **`CREATE VECTOR INDEX`** + **`VECTOR_SEARCH`** para busca semântica e RAG analítico diretamente nas tabelas corporativas!\n"
                    "• **Looker vs. Looker Studio:**\n"
                    "  – **Looker (com LookML):** escolha SEMPRE quando a questão mencionar **camada semântica governada (Single Source of Truth)**, controle de versão **Git**, reutilização de métricas padronizadas entre equipes, **Persistent Derived Tables (PDTs)**, **Aggregate Awareness** (custo/velocidade) ou **Embedded Analytics** com segurança por tenant.\n"
                    "  – **Looker Studio:** dashboards rápidos, gratuitos/self-service para visualizações ad-hoc e relatórios executivos leves (acelerados pelo **BigQuery BI Engine**)."
                ),
                "codeLang": "SQL · BigQuery Vector Search + ML.GENERATE_TEXT",
                "codeSnippet": (
                    "-- 1. Modelo remoto para gerar embeddings e buscar tickets similares em SQL\n"
                    "CREATE OR REPLACE MODEL `ai_ops.embed_model`\n"
                    "REMOTE WITH CONNECTION `us.vertex_conn`\n"
                    "OPTIONS (ENDPOINT = 'text-embedding-005');\n\n"
                    "-- 2. Índice vetorial + busca semântica (RAG analítico direto no BigQuery!)\n"
                    "CREATE VECTOR INDEX idx_kb_vec ON `ai_ops.kb_embeddings`(embedding)\n"
                    "OPTIONS (index_type = 'IVF', distance_type = 'COSINE');\n\n"
                    "SELECT base.doc_id, base.title, distance\n"
                    "FROM VECTOR_SEARCH(\n"
                    "  TABLE `ai_ops.kb_embeddings`, 'embedding',\n"
                    "  (SELECT ml_generate_embedding_result AS q_vec\n"
                    "   FROM ML.GENERATE_EMBEDDING(MODEL `ai_ops.embed_model`,\n"
                    "     (SELECT 'Bigtable hotspotting mitigation' AS content))),\n"
                    "  top_k => 5\n"
                    ");"
                ),
                "realExample": (
                    "❌ ERRADO: Três departamentos criam dashboards separados no Looker Studio com fórmulas SQL diferentes para 'Receita Líquida', gerando números conflitantes na reunião do conselho.\n"
                    "✅ CERTO: Centralizar as definições de métricas em um projeto **LookML no Looker** (versionado em Git) para garantir uma **única fonte da verdade governada**, conectada ao BigQuery com **BI Engine**!"
                ),
                "decisionTable": [
                    {"when": "Métricas corporativas consistentes, camada semântica versionada em Git e BI embarcado", "pick": "Looker (LookML + Aggregate Awareness + PDTs)", "avoid": "SQL duplicado em dezenas de planilhas/dashboards soltos"},
                    {"when": "Classificar/extrair JSON de 1 milhão de textos no BigQuery usando Gemini via SQL", "pick": "BigQuery ML Remote Model + ML.GENERATE_TEXT", "avoid": "Exportar para CSV e chamar API em loop de VM"},
                    {"when": "Busca semântica sobre descrições/documentos já armazenados no BigQuery", "pick": "ML.GENERATE_EMBEDDING + CREATE VECTOR INDEX + VECTOR_SEARCH", "avoid": "LIKE '%palavra%' em texto longo"},
                    {"when": "Dashboard ad-hoc rápido e gratuito sobre uma tabela BigQuery já curada", "pick": "Looker Studio + BigQuery BI Engine", "avoid": "Implantar infraestrutura complexa sem necessidade de LookML"},
                ],
                "glossaryEn": [
                    {"en": "LookML Semantic Layer", "pt": "Camada semântica do Looker", "tip": "Define métricas, joins e dimensões uma única vez em código versionado no Git."},
                    {"en": "VECTOR_SEARCH", "pt": "Busca vetorial nativa no BigQuery", "tip": "Encontra registros semanticamente semelhantes em escala usando índices IVF/TreeAH."},
                    {"en": "Remote Model (BQML)", "pt": "Modelo remoto Vertex/Gemini no BQ", "tip": "Conecta o BigQuery a modelos Gemini/Embedding via Cloud Resource Connection."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: 'Diferentes times de negócios reportam valores divergentes para o mesmo KPI porque cada analista escreve seu próprio SQL.' Essa frase é o gatilho nº 1 da prova para escolher **Looker com camada semântica LookML** (e NÃO apenas criar outra tabela ou dashboard no Looker Studio)!",
                "rule": "⭐ Regra de Ouro 4.1: KPI governado & Git = Looker (LookML) · GenAI/Embeddings em SQL = BigQuery Remote Model + ML.GENERATE_TEXT / VECTOR_SEARCH!",
            },
            {
                "audioId": "pde_d4_2",
                "tabLabel": "4.2 Dataplex, Linhagem & Data Quality",
                "headline": "Dataplex Universal Catalog (Knowledge Catalog): descoberta, Data Lineage, Auto Data Quality e Data Profiling",
                "script": (
                    "Governança de dados em escala é o coração moderno da PDE 2026, e o protagonista absoluto é o **Dataplex Universal Catalog** (também referido como *Knowledge Catalog*).\n\n"
                    "Memorize as 4 super-habilidades do Dataplex que aparecem diretamente nas questões:\n"
                    "• **Descoberta & Metadados Corporativos (Aspects/Entry Groups):** cataloga automaticamente tabelas do BigQuery, buckets do Cloud Storage, tabelas BigLake e ativos multi-nuvem, permitindo busca centralizada e metadados de negócio (dono do dado, nível de sensibilidade, SLA).\n"
                    "• **Data Lineage (Linhagem Automática):** rastreia visualmente e via API **de onde veio cada tabela e para onde ela vai** — cobrindo jobs do BigQuery, Dataflow, Dataproc, Managed Service for Apache Airflow (Composer) e Dataform! Fundamental para análise de impacto antes de alterar uma coluna e para auditoria regulatória.\n"
                    "• **Auto Data Quality (Qualidade Automatizada):** executa regras declarativas (não-nulo, unicidade, faixa numérica, regex, SQL customizado) sob demanda ou agendadas, publica resultados no BigQuery, gera métricas no **Cloud Monitoring** e dispara alertas se a qualidade cair abaixo do limiar!\n"
                    "• **Auto Data Profiling:** analisa automaticamente distribuições, valores nulos, mínimos/máximos e até **sugere regras de Auto Data Quality** sem precisar escrever tudo na mão!"
                ),
                "codeLang": "YAML · Dataplex Auto Data Quality Rules",
                "codeSnippet": (
                    "# Especificação declarativa de Dataplex Auto Data Quality para tabela Silver\n"
                    "rules:\n"
                    "  - column: order_id\n"
                    "    dimension: COMPLETENESS\n"
                    "    nonNullExpectation: {}\n"
                    "  - column: order_id\n"
                    "    dimension: UNIQUENESS\n"
                    "    uniquenessExpectation: {}\n"
                    "  - column: amount_usd\n"
                    "    dimension: VALIDITY\n"
                    "    rangeExpectation:\n"
                    "      minValue: \"0.01\"\n"
                    "      maxValue: \"1000000\"\n"
                    "  - dimension: INTEGRITY\n"
                    "    sqlAssertion:\n"
                    "      sqlStatement: |\n"
                    "        SELECT * FROM ${data()} WHERE shipped_at < created_at"
                ),
                "realExample": (
                    "❌ ERRADO: Manter planilhas manuais de documentação de tabelas e só descobrir que uma coluna ficou 40% nula quando o CFO reclama do dashboard na segunda-feira.\n"
                    "✅ CERTO: Habilitar **Dataplex Data Lineage** (rastreio automático), rodar **Auto Data Profiling** para mapear anomalias e agendar **Dataplex Auto Data Quality** com alertas no Cloud Monitoring antes de promover dados para a camada Gold!"
                ),
                "decisionTable": [
                    {"when": "Descobrir quais dashboards e pipelines quebrarão se uma coluna da tabela Silver mudar", "pick": "Dataplex Data Lineage (análise de impacto automática)", "avoid": "Procurar manualmente o nome da coluna em dezenas de repositórios"},
                    {"when": "Validar nulidade, unicidade e regras SQL com alertas sem manter infraestrutura própria", "pick": "Dataplex Auto Data Quality + alertas no Cloud Monitoring", "avoid": "Script cron em VM Compute Engine rodando queries avulsas"},
                    {"when": "Entender rapidamente o perfil estatístico de novas tabelas e gerar regras iniciais", "pick": "Dataplex Auto Data Profiling", "avoid": "Escrever manualmente dezenas de SELECT MIN/MAX/COUNT NULL"},
                    {"when": "Compartilhar datasets curados com parceiros externos sem copiar dados", "pick": "BigQuery Sharing (antigo Analytics Hub)", "avoid": "Exportar CSV diário para bucket público ou SFTP"},
                ],
                "glossaryEn": [
                    {"en": "Dataplex Universal Catalog", "pt": "Catálogo unificado de governança", "tip": "Centraliza descoberta, aspectos/tags, linhagem, profiling e Auto Data Quality no GCP."},
                    {"en": "Data Lineage", "pt": "Linhagem de dados ponta a ponta", "tip": "Mostra origem, transformações intermediárias e consumidores finais automaticamente."},
                    {"en": "BigQuery Sharing (Analytics Hub)", "pt": "Troca segura de datasets", "tip": "Publica/assina dados em tempo real sem duplicar armazenamento (o assinante paga só as queries)."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Quando uma questão pede para **compartilhar um dataset curado com clientes ou outras unidades de negócio SEM copiar os dados** (e cobrando as consultas no projeto do consumidor), escolha **BigQuery Sharing (antigo Analytics Hub)**! Para rastrear origem/destino de colunas entre BigQuery, Dataflow e Composer, escolha **Dataplex Data Lineage**!",
                "rule": "⭐ Regra de Ouro 4.2: Impacto/rastreabilidade = Dataplex Data Lineage · Regras/alertas de qualidade = Dataplex Auto Data Quality · Compartilhar sem copiar = BigQuery Sharing!",
            },
            {
                "audioId": "pde_d4_3",
                "tabLabel": "4.3 Segurança, DLP, RLS/CLS & Observabilidade",
                "headline": "Blindagem total de dados: Sensitive Data Protection (DLP), Authorized Views, RLS, Policy Tags, Dynamic Masking, VPC-SC e CMEK",
                "script": (
                    "Segurança, privacidade e observabilidade operacional completam os 30% da Seção 4 — e quase TODA prova PDE traz pelo menos 5 questões combinando estes controles!\n\n"
                    "Saiba exatamente qual controle resolve cada requisito de segurança no BigQuery e nas pipelines:\n"
                    "• **Sensitive Data Protection (antigo Cloud DLP):** descobre e desidentifica PII (CPF, SSN, cartões, e-mails) em streaming (Dataflow) ou batch (GCS/BigQuery). Use **Redação/Mascaramento** se o valor não precisa ser ligado, ou **CryptoDeterministic / Format-Preserving Encryption (FPE)** quando precisa **manter JOINs/contagens consistentes** por cliente sem expor o valor real!\n"
                    "• **Authorized Views & Authorized Datasets:** compartilham resultados filtrados/agregados de uma view sem conceder permissão de leitura na tabela base!\n"
                    "• **Row-Level Access Policies (RLS):** filtram **linhas** dinamicamente por identidade (`SESSION_USER()` ou grupo) na mesma tabela — ex.: gerentes do Brasil só veem `region = 'BR'`.\n"
                    "• **Column-Level Policy Tags + Dynamic Data Masking (CLS):** restringem ou mascaram **colunas sensíveis** (`email`, `cpf`, `salary`) com regras como `SHA256`, `DEFAULT_MASKING_VALUE` ou `EMAIL_MASK` dependendo do papel IAM do usuário (`Fine-Grained Reader` vs. `Masked Reader`)!\n"
                    "• **Perímetro, Criptografia & Observabilidade:** **VPC Service Controls (VPC-SC)** impede exfiltração de dados para projetos externos mesmo com credenciais vazadas; **CMEK** (Cloud KMS) dá ao cliente controle do ciclo de vida/revogação da chave; **Cloud Monitoring** vigia métricas críticas como **Dataflow System Lag / Data Watermark Age**, filas de Pub/Sub (`oldest_unacked_message_age`) e falhas de DAG no Airflow!"
                ),
                "codeLang": "SQL · BigQuery Row-Level Security & Column Policy Tags",
                "codeSnippet": (
                    "-- 1. Row-Level Access Policy: gerentes regionais só enxergam linhas do seu país\n"
                    "CREATE OR REPLACE ROW ACCESS POLICY br_regional_filter\n"
                    "ON `gold.customer_orders`\n"
                    "GRANT TO ('group:analysts-br@corp.com')\n"
                    "FILTER USING (country_code = 'BR');\n\n"
                    "-- Política para administradores globais enxergarem todas as linhas\n"
                    "CREATE OR REPLACE ROW ACCESS POLICY global_auditors\n"
                    "ON `gold.customer_orders`\n"
                    "GRANT TO ('group:data-auditors@corp.com')\n"
                    "FILTER USING (TRUE);\n\n"
                    "-- 2. Column-Level Security + Dynamic Data Masking (via Dataplex Policy Tag):\n"
                    "-- Anexe a Policy Tag 'pii_email' na coluna email;\n"
                    "-- Analistas recebem 'BigQuery Masked Reader' -> veem 'XXXXX@corp.com'\n"
                    "-- Compliance recebe 'Fine-Grained Reader'   -> vê o e-mail completo!"
                ),
                "realExample": (
                    "❌ ERRADO: Criar 15 cópias separadas da tabela de vendas (uma por país) e apagar colunas sensíveis em cada cópia para controlar acesso.\n"
                    "✅ CERTO: Manter **uma única tabela** com **Row-Level Access Policies** para filtrar por país e **Column-Level Policy Tags + Dynamic Data Masking** para mascarar e-mail/CPF dinamicamente conforme o grupo IAM!"
                ),
                "decisionTable": [
                    {"when": "Vendedores só podem ver linhas da própria região na mesma tabela", "pick": "BigQuery Row-Level Access Policies (RLS)", "avoid": "Duplicar a tabela por região ou manter 50 views separadas"},
                    {"when": "Analistas podem consultar a tabela mas devem ver CPF/e-mail mascarados/hasheados", "pick": "Column-Level Policy Tags + Dynamic Data Masking (Masked Reader)", "avoid": "Remover acesso à tabela inteira ou criar cópia paralela"},
                    {"when": "Desidentificar PII antes de carregar no BigQuery preservando JOIN por cliente", "pick": "Sensitive Data Protection (Cloud DLP) com CryptoDeterministic / FPE", "avoid": "Redação completa (apaga a chave de JOIN)"},
                    {"when": "Impedir que alguém com credenciais válidas copie dados do BigQuery para projeto pessoal", "pick": "VPC Service Controls (perímetro de serviço)", "avoid": "Apenas regras de firewall VPC (não controlam APIs gerenciadas)"},
                    {"when": "Requisito regulatório de revogar/rotacionar a chave de criptografia dos dados", "pick": "CMEK (Customer-Managed Encryption Keys no Cloud KMS)", "avoid": "Google-managed default encryption (cliente não controla revogação)"},
                ],
                "glossaryEn": [
                    {"en": "Dynamic Data Masking", "pt": "Mascaramento dinâmico por coluna", "tip": "Exibe valor mascarado/hash para Masked Readers e valor real para Fine-Grained Readers."},
                    {"en": "Authorized View / Dataset", "pt": "View/Dataset autorizado", "tip": "Permite consultar uma view sem ter permissão de leitura na tabela de origem."},
                    {"en": "VPC Service Controls", "pt": "Perímetro anti-exfiltração", "tip": "Bloqueia saída de dados de BigQuery/GCS/Bigtable para fora da organização."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Atenção ao efeito colateral de criar a PRIMEIRA **Row-Level Access Policy** em uma tabela do BigQuery: automaticamente **todos os usuários NÃO listados em nenhuma política passam a ver ZERO linhas**! Por isso, sempre crie uma política complementar (`FILTER USING (TRUE)`) para administradores/pipelines de serviço!",
                "rule": "⭐ Regra de Ouro 4.3: Filtrar linhas = RLS · Mascarar colunas = Policy Tags + Dynamic Masking · JOIN sem PII = DLP CryptoDeterministic · Anti-exfiltração = VPC-SC · Controle de chave = CMEK!",
            },
        ],
    },
}
