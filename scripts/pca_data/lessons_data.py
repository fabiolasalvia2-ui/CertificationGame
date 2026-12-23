# -*- coding: utf-8 -*-
"""Google Cloud Professional Cloud Architect (PCA) — 2026 Official Exam Guide.

Contains:
  - 6 official 2026 exam sections with real weights (25 / 18 / 17 / 15 / 13 / 12%)
  - 6 Age-of-Empires islands (mapped to archipelago_pmle) + 6 boss roster entries
  - 12 super-didactic Portuguese lessons (2 per island) featuring:
      * Architectural cheat sheets for all 4 Official 2026 Case Studies:
        EHR Healthcare, Altostrat Media, Cymbal Retail & KnightMotives Automotive
      * Practical Terraform / YAML / gcloud / SQL architecture snippets
      * Errado vs. Certo engineering examples
      * Color-coded Exam Decision Tables
      * English Exam Keywords Glossary
      * Classic PCA Exam Traps & Golden Rules
"""

from __future__ import annotations

OFFICIAL_SECTIONS = [
    {
        "sectionNumber": 1,
        "title": "Seção 1 · Design e Planejamento de Arquitetura",
        "titleEn": "Designing and Planning a Cloud Solution Architecture",
        "weightPercent": 25,
        "weightLabel": "~25% da prova (MAIOR PESO)",
        "xpMultiplier": 1.35,
        "accentHex": "#A855F7",
        "categoryIds": ["pca_design"],
        "summary": "Requisitos de negócio/técnicos, RTO/RPO, HA/DR multi-região (Active-Active vs Active-Passive), matriz Compute/Storage/Database (Spanner, AlloyDB, Cloud SQL, Bigtable, Firestore), desacoplamento event-driven, migração (Rehost/Replatform/Refactor/Strangler Fig) e os 4 Case Studies 2026.",
        "focus": "Requisitos de negócio, RTO/RPO, HA/DR multi-região, seleção de Compute/Storage/DB, arquitetura event-driven, estratégias de migração e Case Studies (EHR Healthcare, Altostrat Media, Cymbal Retail, KnightMotives Automotive)",
    },
    {
        "sectionNumber": 2,
        "title": "Seção 2 · Infraestrutura, Redes & IaC",
        "titleEn": "Managing and Provisioning Solution Infrastructure",
        "weightPercent": 18,
        "weightLabel": "~18% da prova",
        "xpMultiplier": 1.25,
        "accentHex": "#38BDF8",
        "categoryIds": ["pca_infra"],
        "summary": "Shared VPC vs VPC Network Peering vs Private Service Connect (PSC), conectividade híbrida (Dedicated/Partner Interconnect vs HA VPN + Cloud Router/BGP), Global External Application Load Balancer, Cloud CDN/Media CDN, Cloud DNS e Terraform modular.",
        "focus": "Shared VPC, VPC Peering, Private Service Connect, Dedicated/Partner Interconnect, HA VPN + BGP, Global Load Balancing, Cloud CDN, Cloud DNS e provisionamento com Terraform",
    },
    {
        "sectionNumber": 3,
        "title": "Seção 3 · Segurança e Conformidade",
        "titleEn": "Designing for Security and Compliance",
        "weightPercent": 17,
        "weightLabel": "~17% da prova",
        "xpMultiplier": 1.25,
        "accentHex": "#14B8A6",
        "categoryIds": ["pca_seguranca"],
        "summary": "Defesa em profundidade, Organization Policies, VPC Service Controls (VPC-SC), BeyondCorp Enterprise / IAP, Cloud Armor, criptografia CMEK/EKM/Cloud HSM, Assured Workloads, HIPAA/PCI-DSS/GDPR, Binary Authorization e Software Delivery Shield.",
        "focus": "Defense in Depth, Organization Policies, VPC-SC, BeyondCorp/IAP, Cloud Armor, CMEK/EKM/HSM, Assured Workloads, HIPAA/PCI-DSS/GDPR e Binary Authorization",
    },
    {
        "sectionNumber": 4,
        "title": "Seção 4 · Otimização Técnica e FinOps",
        "titleEn": "Analyzing and Optimizing Technical and Business Processes",
        "weightPercent": 15,
        "weightLabel": "~15% da prova",
        "xpMultiplier": 1.2,
        "accentHex": "#F59E0B",
        "categoryIds": ["pca_otimizacao"],
        "summary": "FinOps (CUDs Spend vs Resource, Spot VMs, Cloud Storage Autoclass, right-sizing, BigQuery slots/reservations), otimização SDLC/CI-CD (Cloud Build, Cloud Deploy Canary/Blue-Green), performance tuning e engenharia de resiliência (chaos testing, circuit breakers, graceful degradation).",
        "focus": "FinOps (CUDs, Spot VMs, Autoclass, BigQuery Slots), CI/CD com Cloud Build & Cloud Deploy (Canary/Blue-Green), tuning de performance e chaos engineering",
    },
    {
        "sectionNumber": 5,
        "title": "Seção 5 · Gestão da Implementação e Migração",
        "titleEn": "Managing Implementation",
        "weightPercent": 13,
        "weightLabel": "~13% da prova",
        "xpMultiplier": 1.15,
        "accentHex": "#10B981",
        "categoryIds": ["pca_implementacao"],
        "summary": "Database Migration Service (DMS), Datastream CDC, Migrate to Virtual Machines, Storage Transfer Service vs Transfer Appliance, GKE Enterprise / Fleet Management, cutovers faseados e planos de rollback seguros.",
        "focus": "DMS, Datastream CDC, Migrate to VMs, Storage Transfer Service vs Transfer Appliance, GKE Enterprise/Fleet, cutovers faseados e rollback",
    },
    {
        "sectionNumber": 6,
        "title": "Seção 6 · Confiabilidade & Operações SRE",
        "titleEn": "Ensuring Solution and Operations Reliability",
        "weightPercent": 12,
        "weightLabel": "~12% da prova",
        "xpMultiplier": 1.15,
        "accentHex": "#EC4899",
        "categoryIds": ["pca_operacoes"],
        "summary": "SRE Golden Signals (latency, traffic, errors, saturation), SLIs/SLOs/Error Budgets, Cloud Monitoring/Logging/Trace/Profiler, gestão de incidentes, postmortems blameless, simulações de DR (GameDays) e planejamento de capacidade.",
        "focus": "Golden Signals, SLIs/SLOs/Error Budgets, Cloud Observability (Monitoring/Logging/Trace/Profiler), incidentes, postmortems blameless e DR drills",
    },
]

TERRITORIES = [
    {
        "id": "pca_design",
        "num": 1,
        "name": "Cidadela do Design & Multi-Região",
        "short": "S1 · Design (25%)",
        "sectionNumber": 1,
        "col": "#A855F7",
        "mx": 0.18,
        "my": 0.28,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pca_citadel",
    },
    {
        "id": "pca_infra",
        "num": 2,
        "name": "Ponte Híbrida & Interconnect",
        "short": "S2 · Infra (18%)",
        "sectionNumber": 2,
        "col": "#38BDF8",
        "mx": 0.50,
        "my": 0.28,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_ace_ops",
    },
    {
        "id": "pca_seguranca",
        "num": 3,
        "name": "Fortaleza Zero-Trust & Compliance",
        "short": "S3 · Segurança (17%)",
        "sectionNumber": 3,
        "col": "#14B8A6",
        "mx": 0.82,
        "my": 0.26,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pcse_fortress",
    },
    {
        "id": "pca_otimizacao",
        "num": 4,
        "name": "Forja FinOps & Resiliência",
        "short": "S4 · Otimização (15%)",
        "sectionNumber": 4,
        "col": "#F59E0B",
        "mx": 0.18,
        "my": 0.72,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pmle_serving",
    },
    {
        "id": "pca_implementacao",
        "num": 5,
        "name": "Estaleiro de Migração & Fleet",
        "short": "S5 · Migração (13%)",
        "sectionNumber": 5,
        "col": "#10B981",
        "mx": 0.50,
        "my": 0.72,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pmle_mlops",
    },
    {
        "id": "pca_operacoes",
        "num": 6,
        "name": "Observatório SRE & Error Budget",
        "short": "S6 · Operações (12%)",
        "sectionNumber": 6,
        "col": "#EC4899",
        "mx": 0.81,
        "my": 0.68,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pmle_monitor",
    },
]

BOSS_ROSTER = [
    {
        "bossKey": "boss_pca",
        "terr": "pca_design",
        "name": "Soberano do Ponto Único de Falha",
        "role": "Guardião da Seção 1 · Arquitetura & Case Studies (25%)",
        "col": "#A855F7",
        "sig": "horn",
        "relic": "Bússola Multi-Região Spanner & Strangler Fig",
        "move": "Colapso Zonal & Gargalo de Escrita",
        "audioId": "pca_d1_1",
        "audioTitle": "1.1 Requisitos, HA/DR & Matriz de Dados",
    },
    {
        "bossKey": "boss_ace",
        "terr": "pca_infra",
        "name": "Colosso da Latência & BGP",
        "role": "Guardião da Seção 2 · Redes Híbridas & IaC (18%)",
        "col": "#38BDF8",
        "sig": "lightning",
        "relic": "Ponte Interconnect 99.99% & PSC",
        "move": "Sobreposição de IP & Rota Assimétrica",
        "audioId": "pca_d2_1",
        "audioTitle": "2.1 Shared VPC, PSC & Conectividade Híbrida",
    },
    {
        "bossKey": "boss_pcse",
        "terr": "pca_seguranca",
        "name": "Espectro da Exfiltração & Drift",
        "role": "Guardião da Seção 3 · Segurança & Compliance (17%)",
        "col": "#14B8A6",
        "sig": "shield",
        "relic": "Égide VPC-SC, CMEK & Binary Auth",
        "move": "Chave Vazada & Fuga de Perímetro",
        "audioId": "pca_d3_1",
        "audioTitle": "3.1 Defesa em Profundidade, VPC-SC & BeyondCorp",
    },
    {
        "bossKey": "boss_pmle_d4",
        "terr": "pca_otimizacao",
        "name": "Hidra da Fatura & Cascata",
        "role": "Guardiã da Seção 4 · FinOps, CI/CD & Caos (15%)",
        "col": "#F59E0B",
        "sig": "anvil",
        "relic": "Balança CUD + Canary + Circuit Breaker",
        "move": "Fatura Sem Teto & Deploy Big-Bang",
        "audioId": "pca_d4_1",
        "audioTitle": "4.1 FinOps: CUDs, Spot, Autoclass & BigQuery Slots",
    },
    {
        "bossKey": "boss_pmle_d5",
        "terr": "pca_implementacao",
        "name": "Titã do Cutover Travado",
        "role": "Guardião da Seção 5 · Migração & GKE Fleet (13%)",
        "col": "#10B981",
        "sig": "monk",
        "relic": "Chave DMS CDC & Transfer Appliance",
        "move": "Downtime de Fim de Semana & Sem Rollback",
        "audioId": "pca_d5_1",
        "audioTitle": "5.1 DMS, Datastream CDC & Transferências em Massa",
    },
    {
        "bossKey": "boss_pmle_d6",
        "terr": "pca_operacoes",
        "name": "Oráculo do Alerta Cego",
        "role": "Guardião da Seção 6 · SRE, SLOs & GameDays (12%)",
        "col": "#EC4899",
        "sig": "horn",
        "relic": "Cronômetro dos 4 Golden Signals & Error Budget",
        "move": "Fadiga de Alertas & Postmortem Punitivo",
        "audioId": "pca_d6_1",
        "audioTitle": "6.1 SRE: Golden Signals, SLIs/SLOs & Observabilidade",
    },
]

BRIEFINGS = {
    # =========================================================================
    # SECTION 1: DESIGNING AND PLANNING A CLOUD SOLUTION ARCHITECTURE (25%)
    # =========================================================================
    "pca_design": {
        "sectionBadge": "Seção 1 · 25% da Prova (MAIOR PESO) · Arquitetura, HA/DR & Case Studies 2026",
        "hintAudioId": "hint_pca_design",
        "lessons": [
            {
                "audioId": "pca_d1_1",
                "tabLabel": "1.1 HA/DR, Matriz DB & EHR/Cymbal",
                "headline": "RTO/RPO, HA/DR Multi-Região, Matriz de Compute/Bancos e Ficha Técnica EHR Healthcare + Cymbal Retail",
                "script": (
                    "A Seção 1 vale **25% da prova PCA** — é o coração do exame! Todo cenário começa traduzindo requisitos de negócio "
                    "(crescimento, compliance, orçamento, SLA) em decisões arquiteturais objetivas.\n\n"
                    "1. **RTO vs. RPO & Topologias de DR:**\n"
                    "• **RTO (Recovery Time Objective):** quanto tempo o sistema pode ficar fora do ar. **RPO (Recovery Point Objective):** quanta perda de dados (em tempo) é tolerável.\n"
                    "• **Cold (Backup & Restore):** barato, RTO/RPO em horas. **Warm (Pilot Light / Standby):** banco replicado + infra reduzida pronta para escalar, RTO em minutos. **Hot (Multi-Region Active-Active):** tráfego global simultâneo (Global LB + Cloud Spanner multi-região), RTO ≈ 0 e RPO = 0!\n\n"
                    "2. **Matriz Definitiva de Bancos no Google Cloud:**\n"
                    "• **Cloud Spanner:** relacional SQL + **consistência forte global (ACID)** + escala horizontal de escritas + SLA 99.999% (multi-região). Essencial para inventário/pedidos globais!\n"
                    "• **AlloyDB for PostgreSQL:** compatível com PostgreSQL, 4x+ mais rápido para OLTP e até 100x para analytics híbrido (HTAP), SLA 99.99% com failover regional rápido.\n"
                    "• **Cloud SQL (MySQL/Postgres/SQL Server):** relacional regional gerenciado, ideal para cargas tradicionais até dezenas de TB sem sharding global.\n"
                    "• **Cloud Bigtable:** NoSQL wide-column de **altíssimo throughput e latência <10 ms** para séries temporais, telemetria IoT e AdTech (escala a petabytes).\n"
                    "• **Firestore:** NoSQL documental serverless com sincronização offline/real-time para apps web/mobile e catálogos flexíveis.\n"
                    "• **BigQuery:** Data Warehouse analítico serverless (OLAP) em petabytes — NUNCA para transações OLTP de milissegundos!\n\n"
                    "3. **Ficha Técnica Oficial — Case Studies 2026 (Parte 1):**\n"
                    "• **EHR Healthcare:** SaaS de prontuário eletrônico sob **HIPAA**; precisa migrar containers legados e bancos relacionais sem downtime, garantir alta disponibilidade contínua, auditoria centralizada e onboarding ágil de hospitais → **GKE Autopilot/Standard + Cloud SQL/AlloyDB HA ou Spanner + Assured Workloads + VPC-SC + Cloud Audit Logs**.\n"
                    "• **Cymbal Retail:** varejo omnichannel (lojas físicas + e-commerce + mobile) com **flash sales / Black Friday** extremos e compliance **PCI-DSS** → **Global External ALB + Cloud Run / GKE + Cloud Spanner (estoque/pedidos globais consistentes) + Pub/Sub/Dataflow/BigQuery (analytics) + Cloud Armor/VPC-SC**."
                ),
                "codeLang": "HCL · Terraform Spanner Multi-Região (Cymbal Retail)",
                "codeSnippet": (
                    "resource \"google_spanner_instance\" \"cymbal_orders\" {\n"
                    "  name             = \"cymbal-global-orders\"\n"
                    "  config           = \"nam-eur-asia1\"   # Multi-region 99.999% SLA, RPO=0\n"
                    "  display_name     = \"Cymbal Retail Global Orders\"\n"
                    "  processing_units = 2000\n"
                    "  autoscaling_config {\n"
                    "    autoscaling_limits { min_processing_units = 2000; max_processing_units = 10000 }\n"
                    "    autoscaling_targets { high_priority_cpu_utilization_percent = 65; storage_utilization_percent = 80 }\n"
                    "  }\n"
                    "}"
                ),
                "realExample": (
                    "❌ ERRADO (Cymbal Retail): Usar uma única instância Cloud SQL em `us-central1` com réplicas de leitura para processar 80.000 pedidos/segundo globais na Black Friday — escritas saturam o primário único e causam lock contention!\n"
                    "✅ CERTO (Cymbal Retail): Usar **Cloud Spanner multi-região** com chave primária UUIDv4 (ou hash prefix) para distribuir escritas sem hotspots, combinado com **Cloud Run** em múltiplas regiões atrás do **Global External Application Load Balancer**!"
                ),
                "decisionTable": [
                    {"when": "SQL relacional + escrita global horizontal + consistência forte + SLA 99.999%", "pick": "Cloud Spanner (multi-região)", "avoid": "Cloud SQL com read replicas (escrita única regional)"},
                    {"when": "PostgreSQL crítico de altíssima performance + analytics em tempo real (HTAP)", "pick": "AlloyDB for PostgreSQL", "avoid": "Bigtable (não é SQL ACID) ou Firestore"},
                    {"when": "Contêineres stateless HTTP com escala a zero e picos súbitos (flash sales)", "pick": "Cloud Run (fully managed)", "avoid": "Compute Engine manual ou GKE superdimensionado"},
                    {"when": "Orquestração complexa de microsserviços, sidecars, workloads stateful ou multi-tenant", "pick": "GKE (Autopilot preferencial para menor ops)", "avoid": "App Engine Standard ou VMs isoladas"},
                ],
                "glossaryEn": [
                    {"en": "RTO / RPO", "pt": "Tempo / Ponto de Recuperação", "tip": "RTO = downtime máximo aceito; RPO = perda máxima de dados (RPO=0 exige replicação síncrona)."},
                    {"en": "Strong Global Consistency", "pt": "Consistência forte global", "tip": "Palavra-chave clássica da prova para escolher Cloud Spanner (TrueTime)!"},
                    {"en": "Active-Active Multi-Region", "pt": "Ativo-Ativo Multi-Região", "tip": "Todas as regiões servem tráfego simultaneamente → RTO próximo de zero."},
                    {"en": "Hotspotting", "pt": "Ponto quente em chaves", "tip": "Usar timestamp/ID sequencial como 1ª coluna de chave no Spanner/Bigtable concentra escritas em 1 único nó!"},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Nunca escolha **Cloud Spanner** se o banco tem 200 GB em uma única região e o orçamento é restrito (use **Cloud SQL** ou **AlloyDB**). Mas se o enunciado disser 'global horizontal write scaling + ACID strong consistency + RPO=0', **Cloud Spanner** é insubstituível — e evite chaves primárias monotonically increasing!",
                "rule": "⭐ Regra de Ouro 1.1: Global SQL ACID = Spanner · Postgres Turbo = AlloyDB · Regional SQL padrão = Cloud SQL · Stateless HTTP rápido = Cloud Run · Orquestração complexa = GKE Autopilot!",
            },
            {
                "audioId": "pca_d1_2",
                "tabLabel": "1.2 Event-Driven, Migração & Altostrat/KnightMotives",
                "headline": "Arquitetura Event-Driven, Padrão Strangler Fig e Ficha Técnica Altostrat Media + KnightMotives Automotive",
                "script": (
                    "Sistemas distribuídos modernos na prova PCA evitam acoplamento síncrono rígido e migrações 'Big Bang' arriscadas.\n\n"
                    "1. **Desacoplamento Event-Driven:**\n"
                    "• **Pub/Sub:** barramento assíncrono global 'at-least-once' que absorve picos de milhões de eventos/segundo (ex.: telemetria veicular ou uploads de vídeo). Sempre projete consumidores **idempotentes**!\n"
                    "• **Eventarc:** roteia eventos do Cloud Storage, Audit Logs ou parceiros diretamente para Cloud Run, GKE ou Workflows.\n"
                    "• **Cloud Tasks vs. Pub/Sub:** use **Cloud Tasks** quando precisar de controle explícito de taxa de entrega (rate limiting), agendamento por tarefa e invocação HTTP dirigida; use **Pub/Sub** para fan-out 1-para-N desacoplado e streaming de alto volume.\n"
                    "• **Cloud Workflows:** orquestra microsserviços em etapas sequenciais/paralelas com retry automático (sem manter servidor).\n\n"
                    "2. **Estratégias de Migração (Os 4 Rs da PCA):**\n"
                    "• **Rehost (Lift & Shift):** mover VMs rápido sem alterar código (`Migrate to Virtual Machines`) — ideal quando o datacenter vai fechar em 60 dias.\n"
                    "• **Replatform (Lift & Optimize):** trocar banco local por Cloud SQL/AlloyDB ou empacotar em Cloud Run/GKE sem reescrever a lógica de negócio.\n"
                    "• **Refactor / Re-architect:** reescrever em microsserviços nativos em nuvem usando o padrão **Strangler Fig** — colocar um Load Balancer/API Gateway na frente do monólito e migrar rotas uma a uma com zero risco de Big Bang!\n"
                    "• **Retire / Retain:** desativar apps obsoletos ou manter no on-premises o que tem restrição física/licença.\n\n"
                    "3. **Ficha Técnica Oficial — Case Studies 2026 (Parte 2):**\n"
                    "• **Altostrat Media:** streaming global de mídia/vídeo + transcodificação em massa + acervo em petabytes → **Cloud Storage (Autoclass/Archive) + Eventarc/Pub/Sub + Transcoder API/Cloud Run + Global External ALB + Media CDN/Cloud CDN + BigQuery**.\n"
                    "• **KnightMotives Automotive:** milhões de veículos conectados enviando telemetria em tempo real + atualizações OTA seguras + ADAS/ML → **Pub/Sub (ingestão global) → Dataflow (Apache Beam streaming) → Cloud Bigtable (telemetria <10 ms por veículo) + BigQuery/GCS (histórico e ML) + Binary Authorization (OTA seguro)**."
                ),
                "codeLang": "YAML · Arquitetura KnightMotives (Chave Bigtable + Streaming)",
                "codeSnippet": (
                    "# Padrão KnightMotives Automotive — Ingestão de 2M eventos/s de veículos conectados\n"
                    "# Fluxo: Vehicle Edge (mTLS) -> Global LB -> Pub/Sub -> Dataflow -> Bigtable + BigQuery\n"
                    "bigtable_schema:\n"
                    "  table: vehicle_telemetry\n"
                    "  row_key_pattern: \"<salted_vin_hash>#<reverse_epoch_ms>\"  # Evita hotspotting e traz leitura mais recente primeiro!\n"
                    "  column_families:\n"
                    "    - name: sensors     # GPS, velocidade, bateria, frenagem (TTL 30 dias)\n"
                    "    - name: alerts      # Falhas críticas ADAS / diagnóstico\n"
                    "  replication: multi_cluster_routing  # Baixa latência global + HA automática"
                ),
                "realExample": (
                    "❌ ERRADO (KnightMotives): Gravar 2 milhões de leituras de sensores por segundo direto no Cloud SQL usando `timestamp#vin` como chave — o banco entra em colapso por contenção de escrita e hotspot!\n"
                    "✅ CERTO (KnightMotives): Ingerir via **Pub/Sub → Dataflow** e gravar em **Cloud Bigtable** com row key `<vin_hash>#<reverse_timestamp>` para leituras de frota em <10 ms, bifurcando em paralelo no Dataflow para o **BigQuery** para análises históricas e treino de modelos ADAS!"
                ),
                "decisionTable": [
                    {"when": "Telemetria IoT/veicular (>100k writes/s, <10 ms) — KnightMotives", "pick": "Pub/Sub → Dataflow → Cloud Bigtable (+ BigQuery histórico)", "avoid": "Cloud SQL ou BigQuery streaming para consultas ponto-a-ponto <10ms"},
                    {"when": "Processamento assíncrono de upload de vídeos — Altostrat Media", "pick": "Cloud Storage → Eventarc/Pub/Sub → Cloud Run / Transcoder API", "avoid": "Polling periódico em VM com cron"},
                    {"when": "Modernizar monólito crítico sem parar o negócio nem fazer Big Bang", "pick": "Padrão Strangler Fig (Load Balancer/Apigee roteando por path)", "avoid": "Reescrever tudo por 2 anos e virar chave num fim de semana"},
                    {"when": "Datacenter on-prem encerra contrato em 2 meses (prazo urgente)", "pick": "Rehost (Lift & Shift com Migrate to VMs) → depois otimizar", "avoid": "Refactor completo antes da data limite"},
                ],
                "glossaryEn": [
                    {"en": "Strangler Fig Pattern", "pt": "Padrão Figueira Estranguladora", "tip": "Substitui gradualmente partes de um monólito por microsserviços atrás de um roteador/proxy."},
                    {"en": "Idempotent Consumer", "pt": "Consumidor Idempotente", "tip": "Obrigatório com Pub/Sub (at-least-once): reprocessar a mesma mensagem não duplica efeito."},
                    {"en": "Wide-Column Store", "pt": "Banco Colunar Amplo (Bigtable)", "tip": "Otimizado para séries temporais, IoT e consultas por prefixo de Row Key em milissegundos."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Na prova, se o cenário envolve **Bigtable** com degradação de latência durante picos de escrita, cheque a **Row Key**! Chaves começando com timestamp crescente (`20261223_vin123`) ou domínio fixo criam **hotspot em um único nó**. Coloque um prefixo de alta cardinalidade (ex.: hash do VIN) ANTES do timestamp reverso!",
                "rule": "⭐ Regra de Ouro 1.2: Picos assíncronos = Pub/Sub + consumidor idempotente · IoT <10ms = Bigtable (sem timestamp no início da chave!) · Monólito seguro = Strangler Fig!",
            },
        ],
    },

    # =========================================================================
    # SECTION 2: MANAGING AND PROVISIONING SOLUTION INFRASTRUCTURE (18%)
    # =========================================================================
    "pca_infra": {
        "sectionBadge": "Seção 2 · 18% da Prova · Redes Corporativas, Conectividade Híbrida & Terraform",
        "hintAudioId": "hint_pca_infra",
        "lessons": [
            {
                "audioId": "pca_d2_1",
                "tabLabel": "2.1 Shared VPC, PSC & Híbrido",
                "headline": "Shared VPC vs. VPC Peering vs. Private Service Connect e Conectividade Híbrida (Interconnect vs. HA VPN)",
                "script": (
                    "A arquitetura de rede do Google Cloud é **global por padrão** (uma VPC abrange todas as regiões, enquanto sub-redes são regionais). "
                    "A Seção 2 cobra exatamente quando usar cada mecanismo de interconexão privada e híbrida:\n\n"
                    "1. **Conectando Projetos e Serviços no Google Cloud:**\n"
                    "• **Shared VPC:** modelo corporativo centralizado! Um *Host Project* (gerido pelo time de Redes/Segurança) detém VPC, sub-redes, firewall e Cloud Interconnect; os *Service Projects* (times de app) só consomem sub-redes autorizadas via IAM. **Não tem limite de transitividade** entre projetos na mesma Shared VPC!\n"
                    "• **VPC Network Peering:** conecta duas VPCs independentes (até entre organizações diferentes), mas **NÃO é transitivo** (A↔B e B↔C não faz A↔C) e exige **IPs RFC 1918 sem sobreposição**.\n"
                    "• **Private Service Connect (PSC):** expõe serviços produtor→consumidor por um IP privado interno **MESMO COM SOBREPOSIÇÃO DE IPs**, sem peering de VPC, unidirecional e altamente escalável! Perfeito para isolar microsserviços críticos (ex.: pagamentos da Cymbal Retail) ou acessar APIs Google privadamente.\n\n"
                    "2. **Conectividade Híbrida (On-Premises ↔ Google Cloud):**\n"
                    "• **HA VPN:** túneis IPsec criptografados pela internet pública, **SLA 99.99%** (2 interfaces, roteamento dinâmico via **Cloud Router + BGP**), até 3 Gbps por túnel (pode escalar com múltiplos túneis). Rápido de subir (minutos)!\n"
                    "• **Dedicated Interconnect:** fibra dedicada direta em um ponto de presença (colocation) do Google — **10 Gbps ou 100 Gbps**, menor latência, menor custo de egresso. Para **SLA 99.99%**, exige **4 conexões** distribuídas em **2 cidades (metros) diferentes e 2 Edge Availability Domains (EADs)** em cada cidade! Para **99.9%**, bastam 2 conexões em 2 EADs da mesma metro.\n"
                    "• **Partner Interconnect:** quando o datacenter não chega fisicamente à colocation do Google ou precisa de bandas menores (50 Mbps a 50 Gbps) via operadora parceira.\n"
                    "• **Importante:** Interconnect NÃO criptografa nativamente por padrão — se o compliance exigir criptografia em trânsito na fibra dedicada, ative **MACsec for Cloud Interconnect** ou **HA VPN over Cloud Interconnect**!"
                ),
                "codeLang": "HCL · Terraform Dedicated Interconnect + Cloud Router BGP",
                "codeSnippet": (
                    "resource \"google_compute_router\" \"hybrid_router\" {\n"
                    "  name    = \"cr-us-central1\"\n"
                    "  network = google_compute_network.shared_vpc.id\n"
                    "  region  = \"us-central1\"\n"
                    "  bgp {\n"
                    "    asn               = 16550          # ASN obrigatório do Google para Interconnect\n"
                    "    advertise_mode    = \"CUSTOM\"\n"
                    "    advertised_groups = [\"ALL_SUBNETS\"]\n"
                    "  }\n"
                    "}\n\n"
                    "resource \"google_compute_interconnect_attachment\" \"vlan_ead1\" {\n"
                    "  name                     = \"ic-att-ead1\"\n"
                    "  edge_availability_domain = \"AVAILABILITY_DOMAIN_1\"\n"
                    "  type                     = \"DEDICATED\"\n"
                    "  router                   = google_compute_router.hybrid_router.id\n"
                    "  encryption               = \"IPSEC\"   # Opcional: HA VPN over Interconnect (compliance!)\n"
                    "}"
                ),
                "realExample": (
                    "❌ ERRADO: Conectar 40 projetos corporativos em malha via VPC Network Peering — bate rápido no limite de 25 peerings por VPC, quebra por falta de transitividade e vira pesadelo de firewall!\n"
                    "✅ CERTO: Adotar **Shared VPC** para centralizar governança de rede nos projetos internos e usar **Private Service Connect (PSC)** quando precisar consumir/expor serviços entre VPCs de terceiros ou domínios com IPs sobrepostos!"
                ),
                "decisionTable": [
                    {"when": "Governança centralizada de rede para dezenas de projetos da mesma Org", "pick": "Shared VPC (Host + Service Projects)", "avoid": "Malha de VPC Network Peering"},
                    {"when": "Expor/consumir serviço privado entre VPCs COM sobreposição de CIDRs", "pick": "Private Service Connect (PSC)", "avoid": "VPC Peering (falha com IPs sobrepostos)"},
                    {"when": "On-prem exige 20+ Gbps, baixa latência e SLA 99.99%", "pick": "Dedicated Interconnect (4 circuitos: 2 metros × 2 EADs) + Cloud Router BGP", "avoid": "HA VPN isolada ou apenas 2 circuitos na mesma metro (99.9%)"},
                    {"when": "Precisa de criptografia em trânsito sobre Dedicated Interconnect (HIPAA/PCI)", "pick": "MACsec for Cloud Interconnect ou HA VPN over Interconnect", "avoid": "Assumir que o Dedicated Interconnect criptografa automaticamente"},
                ],
                "glossaryEn": [
                    {"en": "Shared VPC", "pt": "VPC Compartilhada", "tip": "Separa administração de rede (Host Project) da gestão de apps (Service Projects)."},
                    {"en": "Private Service Connect (PSC)", "pt": "Conexão Privada de Serviços", "tip": "Consumo unidirecional por IP interno; resolve sobreposição de CIDR e evita peering."},
                    {"en": "BGP MED (Multi-Exit Discriminator)", "pt": "Prioridade de rota BGP", "tip": "Valor MENOR tem preferência no roteamento ativo/passivo entre circuitos Interconnect!"},
                    {"en": "Global Dynamic Routing", "pt": "Roteamento Dinâmico Global", "tip": "Permite que Cloud Routers aprendam e anunciem rotas de TODAS as regiões da VPC, não só da própria região."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Duas pegadinhas de ouro na Seção 2: (1) Para **99.99% SLA** em Dedicated Interconnect, você PRECISA de **2 regiões/metros diferentes** (4 conexões em 2 EADs × 2 metros) e **Global Dynamic Routing** na VPC! (2) No BGP, a prioridade **MED MENOR vence** (ex.: MED 100 = primário, MED 200 = backup)!",
                "rule": "⭐ Regra de Ouro 2.1: Multi-projeto na mesma Org = Shared VPC · Sobreposição de IP = PSC · 99.99% Interconnect = 4 links (2 metros × 2 EADs) · Criptografia na fibra = MACsec ou HA VPN over Interconnect!",
            },
            {
                "audioId": "pca_d2_2",
                "tabLabel": "2.2 Load Balancing, CDN & Terraform",
                "headline": "Global External Application LB, Cloud CDN / Media CDN, Cloud DNS e Infraestrutura como Código (Terraform)",
                "script": (
                    "Escolher o **Cloud Load Balancer** errado derruba questões fáceis na PCA! Use o fluxograma de 3 perguntas:\n"
                    "1. **Externo (internet) ou Interno (VPC/híbrido)?**\n"
                    "2. **Global (Anycast IP único multi-região, Premium Tier) ou Regional (Standard Tier / residência regional)?**\n"
                    "3. **Camada 7 HTTP/HTTPS (Application LB) ou Camada 4 TCP/UDP (Proxy Network LB / Passthrough Network LB)?**\n\n"
                    "• **Global External Application Load Balancer:** IP Anycast único global, terminação SSL/TLS na borda do Google, roteamento inteligente por URL/host, **Cloud Armor** (WAF/DDoS) e **Cloud CDN** integrados! Requer **Premium Tier**.\n"
                    "• **Cloud CDN vs. Media CDN:** use **Cloud CDN** para sites, APIs e assets estáticos integrados ao Application LB; use **Media CDN** (infraestrutura de borda do YouTube) para **streaming de vídeo massivo sob demanda/ao vivo** (como na **Altostrat Media**), com **Signed URLs/Cookies** para proteger conteúdo pago.\n"
                    "• **Regional Passthrough Network Load Balancer (L4):** preserva o **IP original do cliente** e suporta protocolos não-HTTP (UDP, ESP, ICMP, custom TCP) sem proxy.\n"
                    "• **Cloud DNS:** políticas de encaminhamento híbrido (**Inbound/Outbound Server Policies** e **Forwarding Zones**) permitem resolução privada bidirecional entre datacenter on-premises e VPCs, além de **DNS Routing Policies** (geolocalização e weighted round-robin).\n\n"
                    "• **Terraform / Infrastructure Manager (IaC):** boas práticas exigidas na prova — **módulos reutilizáveis**, **estado remoto (Remote State)** armazenado em bucket **Cloud Storage com versionamento e state locking nativo**, execução via CI/CD (**Cloud Build**) com `terraform plan` revisado em Pull Request e **zero credenciais estáticas** (use Service Account impersonation ou Workload Identity Federation)!"
                ),
                "codeLang": "HCL · Terraform Remote State GCS + Módulo Global LB & CDN",
                "codeSnippet": (
                    "terraform {\n"
                    "  backend \"gcs\" {\n"
                    "    bucket = \"altostrat-tf-state-prod\"  # Bucket com Versioning ON + Uniform Bucket-Level Access\n"
                    "    prefix = \"edge-cdn/prod\"\n"
                    "  }\n"
                    "}\n\n"
                    "resource \"google_compute_backend_bucket\" \"media_assets\" {\n"
                    "  name        = \"altostrat-vod-origin\"\n"
                    "  bucket_name = google_storage_bucket.vod_origin.name\n"
                    "  enable_cdn  = true\n"
                    "  cdn_policy {\n"
                    "    cache_mode        = \"CACHE_ALL_STATIC\"\n"
                    "    signed_url_cache_max_age_sec = 3600\n"
                    "  }\n"
                    "}"
                ),
                "realExample": (
                    "❌ ERRADO: Cada engenheiro rodar `terraform apply` do próprio laptop com arquivo `terraform.tfstate` local — dois engenheiros sobrescrevem o estado ao mesmo tempo e destroem sub-redes de produção!\n"
                    "✅ CERTO: Guardar o `tfstate` em um bucket **Cloud Storage** com **Object Versioning** (permite rollback de estado) + **state locking automático**, executar `terraform plan`/`apply` via **Cloud Build** (ou **Infrastructure Manager**) com revisão de PR e separação de workspaces/diretórios por ambiente (`dev`/`stage`/`prod`)."
                ),
                "decisionTable": [
                    {"when": "App HTTP/HTTPS global com 1 IP Anycast, Cloud Armor WAF e Cloud CDN", "pick": "Global External Application Load Balancer (Premium Tier)", "avoid": "Passthrough Network LB (não faz L7/CDN/WAF)"},
                    {"when": "Streaming massivo de vídeo VOD/Live global — Altostrat Media", "pick": "Media CDN (Signed URLs/Cookies + Origin Shield)", "avoid": "Servir vídeos direto do bucket sem CDN"},
                    {"when": "Tráfego UDP ou TCP que precisa preservar o IP de origem sem proxy", "pick": "External/Internal Passthrough Network LB (L4)", "avoid": "Application Load Balancer (só HTTP/S/gRPC)"},
                    {"when": "Trabalho em equipe com Terraform evitando corrupção de estado", "pick": "GCS Remote Backend (Versioning ON) + CI/CD (Cloud Build)", "avoid": "tfstate no Git (vaza segredos!) ou no disco local"},
                ],
                "glossaryEn": [
                    {"en": "Anycast IP", "pt": "IP Global Único", "tip": "Um único endereço IP roteia cada usuário automaticamente para a borda Google mais próxima."},
                    {"en": "Premium vs. Standard Network Tier", "pt": "Camada de Rede Premium vs Padrão", "tip": "Premium usa backbone global do Google (exigido para Global LB); Standard é regional e mais barato."},
                    {"en": "Private Google Access (PGA)", "pt": "Acesso Privado ao Google", "tip": "Permite que VMs SEM IP público acessem APIs Google (GCS, BigQuery, Artifact Registry)."},
                    {"en": "Cloud NAT", "pt": "NAT de Saída Gerenciado", "tip": "Permite saída controlada à internet (patches/APIs externas) para VMs privadas sem abrir entrada."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: VMs privadas sem IP externo precisam baixar pacotes da internet pública (`apt-get`) E ler arquivos do Cloud Storage. Para ler o **Cloud Storage**, ative **Private Google Access (PGA)** na sub-rede (tráfego fica 100% na rede interna do Google sem pagar NAT!). Para acessar repositórios externos na internet, adicione **Cloud NAT**!",
                "rule": "⭐ Regra de Ouro 2.2: HTTP Global + WAF/CDN = Global External ALB · VM privada → APIs Google = Private Google Access · VM privada → Internet = Cloud NAT · Terraform em time = GCS Remote Backend + Versioning!",
            },
        ],
    },

    # =========================================================================
    # SECTION 3: DESIGNING FOR SECURITY AND COMPLIANCE (17%)
    # =========================================================================
    "pca_seguranca": {
        "sectionBadge": "Seção 3 · 17% da Prova · Zero-Trust, VPC-SC, Criptografia & Compliance",
        "hintAudioId": "hint_pca_seguranca",
        "lessons": [
            {
                "audioId": "pca_d3_1",
                "tabLabel": "3.1 Defesa, Org Policies & VPC-SC",
                "headline": "Hierarquia de Recursos, Organization Policies, VPC Service Controls, BeyondCorp / IAP e Cloud Armor",
                "script": (
                    "Na PCA, segurança é sempre **Defense in Depth (Defesa em Profundidade)** — nunca confie em uma única camada!\n\n"
                    "1. **Hierarquia & Guardrails Preventivos:**\n"
                    "• **Organization → Folders (por unidade/ambiente/compliance) → Projects → Resources.** Permissões IAM são herdadas de cima para baixo (sempre aditivas — use **IAM Deny Policies** se precisar bloquear explicitamente).\n"
                    "• **Organization Policies:** definem *guardrails* organizacionais que nem um Project Owner consegue violar! As mais cobradas na prova:\n"
                    "  - `constraints/iam.disableServiceAccountKeyCreation` (elimina chaves JSON estáticas vazáveis — use **Workload Identity Federation** ou **GKE Workload Identity**!)\n"
                    "  - `constraints/compute.vmExternalIpAccess` (proíbe IPs públicos em VMs)\n"
                    "  - `constraints/gcp.resourceLocations` (impõe residência geográfica de dados para GDPR/LGPD!)\n\n"
                    "2. **VPC Service Controls (VPC-SC) — O Escudo Anti-Exfiltração:**\n"
                    "• Firewalls de VPC protegem tráfego IP entre VMs, mas NÃO impedem que um invasor com credenciais roubadas copie uma tabela do BigQuery ou bucket do Cloud Storage para um projeto externo! O **VPC Service Controls** cria um **perímetro de serviço** ao redor de APIs gerenciadas (GCS, BigQuery, Spanner, Secret Manager), bloqueando exfiltração mesmo que o invasor tenha permissão IAM!\n"
                    "• **Regra de ouro operacional:** sempre implante perímetros VPC-SC primeiro em **Dry-Run Mode** para auditar violações nos logs antes de aplicar (Enforce)!\n\n"
                    "3. **BeyondCorp Enterprise / IAP & Cloud Armor:**\n"
                    "• **Identity-Aware Proxy (IAP):** acesso Zero-Trust baseado em identidade e contexto do dispositivo (Access Context Manager) para apps web internos e **túneis SSH/RDP para VMs privadas SEM IP público e SEM bastion host**!\n"
                    "• **Cloud Armor:** WAF (OWASP Top 10: SQLi, XSS), proteção DDoS L3/L4/L7, rate limiting e geobloqueio acoplados ao External Application Load Balancer."
                ),
                "codeLang": "HCL · Terraform Org Policies + VPC-SC Dry-Run Perimeter",
                "codeSnippet": (
                    "# 1. Bloquear criação de chaves JSON de Service Account em toda a Org\n"
                    "resource \"google_org_policy_policy\" \"no_sa_keys\" {\n"
                    "  name   = \"organizations/123456789/policies/iam.disableServiceAccountKeyCreation\"\n"
                    "  parent = \"organizations/123456789\"\n"
                    "  spec { rules { enforce = \"TRUE\" } }\n"
                    "}\n\n"
                    "# 2. Perímetro VPC-SC em modo Dry-Run antes de ativar em produção (EHR Healthcare)\n"
                    "resource \"google_access_context_manager_service_perimeter\" \"ehr_phi_perimeter\" {\n"
                    "  parent = \"accessPolicies/987654321\"\n"
                    "  name   = \"accessPolicies/987654321/servicePerimeters/ehr_phi\"\n"
                    "  title  = \"EHR PHI Anti-Exfiltration Perimeter\"\n"
                    "  use_explicit_dry_run_spec = true\n"
                    "  spec {\n"
                    "    resources           = [\"projects/111222333444\"]\n"
                    "    restricted_services = [\"storage.googleapis.com\", \"bigquery.googleapis.com\", \"spanner.googleapis.com\"]\n"
                    "  }\n"
                    "}"
                ),
                "realExample": (
                    "❌ ERRADO: Criar um bastion host com IP público na internet e liberar `0.0.0.0/0` na porta 22 para os administradores acessarem VMs da EHR Healthcare, além de distribuir chaves JSON de Service Account para o CI/CD.\n"
                    "✅ CERTO: Remover todos os IPs públicos das VMs, usar **IAP TCP Forwarding** (regra de firewall permitindo apenas `35.235.240.0/20`), ativar **Workload Identity Federation** para CI/CD externo e aplicar **VPC-SC** (iniciando em Dry-Run) ao redor dos projetos com dados PHI!"
                ),
                "decisionTable": [
                    {"when": "Impedir que alguém com credencial IAM copie dados do BigQuery/GCS para fora da Org", "pick": "VPC Service Controls (VPC-SC) — iniciar em Dry-Run", "avoid": "Regras de VPC Firewall (não inspecionam chamadas de API gerenciada)"},
                    {"when": "SSH/RDP seguro em VMs privadas sem IP público e sem gerenciar Bastion Host", "pick": "Identity-Aware Proxy (IAP) TCP Forwarding (35.235.240.0/20)", "avoid": "Bastion VM exposta com IP externo"},
                    {"when": "Autenticar GitHub Actions / AWS / on-prem no GCP sem baixar chaves JSON", "pick": "Workload Identity Federation (OIDC/SAML) + Short-lived tokens", "avoid": "Exportar chave JSON de Service Account"},
                    {"when": "Bloquear SQL Injection, XSS, bots e ataques DDoS HTTP na borda", "pick": "Cloud Armor acoplado ao External Application LB", "avoid": "VPC Firewall (só filtra L3/L4 IP/porta)"},
                ],
                "glossaryEn": [
                    {"en": "VPC Service Controls (VPC-SC)", "pt": "Perímetro Anti-Exfiltração", "tip": "Bloqueia transferência de dados de APIs Google (GCS/BQ/Spanner) para fora de projetos autorizados."},
                    {"en": "Workload Identity Federation", "pt": "Federação de Identidade sem Chaves", "tip": "Troca tokens OIDC externos (GitHub/AWS/AD) por tokens temporários do GCP — zero JSON keys!"},
                    {"en": "IAP (Identity-Aware Proxy)", "pt": "Proxy Zero-Trust por Identidade", "tip": "Controla acesso HTTPS e SSH/RDP por identidade + contexto sem VPN nem IP público."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se um enunciado perguntar como **impedir exfiltração de dados do Cloud Storage ou BigQuery por um insider ou credencial comprometida**, a resposta é SEMPRE **VPC Service Controls (VPC-SC)** — e lembre que ao ativar em produção já existente, você testa primeiro em **Dry-Run Mode**!",
                "rule": "⭐ Regra de Ouro 3.1: Anti-exfiltração de API = VPC-SC (Dry-Run → Enforce) · SSH sem Bastion = IAP · Zero JSON keys = Workload Identity Federation + Org Policy · WAF/DDoS = Cloud Armor!",
            },
            {
                "audioId": "pca_d3_2",
                "tabLabel": "3.2 Criptografia, Compliance & Supply Chain",
                "headline": "CMEK vs. EKM vs. Cloud HSM, Assured Workloads, HIPAA/PCI-DSS/GDPR e Binary Authorization",
                "script": (
                    "A segunda metade da Seção 3 foca em **soberania criptográfica**, **regimes regulatórios** e **segurança da cadeia de suprimentos de software (Software Supply Chain)**.\n\n"
                    "1. **Escada de Criptografia em Repouso (Encryption at Rest):**\n"
                    "• **GMEK (Google-Managed):** padrão automático em 100% do GCP — zero operação.\n"
                    "• **CMEK (Customer-Managed Encryption Keys):** chaves no **Cloud KMS** onde VOCÊ controla rotação, IAM e revogação (destroy).\n"
                    "• **Cloud HSM:** chaves CMEK armazenadas e operadas dentro de módulos de hardware validados **FIPS 140-2 Nível 3** gerenciados pelo Google.\n"
                    "• **Cloud EKM (External Key Manager):** a chave mestra NUNCA entra no Google Cloud — fica no seu KMS externo (Thales/Fortanix/on-prem) para soberania máxima e 'kill switch' fora da nuvem.\n"
                    "• **CSEK (Customer-Supplied):** você envia a chave AES-256 em toda chamada de API (suportado em Compute Engine e GCS; alta sobrecarga operacional).\n\n"
                    "2. **Compliance Automatizado (HIPAA, PCI-DSS, GDPR, FedRAMP):**\n"
                    "• **Assured Workloads:** cria automaticamente pastas com controles pré-configurados de **residência de dados**, **suporte pessoal restrito** (ex.: cidadãos da UE ou EUA) e chaves compatíveis com HIPAA, EU Data Boundary, FedRAMP ou Sovereign Controls!\n"
                    "• **Sensitive Data Protection (Cloud DLP):** descobre, classifica e desidentifica (mascaramento, tokenização/FPE, redação) cartões PCI-DSS (PAN) e dados PHI (HIPAA) em trânsito ou repouso.\n"
                    "• **Cloud Audit Logs:** *Admin Activity* (sempre ligado, grátis), *Data Access* (desligado por padrão por volume — **ATIVE** para auditoria HIPAA/PCI de quem leu cada registro!), e *System Event*. Exporte para bucket com **Retention Policy (Bucket Lock / WORM)** para imutabilidade!\n\n"
                    "3. **Segurança de Containers & Supply Chain (Software Delivery Shield):**\n"
                    "• **Artifact Registry + Artifact Analysis:** armazena imagens e faz varredura contínua de vulnerabilidades (CVEs).\n"
                    "• **Binary Authorization:** garante criptograficamente que **APENAS imagens assinadas por attestors confiáveis** (ex.: build verificado do Cloud Build + zero CVE crítico) possam subir no GKE ou Cloud Run! Crucial para atualizações OTA da **KnightMotives Automotive**!"
                ),
                "codeLang": "YAML · Binary Authorization Policy (KnightMotives OTA)",
                "codeSnippet": (
                    "admissionWhitelistPatterns:\n"
                    "  - namePattern: gcr.io/google-containers/*\n"
                    "defaultAdmissionRule:\n"
                    "  evaluationMode: REQUIRE_ATTESTATION\n"
                    "  enforcementMode: ENFORCED_BLOCK_AND_AUDIT_LOG\n"
                    "  requireAttestationsBy:\n"
                    "    - projects/knightmotives-sec/attestors/cloudbuild-verified-attestor\n"
                    "    - projects/knightmotives-sec/attestors/vuln-scan-clean-attestor\n"
                    "# Impede qualquer contêiner não assinado ou com CVE crítico de rodar no GKE/Cloud Run!"
                ),
                "realExample": (
                    "❌ ERRADO: Confiar que o Google guarda os logs de leitura de prontuários da EHR Healthcare por 7 anos no Cloud Logging padrão (Data Access logs vêm DESLIGADOS por padrão e retenção padrão é de 30 dias!).\n"
                    "✅ CERTO: Habilitar **Data Access Audit Logs**, criar um **Log Sink agregado na pasta/Org** enviando para um bucket **Cloud Storage** com **Retention Policy travada (Bucket Lock / WORM)** de 7 anos (ou BigQuery para análise) e ativar **Assured Workloads**!"
                ),
                "decisionTable": [
                    {"when": "Cliente exige que a chave de criptografia fique FISICAMENTE fora do Google Cloud", "pick": "Cloud EKM (External Key Manager)", "avoid": "CMEK padrão no Cloud KMS"},
                    {"when": "Regulamentação exige hardware FIPS 140-2 Level 3 gerenciado na nuvem", "pick": "Cloud HSM (CMEK backed by HSM)", "avoid": "GMEK ou software KMS padrão"},
                    {"when": "Restringir residência de dados + pessoal de suporte na UE/EUA (GDPR/HIPAA)", "pick": "Assured Workloads + Org Policy resourceLocations", "avoid": "Apenas escolher região do bucket manualmente"},
                    {"when": "Impedir deploy de imagens Docker não testadas ou sem assinatura no GKE/Cloud Run", "pick": "Binary Authorization + Artifact Analysis + Cloud Build", "avoid": "Apenas IAM no Artifact Registry"},
                ],
                "glossaryEn": [
                    {"en": "CMEK vs. Cloud EKM", "pt": "Chave no KMS vs. Chave Externa", "tip": "CMEK = chave gerida no Cloud KMS; EKM = chave mantida em KMS externo fora do Google Cloud."},
                    {"en": "Assured Workloads", "pt": "Cargas Certificadas de Compliance", "tip": "Aplica residência de dados + restrição de pessoal de suporte + guardrails regulatórios."},
                    {"en": "Binary Authorization", "pt": "Autorização Binária", "tip": "Valida assinaturas criptográficas (attestations) antes de permitir execução de containers."},
                    {"en": "Bucket Lock (WORM)", "pt": "Trava Imutável de Retenção", "tip": "Write-Once-Read-Many no Cloud Storage — impede deleção de logs de auditoria antes do prazo legal."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: **Data Access Audit Logs** vêm **DESATIVADOS por padrão** (exceto BigQuery)! Se a questão perguntar por que os auditores HIPAA/PCI não conseguem ver quem leu objetos de um bucket do Cloud Storage, a causa é Data Access Logs desabilitados (ou falta de Log Sink de longo prazo com Bucket Lock)!",
                "rule": "⭐ Regra de Ouro 3.2: Chave fora do GCP = EKM · FIPS 140-2 L3 = Cloud HSM · Soberania/Compliance = Assured Workloads · Logs imutáveis = Data Access Logs + Org Sink + Bucket Lock · Container só assinado = Binary Authorization!",
            },
        ],
    },

    # =========================================================================
    # SECTION 4: ANALYZING AND OPTIMIZING TECHNICAL AND BUSINESS PROCESSES (15%)
    # =========================================================================
    "pca_otimizacao": {
        "sectionBadge": "Seção 4 · 15% da Prova · FinOps, SDLC/CI-CD & Engenharia de Resiliência",
        "hintAudioId": "hint_pca_otimizacao",
        "lessons": [
            {
                "audioId": "pca_d4_1",
                "tabLabel": "4.1 FinOps, CUDs, Autoclass & BQ",
                "headline": "FinOps na Prática: CUDs (Spend vs. Resource), Spot VMs, Autoclass, Right-Sizing e BigQuery Slots",
                "script": (
                    "Arquitetos PCA não entregam apenas sistemas que funcionam — eles otimizam o **TCO (Total Cost of Ownership)** e o ROI de negócio!\n\n"
                    "1. **Compute FinOps:**\n"
                    "• **Right-Sizing (Recommender / Active Assist):** primeiro reduza VMs ociosas ou superdimensionadas antes de comprar descontos!\n"
                    "• **Committed Use Discounts (CUDs — 1 ou 3 anos):**\n"
                    "  - **Resource-based CUDs:** maior desconto (até 57–70%), presos a uma família de máquina e região específica (Compute Engine).\n"
                    "  - **Spend-based (Flexible) CUDs:** compromisso de gasto em dólar/hora aplicável a **múltiplas regiões, famílias de VM, GKE Autopilot, Cloud Run, Cloud SQL e Spanner** — ideal quando a arquitetura ainda está evoluindo!\n"
                    "• **Spot VMs:** até **60–91% de desconto**, mas podem ser preemptadas a qualquer momento (aviso de 30s). Perfeitas para **batch fault-tolerant, transcodificação de vídeo (Altostrat Media), renderização e CI/CD runners** — NUNCA para bancos de dados ou nós de controle!\n\n"
                    "2. **Storage & Data FinOps:**\n"
                    "• **Cloud Storage Classes:** Standard (acesso frequente), Nearline (30d min), Coldline (90d min), Archive (365d min — tem taxa de recuperação e exclusão antecipada!).\n"
                    "• **Cloud Storage Autoclass:** quando o padrão de acesso é **imprevisível** (ex.: catálogo de vídeos antigos da Altostrat Media que podem viralizar de repente), o Autoclass move objetos automaticamente entre classes e **zera taxas de leitura/transição inesperadas**!\n"
                    "• **BigQuery FinOps:** sempre **particione** (por data/timestamp) e **clusterize** tabelas grandes, evite `SELECT *` (armazenamento colunar!), e escolha entre **On-Demand** (paga por TB escaneado — bom para uso esporádico) vs. **BigQuery Editions com Slot Autoscaling Reservations** (paga por capacidade elástica com teto previsível para cargas pesadas contínuas)!"
                ),
                "codeLang": "Bash · BigQuery Editions Autoscaling Reservation + Billing Export",
                "codeSnippet": (
                    "# Criar reserva BigQuery Enterprise com baseline + autoscaling para previsibilidade FinOps\n"
                    "bq mk --project_id=cymbal-analytics --location=US \\\n"
                    "  --reservation --edition=ENTERPRISE \\\n"
                    "  --slots=100 --autoscale_max_slots=600 \\\n"
                    "  bi-dashboard-res\n\n"
                    "# Associar projeto de BI à reserva (evita faturas explosivas de On-Demand)\n"
                    "bq mk --project_id=cymbal-analytics --location=US \\\n"
                    "  --reservation_assignment --reservation_id=cymbal-analytics:US.bi-dashboard-res \\\n"
                    "  --job_type=QUERY --assignee_type=PROJECT --assignee_id=cymbal-bi-prod"
                ),
                "realExample": (
                    "❌ ERRADO (Altostrat Media): Colocar 500 TB de vídeos com acesso imprevisível em classe Archive usando Lifecycle Rules fixas — toda vez que um filme antigo entra em destaque, taxas de retrieval e early-deletion explodem a fatura!\n"
                    "✅ CERTO (Altostrat Media): Habilitar **Cloud Storage Autoclass** no bucket de acervo imprevisível, rodar transcodificação batch tolerante a falhas em **GKE Spot VMs** com checkpointing e cobrir a linha de base 24/7 com **Spend-based CUDs** + **Billing Export para BigQuery** com labels de centro de custo!"
                ),
                "decisionTable": [
                    {"when": "Carga previsível 24/7 que pode migrar entre regiões/Cloud Run/GKE", "pick": "Spend-based (Flexible) CUDs (1 ou 3 anos)", "avoid": "Resource-based CUD amarrado a 1 família/região"},
                    {"when": "Jobs batch/transcodificação stateless tolerantes a interrupção", "pick": "Spot VMs / GKE Spot Node Pools + checkpointing", "avoid": "VMs On-Demand 100% do tempo"},
                    {"when": "Objetos no Cloud Storage com padrão de acesso imprevisível", "pick": "Cloud Storage Autoclass", "avoid": "Mover manualmente para Archive (gera taxa de retrieval!)"},
                    {"when": "Queries BigQuery caras escaneando tabelas de 50 TB todo dia", "pick": "Particionamento + Clusterização + Editions Autoscaling Slots", "avoid": "SELECT * em tabela não particionada no modo On-Demand"},
                ],
                "glossaryEn": [
                    {"en": "Spend-based vs. Resource-based CUD", "pt": "CUD por Gasto vs. por Recurso", "tip": "Spend-based dá flexibilidade cross-region/serviço; Resource-based dá maior desconto em família fixa."},
                    {"en": "Cloud Storage Autoclass", "pt": "Transição Automática de Classe", "tip": "Otimiza custo automaticamente para acessos imprevisíveis sem surpresas de taxa de recuperação."},
                    {"en": "BigQuery Slot Reservations", "pt": "Reservas de Capacidade BQ", "tip": "Controla custo e isola workloads de BI/ETL usando Slots baseline + autoscaling."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: **Billing Budgets & Alerts NÃO param recursos automaticamente!** Se o enunciado pedir para *impedir* que um projeto de testes gaste além do limite, só criar Budget Alert não bloqueia — é preciso **quotas/caps** (ex.: `maximum_bytes_billed` no BigQuery ou Cloud Run max instances) ou automação via **Pub/Sub → Cloud Run Function** acionada pelo Budget Alert!",
                "rule": "⭐ Regra de Ouro 4.1: Primeiro Right-Sizing → Base 24/7 = CUDs → Batch tolerante = Spot VMs → Acesso imprevisível no GCS = Autoclass → BigQuery = Partição + Cluster + Slot Autoscaling!",
            },
            {
                "audioId": "pca_d4_2",
                "tabLabel": "4.2 CI/CD, Canary & Resiliência",
                "headline": "Otimização de SDLC (Cloud Build & Cloud Deploy), Performance Tuning e Engenharia de Resiliência",
                "script": (
                    "Otimizar processos técnicos significa entregar código com **alta frequência e baixíssimo risco de falha** (métricas DORA: Deployment Frequency, Lead Time, Change Failure Rate e MTTR).\n\n"
                    "1. **CI/CD Nativo do Google Cloud:**\n"
                    "• **Cloud Build:** executa build, testes automatizados, varredura de segurança e gera imagens imutáveis no **Artifact Registry** (sempre referencie imagens por **SHA-256 digest**, nunca pela tag mutável `:latest`!).\n"
                    "• **Cloud Deploy:** entrega contínua (CD) declarativa para GKE, Cloud Run e GKE Enterprise com promoção auditada (`dev → staging → prod`), aprovações manuais e estratégias progressivas:\n"
                    "  - **Canary Deployment:** libera para 5–10% do tráfego, valida métricas de erro/latência automaticamente (`verify`) e promove para 50% → 100% (ou faz **rollback imediato**!). Ideal para o checkout da **Cymbal Retail** antes da Black Friday!\n"
                    "  - **Blue-Green Deployment:** mantém dois ambientes completos idênticos; vira 100% do tráfego no Load Balancer/Service e mantém o Blue aquecido para rollback instantâneo.\n"
                    "  - **Rolling Update:** substitui pods/instâncias gradualmente (menor custo de infraestrutura, mas versões convivem simultaneamente — exige compatibilidade retroativa de schema!).\n\n"
                    "2. **Engenharia de Resiliência & Performance Tuning:**\n"
                    "• **Circuit Breakers & Exponential Backoff com Jitter:** impedem que um serviço lento derrube toda a cadeia de microsserviços em cascata (retry storm!).\n"
                    "• **Graceful Degradation:** se o serviço de recomendações personalizadas da Cymbal Retail cair, o checkout continua vendendo com uma lista em cache (Memorystore/Redis) em vez de retornar HTTP 500!\n"
                    "• **Caching em Camadas:** Cloud CDN na borda + **Memorystore (Redis/Valkey)** na camada de aplicação reduz drasticamente carga de leitura nos bancos relacionais.\n"
                    "• **Chaos Engineering (GameDays):** injetar falhas controladas (ex.: derrubar uma zona ou injetar latência) para provar que o failover e os circuit breakers funcionam ANTES de uma crise real."
                ),
                "codeLang": "YAML · Cloud Deploy Canary Pipeline (Cymbal Retail Checkout)",
                "codeSnippet": (
                    "apiVersion: deploy.cloud.google.com/v1\n"
                    "kind: DeliveryPipeline\n"
                    "metadata:\n"
                    "  name: cymbal-checkout-pipeline\n"
                    "serialPipeline:\n"
                    "  stages:\n"
                    "    - targetId: staging-gke\n"
                    "    - targetId: prod-gke\n"
                    "      strategy:\n"
                    "        canary:\n"
                    "          runtimeConfig: { kubernetes: { gatewayServiceMesh: { httpRoute: checkout-route, service: checkout-svc, deployment: checkout-dep } } }\n"
                    "          canaryDeployment:\n"
                    "            percentages: [10, 50]\n"
                    "            verify: true   # Roda testes sintéticos/SLO antes de avançar ou faz rollback automático"
                ),
                "realExample": (
                    "❌ ERRADO: Fazer deploy de nova versão do checkout com tag `:latest` em Rolling Update direto para 100% dos usuários na sexta-feira, sem testes canário e com retries fixos a cada 100ms sem jitter.\n"
                    "✅ CERTO: Construir imagem imutável (SHA-256) no **Cloud Build**, promover via **Cloud Deploy Canary (10% → 50% → 100%)** com verificação automática de latência/erros, usar **Exponential Backoff with Jitter** + **Circuit Breakers** e manter fallback em cache (**Memorystore**) para degradação graciosa!"
                ),
                "decisionTable": [
                    {"when": "Validar nova versão em pequena fatia real de usuários com rollback rápido", "pick": "Cloud Deploy Canary (10% → 50% → 100% + verify)", "avoid": "Recreate (causa downtime) ou Big-Bang 100%"},
                    {"when": "Evitar 'Thundering Herd' / tempestade de retries quando uma API oscila", "pick": "Truncated Exponential Backoff com Jitter + Circuit Breaker", "avoid": "Loop de retry imediato em intervalo fixo"},
                    {"when": "Banco relacional sobrecarregado por 90% de leituras repetidas de catálogo", "pick": "Memorystore for Redis/Valkey (cache) + Cloud CDN na borda", "avoid": "Apenas dobrar vCPUs do banco indefinidamente"},
                    {"when": "Garantir que o mesmo artefato testado em staging suba idêntico em prod", "pick": "Artifact Registry + Digest SHA-256 imutável + Cloud Deploy", "avoid": "Rebuildar o container em prod ou usar tag mutável :latest"},
                ],
                "glossaryEn": [
                    {"en": "Canary Release", "pt": "Liberação Canário", "tip": "Expõe pequena % do tráfego à nova versão para detectar regressões reais com raio de impacto mínimo."},
                    {"en": "Exponential Backoff with Jitter", "pt": "Espera Exponencial com Aleatoriedade", "tip": "Espaça retries progressivamente com variação aleatória para evitar tempestades sincronizadas."},
                    {"en": "Graceful Degradation", "pt": "Degradação Graciosa", "tip": "Se uma dependência não-crítica falha, a aplicação serve fallback/cache sem derrubar o fluxo principal."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Em upgrades com **Zero-Downtime** onde o schema do banco muda (ex.: renomear coluna), Rolling Update e Canary fazem versão antiga e nova rodarem **AO MESMO TEMPO**! Use o padrão **Expand and Contract (Backward-Compatible Schema)**: primeiro adicione a nova coluna, faça backfill/dual-write, atualize todos os pods e SÓ DEPOIS remova a coluna antiga!",
                "rule": "⭐ Regra de Ouro 4.2: Artefato imutável (SHA-256) + Cloud Deploy Canary · Retry seguro = Exponential Backoff + Jitter · Queda de dependência = Circuit Breaker + Graceful Degradation · Schema zero-downtime = Expand & Contract!",
            },
        ],
    },

    # =========================================================================
    # SECTION 5: MANAGING IMPLEMENTATION (13%)
    # =========================================================================
    "pca_implementacao": {
        "sectionBadge": "Seção 5 · 13% da Prova · Migração de Bancos/VMs/Dados, GKE Fleet & Cutover",
        "hintAudioId": "hint_pca_implementacao",
        "lessons": [
            {
                "audioId": "pca_d5_1",
                "tabLabel": "5.1 DMS, Datastream & Transferências",
                "headline": "Migração Zero-Downtime de Bancos (DMS vs. Datastream CDC) e Transferência de Petabytes (STS vs. Appliance)",
                "script": (
                    "Na Seção 5, você coloca o plano de arquitetura em execução sem parar a operação nem corromper dados.\n\n"
                    "1. **Migração de Bancos de Dados (Homogênea vs. Heterogênea / CDC):**\n"
                    "• **Database Migration Service (DMS):** serviço serverless gerenciado do Google para migrar bancos operacionais (MySQL, PostgreSQL, SQL Server, Oracle → Cloud SQL / AlloyDB) com **replicação contínua (Continuous Migration)** e **cutover de poucos minutos (near-zero downtime)**! É a escolha nº 1 para os bancos clínicos da **EHR Healthcare**.\n"
                    "• **Datastream (CDC — Change Data Capture):** captura mudanças em tempo real (binlog/WAL/redo log) de Oracle, MySQL, PostgreSQL, SQL Server e replica continuamente para **BigQuery, Cloud Storage ou Cloud SQL/Spanner** — excelente para analytics em tempo real, migrações heterogêneas e manter o legado sincronizado durante um Strangler Fig!\n\n"
                    "2. **Transferência de Grandes Volumes de Arquivos (A Regra da Largura de Banda!):**\n"
                    "• **gcloud storage (cp/rsync):** ideal para transferências pontuais até ~1 TB com bom link.\n"
                    "• **Storage Transfer Service (STS):** gerenciado e escalável para transferir de **AWS S3, Azure Blob, HTTP ou datacenters on-premises (via Transfer Agents)** para Cloud Storage — ótimo quando há boa largura de banda (ex.: Interconnect ou >=1 Gbps) e sincronizações incrementais contínuas.\n"
                    "• **Transfer Appliance:** hardware criptografado enviado fisicamente pelo Google (40 TB até 300 TB por unidade) — escolha obrigatória quando o volume é gigante (centenas de TB ou PB, como o acervo histórico da **Altostrat Media**) e o **link de internet é lento ou levaria meses** para transferir pela rede! Padrão híbrido vencedor: envie o bulk histórico pelo **Transfer Appliance** e sincronize o delta dos últimos dias via **Storage Transfer Service**!"
                ),
                "codeLang": "Bash · Database Migration Service (EHR Healthcare Zero-Downtime)",
                "codeSnippet": (
                    "# 1. Criar job DMS contínuo (CDC) para replicar PostgreSQL on-prem -> AlloyDB / Cloud SQL\n"
                    "gcloud database-migration migration-jobs create ehr-pg-live-mig \\\n"
                    "  --region=us-central1 \\\n"
                    "  --type=CONTINUOUS \\\n"
                    "  --source=ehr-onprem-pg-profile \\\n"
                    "  --destination=ehr-alloydb-dest-profile \\\n"
                    "  --peer-vpc=projects/ehr-net-host/global/networks/shared-vpc-prod\n\n"
                    "# 2. Após replication lag ≈ 0 na janela de manutenção, promover o destino:\n"
                    "gcloud database-migration migration-jobs promote ehr-pg-live-mig --region=us-central1"
                ),
                "realExample": (
                    "❌ ERRADO (Altostrat Media): Tentar enviar 600 TB de vídeos brutos por um link de 100 Mbps compartilhado com o escritório — a transferência levaria mais de 1,5 ano e saturaria toda a rede corporativa!\n"
                    "✅ CERTO (Altostrat Media): Fazer a conta rápida (600 TB a 100 Mbps > 500 dias!), pedir **Transfer Appliances** para a carga histórica offline criptografada e usar **Storage Transfer Service** (com limite de banda fora do horário comercial) para sincronizar apenas os arquivos novos criados durante o transporte!"
                ),
                "decisionTable": [
                    {"when": "Migrar MySQL/Postgres/Oracle on-prem para Cloud SQL/AlloyDB com downtime mínimo", "pick": "Database Migration Service (DMS) — tipo CONTINUOUS", "avoid": "pg_dump/mysqldump offline por 18 horas"},
                    {"when": "Replicar alterações (CDC) de Oracle/MySQL/Postgres em tempo real para BigQuery/GCS", "pick": "Datastream (serverless CDC)", "avoid": "Jobs batch noturnos truncando tabelas inteiras"},
                    {"when": "Mover 500 TB de datacenter com link lento (<1 Gbps) em poucas semanas", "pick": "Transfer Appliance (bulk) + Storage Transfer Service (delta)", "avoid": "gcloud storage cp pela internet pública"},
                    {"when": "Migrar 100 TB da AWS S3 ou Azure Blob para Cloud Storage", "pick": "Storage Transfer Service (cloud-to-cloud)", "avoid": "Baixar para VM local e subir novamente"},
                ],
                "glossaryEn": [
                    {"en": "DMS Continuous Migration", "pt": "Migração Contínua de Banco", "tip": "Faz carga inicial + CDC em tempo real até o lag zerar; cutover dura poucos minutos."},
                    {"en": "Datastream CDC", "pt": "Captura Contínua de Mudanças", "tip": "Streaming serverless de inserts/updates/deletes para BigQuery, GCS ou bancos gerenciados."},
                    {"en": "Transfer Appliance", "pt": "Appliance Físico Criptografado", "tip": "Quando a matemática do link (TB ÷ Mbps) excede semanas/meses ou há cota de rede."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Sempre faça a conta mental de transferência! `100 Mbps ≈ 1 TB/dia` (com overhead real, ~0.8 TB/dia). `1 Gbps ≈ 8–10 TB/dia`. Se a questão diz '300 TB em 3 semanas com link de 100 Mbps', pela rede levaria ~1 ano → **Transfer Appliance**! Mas se os dados já estão na **AWS S3**, SEMPRE use **Storage Transfer Service** (nunca Transfer Appliance entre nuvens)!",
                "rule": "⭐ Regra de Ouro 5.1: Banco OLTP near-zero downtime = DMS Continuous · Streaming CDC para BigQuery/GCS = Datastream · On-prem gigante + link lento = Transfer Appliance + STS delta · AWS/Azure → GCS = Storage Transfer Service!",
            },
            {
                "audioId": "pca_d5_2",
                "tabLabel": "5.2 Migrate to VMs, GKE Fleet & Rollback",
                "headline": "Migração de Workloads (Migrate to VMs), GKE Enterprise / Fleet Management e Planos de Cutover & Rollback",
                "script": (
                    "Além de dados, o arquiteto coordena a migração de **VMs, containers multi-cluster e a virada (cutover) com plano de contingência**.\n\n"
                    "1. **Migração de Workloads (Compute & Containers):**\n"
                    "• **Migration Center:** plataforma unificada de descoberta (discovery), inventário de dependências, cálculo de TCO e recomendação de right-sizing ANTES de migrar.\n"
                    "• **Migrate to Virtual Machines:** replica discos de VMware vSphere, AWS EC2 ou Azure VMs em segundo plano continuamente para Compute Engine, permite **Test Clones** em rede isolada antes do cutover e migra com downtime mínimo!\n"
                    "• **Google Cloud VMware Engine (GCVE):** quando o cliente precisa mover centenas de VMs VMware **sem alterar rede/ferramentas VMware (vCenter/NSX/vSAN)** nem licenciamento, rodando bare-metal VMware gerenciado dentro do Google Cloud!\n\n"
                    "2. **GKE Enterprise & Fleet Management (Multi-Cluster / Híbrido):**\n"
                    "• Quando uma empresa opera múltiplos clusters GKE (ex.: multi-região na Cymbal Retail ou híbrido on-prem + GCP na EHR Healthcare), gerencie-os como uma **Fleet (Frota)**!\n"
                    "• **Config Sync (GitOps):** aplica configurações e namespaces Kubernetes idênticos em todos os clusters a partir de um repositório Git.\n"
                    "• **Policy Controller (OPA Gatekeeper):** bloqueia manifests fora de compliance em todos os clusters da frota (ex.: proibir containers `privileged`).\n"
                    "• **Multi Cluster Ingress / Gateway & Cloud Service Mesh:** roteamento global entre clusters e mTLS automático.\n\n"
                    "3. **Cutover Seguro & Plano de Rollback:**\n"
                    "• Nunca faça cutover sem: (1) **reduzir o TTL do Cloud DNS** 24–48h antes da virada (ex.: para 60s), (2) validar em ambiente paralelo/Test Clone, (3) definir **critérios objetivos de Go/No-Go** e (4) testar **replicação reversa ou fallback** para rollback rápido caso ocorra regressão pós-virada!"
                ),
                "codeLang": "Bash · GKE Enterprise Fleet + Config Sync + Policy Controller",
                "codeSnippet": (
                    "# 1. Registrar cluster regional GKE na Fleet corporativa (EHR Healthcare)\n"
                    "gcloud container fleet memberships register ehr-prod-us \\\n"
                    "  --gke-cluster=us-central1/ehr-prod-us \\\n"
                    "  --enable-workload-identity\n\n"
                    "# 2. Habilitar Config Management (Config Sync GitOps + Policy Controller OPA)\n"
                    "gcloud beta container fleet config-management enable\n"
                    "gcloud beta container fleet config-management apply \\\n"
                    "  --membership=ehr-prod-us \\\n"
                    "  --config=fleet-config-management.yaml"
                ),
                "realExample": (
                    "❌ ERRADO: Migrar 200 VMs VMware de produção direto no sábado sem fazer discovery de dependências nem baixar o TTL de 24 horas do DNS — na hora do rollback, metade dos clientes fica apontando para o IP errado por um dia inteiro!\n"
                    "✅ CERTO: Mapear dependências no **Migration Center**, replicar continuamente com **Migrate to Virtual Machines** (validando com **Test Clones**), reduzir o **DNS TTL para 60s** 48h antes da janela e executar **cutover por ondas (waves)** começando por apps não críticos!"
                ),
                "decisionTable": [
                    {"when": "Inventariar servidores on-prem, dependências de rede e estimar TCO no GCP", "pick": "Migration Center", "avoid": "Planilhas manuais sem descoberta de tráfego"},
                    {"when": "Lift-and-Shift de VMs VMware/AWS/Azure para Compute Engine com Test Clones", "pick": "Migrate to Virtual Machines", "avoid": "Exportar VMDK manualmente para GCS um por um"},
                    {"when": "Manter stack VMware nativa (vCenter/vMotion/NSX) sem converter para GCE", "pick": "Google Cloud VMware Engine (GCVE)", "avoid": "Reescrever tudo para Cloud Run no prazo curto"},
                    {"when": "Aplicar políticas OPA e GitOps consistentes em 15 clusters GKE/híbridos", "pick": "GKE Enterprise Fleet (Config Sync + Policy Controller)", "avoid": "Scripts kubectl manuais cluster por cluster"},
                ],
                "glossaryEn": [
                    {"en": "GKE Fleet / Config Sync", "pt": "Frota GKE & GitOps Centralizado", "tip": "Sincroniza configurações e políticas OPA (Policy Controller) em todos os clusters via Git."},
                    {"en": "DNS TTL Pre-Lowering", "pt": "Redução Prévia de TTL de DNS", "tip": "Baixar TTL (ex.: 60s) 24–48h antes do cutover permite virada e rollback em minutos!"},
                    {"en": "Wave-Based Cutover", "pt": "Migração em Ondas", "tip": "Migra grupos de apps por dependência (baixo risco → crítico) em vez de tudo de uma vez."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se o cliente tem **VMware on-premises** e quer ir para o Google Cloud **mantendo as ferramentas/operações VMware existentes (vSphere, vCenter, NSX)** sem refatoração nem retreinamento da equipe, escolha **Google Cloud VMware Engine (GCVE)** — não `Migrate to Virtual Machines` (que converte para Compute Engine nativo)!",
                "rule": "⭐ Regra de Ouro 5.2: Discovery/TCO = Migration Center · VM → GCE = Migrate to VMs · Manter stack VMware = GCVE · Multi-cluster GKE consistente = Fleet (Config Sync + Policy Controller) · Cutover = baixar TTL antes + Waves + Rollback!",
            },
        ],
    },

    # =========================================================================
    # SECTION 6: ENSURING SOLUTION AND OPERATIONS RELIABILITY (12%)
    # =========================================================================
    "pca_operacoes": {
        "sectionBadge": "Seção 6 · 12% da Prova · SRE, Golden Signals, Observabilidade & DR Drills",
        "hintAudioId": "hint_pca_operacoes",
        "lessons": [
            {
                "audioId": "pca_d6_1",
                "tabLabel": "6.1 SRE: Golden Signals, SLOs & Observabilidade",
                "headline": "Os 4 Golden Signals, SLIs/SLOs/SLAs, Error Budgets e a Suíte Cloud Observability (Monitoring, Logging, Trace, Profiler)",
                "script": (
                    "A Seção 6 testa a mentalidade **SRE (Site Reliability Engineering)** criada pelo Google!\n\n"
                    "1. **SLI vs. SLO vs. SLA vs. Error Budget:**\n"
                    "• **SLI (Service Level Indicator):** a métrica quantitativa real que importa para o **usuário** (ex.: `% de requisições HTTP /checkout com latência < 300ms e status != 5xx`).\n"
                    "• **SLO (Service Level Objective):** a meta interna de confiabilidade para o SLI em uma janela (ex.: `99.9% em 30 dias` → **Error Budget = 0.1% ≈ 43,2 minutos/mês**).\n"
                    "• **SLA (Service Level Agreement):** contrato externo com cliente envolvendo multa/crédito — o SLA é sempre **mais frouxo** que o SLO (ex.: SLO 99.95%, SLA 99.9%) para dar margem de reação!\n"
                    "• **Error Budget Policy:** enquanto há orçamento de erro, o time lança novas features rápido; **quando o Error Budget acaba**, **CONGELE lançamentos não críticos** e redirecione 100% da engenharia para estabilidade, testes e correção de bugs! Nunca tente 100% de disponibilidade (custo infinito e zero inovação).\n\n"
                    "2. **Os 4 Golden Signals (Sinais de Ouro):**\n"
                    "• **Latency** (distinga latência de respostas 200 vs erros 500 rápidos!), **Traffic** (req/s), **Errors** (taxa de falhas explícitas/implícitas) e **Saturation** (quão cheio está o recurso gargalo — CPU, fila, conexões DB).\n\n"
                    "3. **Qual Ferramenta de Cloud Observability Usar?**\n"
                    "• **Cloud Monitoring (+ Managed Service for Prometheus):** métricas, dashboards, SLOs e **alertas por Burn Rate** (taxa de queima do Error Budget — evita fadiga de alertas!). Use um **Scoping Project** dedicado para monitorar vários projetos de uma só vez.\n"
                    "• **Cloud Logging:** logs estruturados, Log-based Metrics e Log Sinks.\n"
                    "• **Cloud Trace:** rastreamento distribuído ponta a ponta entre microsserviços para achar **QUAL chamada RPC/serviço** causou latência alta!\n"
                    "• **Cloud Profiler:** profiling contínuo de baixíssimo overhead em produção para achar **QUAL função/linha de código** consome mais CPU ou memória (heap)!\n"
                    "• **Error Reporting:** agrupa e alerta automaticamente sobre stack traces/exceções novas."
                ),
                "codeLang": "HCL · Terraform Cloud Monitoring SLO & Burn-Rate Alert (KnightMotives)",
                "codeSnippet": (
                    "resource \"google_monitoring_slo\" \"telemetry_availability\" {\n"
                    "  service      = google_monitoring_custom_service.telematics_api.service_id\n"
                    "  display_name = \"99.9% Good Telematics Requests (28d)\"\n"
                    "  goal                = 0.999   # Error Budget = 0.1%\n"
                    "  rolling_period_days = 28\n"
                    "  request_based_sli {\n"
                    "    good_total_ratio {\n"
                    "      good_service_filter  = \"metric.type=\\\"loadbalancing.googleapis.com/https/request_count\\\" AND metric.label.response_code_class!=\\\"500\\\"\"\n"
                    "      total_service_filter = \"metric.type=\\\"loadbalancing.googleapis.com/https/request_count\\\"\"\n"
                    "    }\n"
                    "  }\n"
                    "}"
                ),
                "realExample": (
                    "❌ ERRADO: Configurar alerta de PagerDuty toda vez que a CPU de qualquer VM passar de 70% por 1 minuto — gera 400 alertas falsos por semana (alert fatigue) enquanto clientes sofrem erro 503 sem ninguém notar!\n"
                    "✅ CERTO: Alertar diretamente sobre **sintomas visíveis ao usuário** usando **Multi-Window SLO Burn Rate Alerts** (ex.: se o Error Budget está queimando rápido o suficiente para esgotar em horas), usar **Cloud Trace** para isolar o microsserviço lento e **Cloud Profiler** para achar a função gargalo!"
                ),
                "decisionTable": [
                    {"when": "Error Budget do mês foi 100% consumido após 2 incidentes", "pick": "Congelar deploys de novas features e priorizar confiabilidade/testes", "avoid": "Reduzir o SLO artificialmente ou demitir o engenheiro"},
                    {"when": "Descobrir QUAL microsserviço na cadeia RPC está causando p99 de 3s", "pick": "Cloud Trace (distributed tracing)", "avoid": "Cloud Profiler (olha CPU/memória interna de 1 serviço)"},
                    {"when": "Descobrir QUAL função/método dentro do serviço Java/Go consome 85% de CPU", "pick": "Cloud Profiler (continuous profiling em produção)", "avoid": "Apenas logs de texto ou Cloud Trace"},
                    {"when": "Monitorar métricas de 30 projetos GCP num painel central de SRE", "pick": "Cloud Monitoring Metrics Scope (Scoping Project dedicado)", "avoid": "Exportar todas as métricas para planilhas ou acessar projeto por projeto"},
                ],
                "glossaryEn": [
                    {"en": "Burn Rate Alert", "pt": "Alerta de Taxa de Queima", "tip": "Dispara quando o Error Budget está sendo consumido rápido demais — reduz falsos positivos."},
                    {"en": "Cloud Trace vs. Cloud Profiler", "pt": "Rastreio Distribuído vs. Perfil de Código", "tip": "Trace = latência ENTRE serviços; Profiler = consumo de CPU/memória DENTRO de funções do código."},
                    {"en": "Four Golden Signals", "pt": "4 Sinais de Ouro (SRE)", "tip": "Latency, Traffic, Errors, Saturation — o mínimo essencial de monitoramento."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: A prova adora confundir **Cloud Trace** com **Cloud Profiler**! Macete infalível: gargalo **ENTRE microsserviços / chamadas RPC / HTTP** → **Cloud Trace**; gargalo **DENTRO do código (CPU/heap/alocação de memória de funções)** → **Cloud Profiler**!",
                "rule": "⭐ Regra de Ouro 6.1: SLO sempre mais rígido que SLA · Error Budget zerado = congelar features e focar em confiabilidade · Latência entre serviços = Cloud Trace · CPU/memória no código = Cloud Profiler!",
            },
            {
                "audioId": "pca_d6_2",
                "tabLabel": "6.2 Incidentes, Blameless & DR Drills",
                "headline": "Gestão de Incidentes, Postmortems Blameless, DR Drills (GameDays) e Planejamento de Capacidade",
                "script": (
                    "Um plano de Disaster Recovery que nunca foi testado é apenas uma esperança! A prova PCA valoriza práticas operacionais maduras de **SRE**:\n\n"
                    "1. **Gestão Estruturada de Incidentes:**\n"
                    "• Papéis claros durante crises graves: **Incident Commander (IC)** (coordena decisões), **Operations Lead** (executa mitigação técnica) e **Communications Lead** (atualiza stakeholders/clientes).\n"
                    "• **Prioridade nº 1:** **mitigar o impacto no usuário primeiro** (ex.: rollback imediato, failover de região ou desvios de tráfego) — investigue a causa raiz profunda DEPOIS que o serviço voltar!\n\n"
                    "2. **Blameless Postmortems (Postmortems Sem Culpa):**\n"
                    "• O objetivo NUNCA é punir quem apertou o botão errado; a premissa SRE é que **pessoas bem-intencionadas erram quando o sistema permite erros fáceis**!\n"
                    "• Todo postmortem deve ser escrito rapidamente após um incidente grave (ou esgotamento de Error Budget), documentar linha do tempo, causa raiz sistêmica, impacto ao usuário e **itens de ação com dono e prazo** (ex.: adicionar validação no CI/CD, canary automático ou guardrail de Org Policy) compartilhados amplamente para aprendizado organizacional.\n\n"
                    "3. **DR Drills (Simulações de Desastre) & Planejamento de Capacidade:**\n"
                    "• **DR Drills / GameDays periódicos:** testar restauração de backups e failover regional em condições reais (ex.: EHR Healthcare provando RTO < 15 min e RPO < 5 min), medindo o tempo real vs. alvo e atualizando **runbooks automatizados**!\n"
                    "• **Capacity Planning & Quotas:** antes de eventos previsíveis (Black Friday da Cymbal Retail ou onboarding de grande rede hospitalar na EHR Healthcare), faça **load testing**, revise **Cloud Quotas** (vCPUs, IPs, Spanner units, Pub/Sub throughput) com antecedência e use **Compute Engine Reservations** para garantir hardware zonal/regional sob alta demanda!\n"
                    "• **Zero-Downtime GKE Maintenance:** configure **PodDisruptionBudgets (PDBs)**, **Maintenance Windows/Exclusions** e **Release Channels** para que upgrades automáticos de nós nunca derrubem a disponibilidade!"
                ),
                "codeLang": "YAML · GKE PodDisruptionBudget + HPA (Alta Disponibilidade Operacional)",
                "codeSnippet": (
                    "apiVersion: policy/v1\n"
                    "kind: PodDisruptionBudget\n"
                    "metadata:\n"
                    "  name: ehr-api-pdb\n"
                    "spec:\n"
                    "  minAvailable: \"75%\"   # Garante que upgrades/drenagem de nós nunca derrubem o serviço!\n"
                    "  selector:\n"
                    "    matchLabels:\n"
                    "      app: ehr-clinical-api\n"
                    "---\n"
                    "apiVersion: autoscaling/v2\n"
                    "kind: HorizontalPodAutoscaler\n"
                    "metadata:\n"
                    "  name: ehr-api-hpa\n"
                    "spec:\n"
                    "  scaleTargetRef: { apiVersion: apps/v1, kind: Deployment, name: ehr-clinical-api }\n"
                    "  minReplicas: 4\n"
                    "  maxReplicas: 40\n"
                    "  metrics:\n"
                    "    - type: Resource\n"
                    "      resource: { name: cpu, target: { type: Utilization, averageUtilization: 65 } }"
                ),
                "realExample": (
                    "❌ ERRADO: Após um engenheiro apagar uma tabela em produção por engano, a diretoria aplica advertência formal, esconde o relatório do resto da empresa e não cria nenhuma trava técnica — 3 meses depois outro engenheiro repete o mesmo erro!\n"
                    "✅ CERTO: Conduzir um **Blameless Postmortem** público internamente focando nas falhas de processo/ferramenta, removendo privilégios diretos de escrita humana em produção (somente CI/CD + aprovações), habilitando backups imutáveis/PITR e realizando **DR Drills trimestrais** para medir RTO/RPO reais!"
                ),
                "decisionTable": [
                    {"when": "Incidente severo em produção está derrubando 40% dos pedidos agora", "pick": "Mitigar primeiro (rollback / failover) + Incident Commander", "avoid": "Passar 2 horas debugando causa raiz com o site fora do ar"},
                    {"when": "Erro humano causou indisponibilidade de 45 minutos", "pick": "Blameless Postmortem + automação/guardrails para impedir recorrência", "avoid": "Punir o engenheiro ou exigir aprovação manual de 5 gerentes"},
                    {"when": "Garantir capacidade garantida de VMs para Black Friday sem risco de stockout", "pick": "Compute Engine Reservations + solicitação prévia de Cloud Quotas + Load Test", "avoid": "Confiar apenas no autoscaler sem reservar capacidade nem checar cotas"},
                    {"when": "Upgrades automáticos de nós GKE estão causando erros 502 breves", "pick": "PodDisruptionBudget (PDB) + readinessProbe + preStop hook + Maintenance Windows", "avoid": "Desativar atualizações de segurança do GKE para sempre"},
                ],
                "glossaryEn": [
                    {"en": "Blameless Postmortem", "pt": "Postmortem Sem Culpa", "tip": "Foca em falhas sistêmicas/processo e gera ações preventivas automatizadas, nunca punição."},
                    {"en": "DR Drill / GameDay", "pt": "Simulação Real de Desastre", "tip": "Valida periodicamente se RTO, RPO, backups e runbooks realmente funcionam sob pressão."},
                    {"en": "PodDisruptionBudget (PDB)", "pt": "Orçamento de Interrupção de Pods", "tip": "Garante número mínimo de réplicas saudáveis durante drenagens e upgrades de nós GKE."},
                    {"en": "Compute Engine Reservations", "pt": "Reservas de Capacidade Zonal", "tip": "Garante disponibilidade física de vCPUs/GPUs durante picos críticos como Black Friday."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Um autoscaler (MIG ou GKE HPA/Cluster Autoscaler) **FALHA** se o projeto atingir o limite de **Cloud Quotas** ou se houver falta temporária de capacidade zonal na Black Friday! A resposta completa de Capacity Planning sempre combina **Load Testing + revisão prévia de Cloud Quotas + Compute Engine Reservations**!",
                "rule": "⭐ Regra de Ouro 6.2: Crise = Mitigar primeiro · Erro humano = Blameless Postmortem + automação · Backup só existe se testado em DR Drill · Pico garantido = Load Test + Quotas + Reservations · GKE sem queda = PDB + readinessProbe!",
            },
        ],
    },
}
