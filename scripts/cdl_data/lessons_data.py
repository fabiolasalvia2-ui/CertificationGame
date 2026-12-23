# -*- coding: utf-8 -*-
"""Google Cloud Digital Leader (CDL) — 2026 Official 6-Domain Exam Guide.

Contains:
  - 6 official 2026 CDL exam domains with exact weights (17 / 16 / 16 / 17 / 17 / 17% = 100%)
  - 6 Age-of-Empires islands (with arenaKey & minimap coordinates aligned to archipelago_pmle)
  - 6 Boss Roster entries
  - 12 super-didactic Portuguese lessons (2 per island: cdl_d1_1..cdl_d6_2) with:
      * Clear business-leader narrative scripts
      * Errado vs. Certo executive real-world comparisons
      * Exam Decision Tables (Quando usar / Escolher / Evitar)
      * English Exam Keywords Glossary (glossaryEn)
      * Classic CDL Exam Traps & Golden Rules
"""

from __future__ import annotations

OFFICIAL_SECTIONS = [
    {
        "sectionNumber": 1,
        "title": "Domínio 1 · Transformação Digital com Google Cloud",
        "titleEn": "Digital Transformation with Google Cloud",
        "weightPercent": 17,
        "weightLabel": "~17% da prova",
        "xpMultiplier": 1.2,
        "accentHex": "#38BDF8",
        "categoryIds": ["cdl_transformacao"],
        "summary": "CapEx vs. OpEx, TCO, nuvem pública/privada/híbrida/multicloud, código aberto sem vendor lock-in, IaaS/PaaS/SaaS, Modelo de Responsabilidade Compartilhada e sustentabilidade livre de carbono.",
        "focus": "Valor de negócio da nuvem, CapEx vs. OpEx, TCO, modelos híbrido/multicloud, open source, IaaS/PaaS/SaaS, Shared Responsibility Model e energia 24/7 livre de carbono",
    },
    {
        "sectionNumber": 2,
        "title": "Domínio 2 · Transformação com Dados no Google Cloud",
        "titleEn": "Exploring Data Transformation with Google Cloud",
        "weightPercent": 16,
        "weightLabel": "~16% da prova",
        "xpMultiplier": 1.2,
        "accentHex": "#06B6D4",
        "categoryIds": ["cdl_dados"],
        "summary": "Dados estruturados, semiestruturados e não estruturados; classes do Cloud Storage (Standard/Nearline/Coldline/Archive); Cloud SQL, Spanner, Firestore e Bigtable; BigQuery, Looker, Pub/Sub e Dataflow.",
        "focus": "Cadeia de valor dos dados, Cloud Storage e classes de armazenamento, bancos relacionais vs. NoSQL, BigQuery Data Warehouse, Looker BI, Pub/Sub e Dataflow",
    },
    {
        "sectionNumber": 3,
        "title": "Domínio 3 · Inovando com IA no Google Cloud",
        "titleEn": "Innovating with Google Cloud Artificial Intelligence",
        "weightPercent": 16,
        "weightLabel": "~16% da prova",
        "xpMultiplier": 1.25,
        "accentHex": "#A855F7",
        "categoryIds": ["cdl_ia"],
        "summary": "Valor de negócio de IA, ML e GenAI; estratégia Buy (Gemini Enterprise e APIs pré-treinadas: Vision, Translation, Document AI) vs. Configure (AutoML, BigQuery ML, Model Garden) vs. Build (Vertex AI / Agent Platform); IA Responsável e Grounding.",
        "focus": "IA/ML/GenAI nos negócios, matriz Buy vs. Configure vs. Build, APIs pré-treinadas, AutoML/BigQuery ML, Vertex AI / Agent Platform, Grounding/RAG e princípios de IA Responsável",
    },
    {
        "sectionNumber": 4,
        "title": "Domínio 4 · Modernizando Infraestrutura e Aplicações",
        "titleEn": "Modernize Infrastructure and Applications",
        "weightPercent": 17,
        "weightLabel": "~17% da prova",
        "xpMultiplier": 1.25,
        "accentHex": "#10B981",
        "categoryIds": ["cdl_modernizacao"],
        "summary": "Rehost (Lift & Shift) vs. Replatform vs. Refactor; Compute Engine (VMs), GKE (Containers), Cloud Run e Cloud Run Functions (Serverless); gestão de APIs com Apigee; VMware Engine, Bare Metal Solution e GKE Enterprise (Anthos).",
        "focus": "Estratégias de migração, VMs vs. Containers vs. Serverless, gestão e monetização de APIs (Apigee), cargas legadas (VMware Engine/Bare Metal) e nuvem híbrida com GKE Enterprise",
    },
    {
        "sectionNumber": 5,
        "title": "Domínio 5 · Confiança e Segurança no Google Cloud",
        "titleEn": "Trust and Security with Google Cloud",
        "weightPercent": 17,
        "weightLabel": "~17% da prova",
        "xpMultiplier": 1.3,
        "accentHex": "#14B8A6",
        "categoryIds": ["cdl_seguranca"],
        "summary": "Tríade CIA, Zero Trust / BeyondCorp, IAM e Princípio do Menor Privilégio, criptografia em repouso/trânsito/uso (Confidential Computing), Cloud Armor (DDoS/WAF), Security Command Center, Google SecOps (Chronicle) e compliance (GDPR, HIPAA, ISO 27001, PCI-DSS).",
        "focus": "Tríade CIA, Zero Trust/BeyondCorp, IAM, criptografia em 3 estados (incl. Confidential Computing), Cloud Armor, Security Command Center, Google SecOps e conformidade regulatória",
    },
    {
        "sectionNumber": 6,
        "title": "Domínio 6 · Escalando com Operações no Google Cloud",
        "titleEn": "Scaling with Google Cloud Operations",
        "weightPercent": 17,
        "weightLabel": "~17% da prova",
        "xpMultiplier": 1.25,
        "accentHex": "#F59E0B",
        "categoryIds": ["cdl_operacoes"],
        "summary": "Cloud FinOps (Budgets & Alerts, Labels, CUDs, SUDs, Recommender), SRE (SLI/SLO/SLA, Error Budgets, Blameless Postmortems), Cloud Monitoring & Cloud Logging, DevOps e CI/CD, planos Google Cloud Support e ferramenta Carbon Footprint.",
        "focus": "FinOps e controle de custos, descontos (CUD/SUD), cultura SRE e observabilidade, DevOps/CI-CD, planos de suporte Google Cloud e relatório Carbon Footprint",
    },
]

TERRITORIES = [
    {
        "id": "cdl_transformacao",
        "num": 1,
        "name": "Ágora da Transformação Digital",
        "short": "D1 · Transformação (17%)",
        "sectionNumber": 1,
        "col": "#38BDF8",
        "mx": 0.18,
        "my": 0.28,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_cdl_agora",
    },
    {
        "id": "cdl_dados",
        "num": 2,
        "name": "Estuário de Dados & BigQuery",
        "short": "D2 · Dados & BI (16%)",
        "sectionNumber": 2,
        "col": "#06B6D4",
        "mx": 0.50,
        "my": 0.28,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pde_stream",
    },
    {
        "id": "cdl_ia",
        "num": 3,
        "name": "Observatório de IA & Gemini",
        "short": "D3 · IA & GenAI (16%)",
        "sectionNumber": 3,
        "col": "#A855F7",
        "mx": 0.82,
        "my": 0.26,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_modelos",
    },
    {
        "id": "cdl_modernizacao",
        "num": 4,
        "name": "Forja de Infra & Aplicações",
        "short": "D4 · Modernização (17%)",
        "sectionNumber": 4,
        "col": "#10B981",
        "mx": 0.18,
        "my": 0.72,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_ace_ops",
    },
    {
        "id": "cdl_seguranca",
        "num": 5,
        "name": "Bastião Zero Trust & Compliance",
        "short": "D5 · Segurança (17%)",
        "sectionNumber": 5,
        "col": "#14B8A6",
        "mx": 0.50,
        "my": 0.72,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pcse_fortress",
    },
    {
        "id": "cdl_operacoes",
        "num": 6,
        "name": "Cidadela FinOps & SRE",
        "short": "D6 · Operações (17%)",
        "sectionNumber": 6,
        "col": "#F59E0B",
        "mx": 0.81,
        "my": 0.68,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_cloud_mlops",
    },
]

BOSS_ROSTER = [
    {
        "bossKey": "boss_cdl",
        "terr": "cdl_transformacao",
        "name": "Titã do Legado On-Premises",
        "role": "Guardião do Domínio 1 · Transformação Digital (17%)",
        "kind": "titan",
        "col": "#38BDF8",
        "sig": "fanfare",
        "relic": "Bússola do OpEx & Responsabilidade Compartilhada",
        "move": "Bloqueio de CapEx & Vendor Lock-In",
        "audioId": "cdl_d1_1",
        "audioTitle": "1.1 CapEx vs. OpEx, TCO & Nuvem",
    },
    {
        "bossKey": "boss_pde",
        "terr": "cdl_dados",
        "name": "Leviatã dos Silos de Dados",
        "role": "Guardião do Domínio 2 · Dados & Analytics (16%)",
        "kind": "hydra",
        "col": "#06B6D4",
        "sig": "chime",
        "relic": "Prisma do BigQuery, Spanner & Looker",
        "move": "Tempestade de Planilhas Isoladas",
        "audioId": "cdl_d2_1",
        "audioTitle": "2.1 Tipos de Dados, Storage & Bancos",
    },
    {
        "bossKey": "boss_q3",
        "terr": "cdl_ia",
        "name": "Oráculo da Caixa-Preta",
        "role": "Guardião do Domínio 3 · IA & GenAI (16%)",
        "kind": "chimera",
        "col": "#A855F7",
        "sig": "lightning",
        "relic": "Selo do Grounding & IA Responsável",
        "move": "Miragem da Alucinação Sem Viés Auditado",
        "audioId": "cdl_d3_1",
        "audioTitle": "3.1 Buy, Configure ou Build em IA",
    },
    {
        "bossKey": "boss_ace",
        "terr": "cdl_modernizacao",
        "name": "Colosso do Monólito Rígido",
        "role": "Guardião do Domínio 4 · Infra & Aplicações (17%)",
        "kind": "colossus",
        "col": "#10B981",
        "sig": "horn",
        "relic": "Forja do Cloud Run, GKE & Apigee",
        "move": "Gargalo de Provisionamento Manual",
        "audioId": "cdl_d4_1",
        "audioTitle": "4.1 Estratégias de Migração & Compute",
    },
    {
        "bossKey": "boss_pcse",
        "terr": "cdl_seguranca",
        "name": "Espectro do Perímetro Rompido",
        "role": "Guardião do Domínio 5 · Confiança & Segurança (17%)",
        "kind": "specter",
        "col": "#14B8A6",
        "sig": "shield",
        "relic": "Égide BeyondCorp & Confidential Computing",
        "move": "Exploração de Privilégio Excessivo",
        "audioId": "cdl_d5_1",
        "audioTitle": "5.1 Tríade CIA, Zero Trust & IAM",
    },
    {
        "bossKey": "boss_q78",
        "terr": "cdl_operacoes",
        "name": "Golem da Fatura Descontrolada",
        "role": "Guardião do Domínio 6 · Operações, FinOps & SRE (17%)",
        "kind": "golem",
        "col": "#F59E0B",
        "sig": "bell",
        "relic": "Baluarte do FinOps, Error Budget & Carbon Footprint",
        "move": "Explosão de Custos Sem Alerta nem SLO",
        "audioId": "cdl_d6_1",
        "audioTitle": "6.1 Cloud FinOps & Gestão de Custos",
    },
]

BRIEFINGS = {
    # =========================================================================
    # DOMAIN 1: DIGITAL TRANSFORMATION WITH GOOGLE CLOUD (17%)
    # =========================================================================
    "cdl_transformacao": {
        "sectionBadge": "Domínio 1 · 17% da Prova · Transformação Digital",
        "hintAudioId": "hint_cdl_transformacao",
        "lessons": [
            {
                "audioId": "cdl_d1_1",
                "tabLabel": "1.1 CapEx vs. OpEx, TCO & Nuvem",
                "headline": "Por que empresas migram para a nuvem: CapEx → OpEx, TCO real, Híbrida, Multicloud e Open Source",
                "script": (
                    "Na prova Cloud Digital Leader (CDL), você pensa como um líder de negócios e tecnologia traduzindo decisões de nuvem em impacto financeiro e estratégico.\n\n"
                    "1) **CapEx vs. OpEx:** No modelo tradicional on-premises, você faz **CapEx** (Capital Expenditure) — compra servidores caros adiantado para suportar o pico do ano (como a Black Friday), deixando hardware ocioso nos outros 11 meses. Na nuvem, você migra para **OpEx** (Operational Expenditure): paga sob demanda (*pay-as-you-go*) exatamente pelo que consome, liberando caixa para inovação!\n\n"
                    "2) **TCO (Total Cost of Ownership):** Comparar o preço de um servidor físico com a fatura da nuvem é um erro clássico. O TCO verdadeiro de um data center próprio soma custos diretos (servidores, licenças, storage) E custos ocultos/indiretos (energia, refrigeração, imóvel, segurança física, equipe de manutenção, depreciação e custo de oportunidade por demorar meses para lançar um produto).\n\n"
                    "3) **Modelos de Implantação & Open Source:**\n"
                    "• **Pública (Public Cloud):** infraestrutura compartilhada, elástica e gerenciada pelo Google Cloud (máxima agilidade e escala global).\n"
                    "• **Privada (Private Cloud):** dedicada a uma única organização (on-premises ou hospedada).\n"
                    "• **Híbrida (Hybrid Cloud):** combina on-premises + nuvem pública conectados (ideal quando há leis locais ou legado que ainda não pode sair do data center).\n"
                    "• **Multicloud:** usa duas ou mais nuvens públicas (ex.: Google Cloud + AWS) para aproveitar o melhor de cada provedor, aumentar resiliência e evitar **vendor lock-in**.\n"
                    "• **Open Source (Código Aberto):** tecnologias abertas como Kubernetes, TensorFlow e Apache Beam garantem portabilidade entre ambientes e reduzem dependência de um único fornecedor!"
                ),
                "realExample": (
                    "❌ ERRADO: Um varejista com picos de tráfego só no Natal compra 200 servidores físicos extras (CapEx alto, hardware parado o resto do ano) e acha que economizou olhando apenas a nota fiscal das máquinas.\n"
                    "✅ CERTO: O varejista adota Google Cloud em modelo OpEx (escala automaticamente em dezembro e reduz em janeiro), avalia o TCO completo (incluindo energia, espaço e tempo de lançamento) e padroniza em código aberto (Kubernetes) para evitar vendor lock-in."
                ),
                "decisionTable": [
                    {"when": "Evitar compra adiantada de hardware para picos sazonais", "pick": "Modelo OpEx (pay-as-you-go) em nuvem pública", "avoid": "Investimento CapEx em data center próprio"},
                    {"when": "CFO compara apenas preço de servidor físico vs. fatura mensal da nuvem", "pick": "Análise completa de TCO (custos diretos + energia, imóvel, equipe e agilidade)", "avoid": "Comparar apenas hardware bruto"},
                    {"when": "Manter sistema regulado no data center local enquanto inova na nuvem", "pick": "Nuvem Híbrida (Hybrid Cloud)", "avoid": "Forçar migração total imediata ou ficar 100% on-prem"},
                    {"when": "Evitar dependência de um único provedor (vendor lock-in)", "pick": "Padrões Open Source (Kubernetes/containers) e arquitetura Multicloud", "avoid": "Serviços proprietários fechados sem portabilidade"},
                ],
                "glossaryEn": [
                    {"en": "CapEx vs. OpEx", "pt": "Investimento de capital vs. Despesa operacional", "tip": "CapEx = compra adiantada de ativos; OpEx = pagamento sob demanda conforme o uso."},
                    {"en": "Total Cost of Ownership (TCO)", "pt": "Custo Total de Propriedade", "tip": "Inclui hardware, energia, refrigeração, espaço físico, equipe, licenças e tempo ocioso."},
                    {"en": "Vendor Lock-in", "pt": "Aprisionamento a fornecedor", "tip": "Mitigado com open source, containers e estratégias híbrida/multicloud."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Confundir **Hybrid Cloud** com **Multicloud**! Hybrid = seu data center on-premises + nuvem pública. Multicloud = 2 ou mais provedores de nuvem pública (ex.: Google Cloud + Azure/AWS) trabalhando juntos!",
                "rule": "⭐ Regra de Ouro 1.1: Picos sob demanda = OpEx · Conta real do data center = TCO · On-prem + Nuvem = Híbrida · 2+ Nuvens = Multicloud · Portabilidade = Open Source!",
            },
            {
                "audioId": "cdl_d1_2",
                "tabLabel": "1.2 IaaS/PaaS/SaaS, Shared Resp. & ESG",
                "headline": "A escada IaaS → PaaS → SaaS, o Modelo de Responsabilidade Compartilhada e a Nuvem Sustentável",
                "script": (
                    "Quanto mais você sobe de IaaS para SaaS, MENOS infraestrutura você gerencia e MAIS foco sobra para o seu negócio:\n"
                    "• **IaaS (Infrastructure as a Service):** você aluga infraestrutura bruta (VMs no Compute Engine, redes, discos). Você ainda instala e atualiza o sistema operacional (SO), middleware e código — ideal para controle total ou Lift & Shift.\n"
                    "• **PaaS (Platform as a Service):** o Google gerencia SO, patches e runtime (ex.: App Engine, Cloud Run). Seu time foca apenas no código e nos dados!\n"
                    "• **SaaS (Software as a Service):** software pronto para usar pelo navegador (ex.: Google Workspace — Gmail, Docs, Drive, Meet). Zero gestão de servidor ou código.\n\n"
                    "**Modelo de Responsabilidade Compartilhada (Shared Responsibility Model):**\n"
                    "A segurança e a operação são divididas entre o Google e o cliente:\n"
                    "• O **Google Cloud** é SEMPRE responsável pela infraestrutura física (data centers, hardware, rede global física) e pelos controles da camada gerenciada.\n"
                    "• O **Cliente** é SEMPRE responsável — mesmo em SaaS! — por **seus Dados/Conteúdo**, **Políticas de Acesso/Identidades (quem pode ver o quê)** e **Dispositivos dos usuários**.\n\n"
                    "**Sustentabilidade (ESG) no Google Cloud:**\n"
                    "O Google opera os data centers mais eficientes da indústria, tem meta ambiciosa de operar com **energia 24/7 livre de carbono (Carbon-Free Energy - CFE)** em todas as regiões e permite escolher regiões com baixa emissão de carbono para reduzir a pegada ambiental (Escopo 3) da sua empresa!"
                ),
                "realExample": (
                    "❌ ERRADO: Uma empresa contrata um serviço PaaS/SaaS e acredita que o Google Cloud agora é responsável por definir quais funcionários podem acessar dados confidenciais de clientes.\n"
                    "✅ CERTO: O Google protege os data centers, hardware e plataforma, mas a empresa SEMPRE retém a responsabilidade por classificar seus dados, gerenciar identidades/permissões (IAM) e proteger os endpoints dos usuários."
                ),
                "decisionTable": [
                    {"when": "Controle total sobre sistema operacional e configurações de rede legadas", "pick": "IaaS (Compute Engine)", "avoid": "SaaS"},
                    {"when": "Desenvolvedores querem focar só no código, sem aplicar patches no SO", "pick": "PaaS (App Engine / Cloud Run)", "avoid": "Gerenciar VMs manualmente em IaaS"},
                    {"when": "Colaboração corporativa pronta (e-mail, planilhas, videoconferência)", "pick": "SaaS (Google Workspace)", "avoid": "Construir ou hospedar servidor de e-mail próprio"},
                    {"when": "Reduzir pegada de carbono de TI para metas ESG da diretoria", "pick": "Migrar para regiões Google Cloud com alta % de energia livre de carbono (CFE)", "avoid": "Expandir data center on-premises antigo e ineficiente"},
                ],
                "glossaryEn": [
                    {"en": "Shared Responsibility Model", "pt": "Modelo de Responsabilidade Compartilhada", "tip": "Google = segurança DA nuvem (físico/infra). Cliente = segurança NA nuvem (dados, acessos, dispositivos)."},
                    {"en": "IaaS / PaaS / SaaS", "pt": "Infraestrutura / Plataforma / Software como Serviço", "tip": "Sobe a escada = menos gestão técnica, mais foco no negócio."},
                    {"en": "24/7 Carbon-Free Energy (CFE)", "pt": "Energia livre de carbono 24/7", "tip": "Compromisso do Google de abastecer cada hora em cada data center com energia limpa."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: A prova pergunta: 'No modelo SaaS (como Google Workspace), quem é responsável pelos dados do cliente e controle de acesso dos usuários?' Resposta: **SEMPRE O CLIENTE!** Nunca marque 'Google Cloud é 100% responsável em SaaS'.",
                "rule": "⭐ Regra de Ouro 1.2: Mais controle de SO = IaaS · Só código = PaaS · Pronto para usar = SaaS · Dados e Acessos = SEMPRE responsabilidade do cliente!",
            },
        ],
    },

    # =========================================================================
    # DOMAIN 2: EXPLORING DATA TRANSFORMATION WITH GOOGLE CLOUD (16%)
    # =========================================================================
    "cdl_dados": {
        "sectionBadge": "Domínio 2 · 16% da Prova · Dados & Analytics",
        "hintAudioId": "hint_cdl_dados",
        "lessons": [
            {
                "audioId": "cdl_d2_1",
                "tabLabel": "2.1 Tipos de Dados, Storage & Bancos",
                "headline": "Estruturado vs. Não Estruturado, Classes do Cloud Storage e o Mapa Definitivo de Bancos do Google Cloud",
                "script": (
                    "Para destravar o valor dos dados e eliminar **silos de dados**, a prova CDL exige que você reconheça o formato do dado e o serviço exato para armazená-lo:\n\n"
                    "1) **Tipos de Dados:**\n"
                    "• **Estruturados:** tabelas rígidas com linhas e colunas (ERP, transações bancárias, SQL).\n"
                    "• **Semiestruturados:** possuem tags/hierarquia flexível, mas sem tabela fixa (JSON, XML, logs de apps).\n"
                    "• **Não estruturados:** arquivos sem esquema tabular (vídeos, imagens médicas, PDFs, áudios).\n\n"
                    "2) **Cloud Storage (Armazenamento de Objetos / Data Lake):** guarda qualquer volume de arquivos não estruturados com altíssima durabilidade (11 noves) e **4 classes de custo** (todas com a mesma baixa latência de leitura!):\n"
                    "• **Standard:** acesso frequente ('hot data', sem período mínimo).\n"
                    "• **Nearline:** acesso < 1 vez por mês (mínimo 30 dias — backups mensais).\n"
                    "• **Coldline:** acesso < 1 vez por trimestre (mínimo 90 dias — auditoria trimestral).\n"
                    "• **Archive:** acesso < 1 vez por ano (mínimo 365 dias — retenção legal/compliance de 7 anos, menor custo de armazenamento!).\n\n"
                    "3) **Mapa dos Bancos de Dados Operacionais:**\n"
                    "• **Cloud SQL:** banco relacional gerenciado (MySQL, PostgreSQL, SQL Server) para cargas regionais/lift-and-shift.\n"
                    "• **Cloud Spanner:** banco relacional **globalmente distribuído** com escala horizontal ilimitada e consistência ACID forte (fintechs/e-commerce globais).\n"
                    "• **Firestore:** banco NoSQL serverless de **documentos** para apps mobile/web com sincronização em tempo real e modo offline.\n"
                    "• **Cloud Bigtable:** banco NoSQL wide-column de altíssima vazão e latência <10 ms para **séries temporais de IoT**, telemetria e ad-tech em escala de petabytes."
                ),
                "realExample": (
                    "❌ ERRADO: Guardar 100 TB de vídeos e exames de imagem em PDF dentro de um banco relacional Cloud SQL (caríssimo e inadequado) ou usar Standard Storage para arquivos fiscais guardados por 10 anos.\n"
                    "✅ CERTO: Guardar vídeos/PDFs no **Cloud Storage**, configurar regras de **Object Lifecycle Management** para mover arquivos antigos automaticamente para **Archive**, e usar **Cloud Spanner** apenas quando precisar de SQL transacional global."
                ),
                "decisionTable": [
                    {"when": "Vídeos, imagens, PDFs, Data Lake ou retenção legal barata por anos", "pick": "Cloud Storage (Archive p/ acesso <1x/ano + Lifecycle)", "avoid": "Cloud SQL ou discos de VM"},
                    {"when": "Migrar MySQL/PostgreSQL/SQL Server regional já existente", "pick": "Cloud SQL (relacional gerenciado)", "avoid": "Instalar banco manual em Compute Engine"},
                    {"when": "Transações SQL globais com consistência forte e escala horizontal", "pick": "Cloud Spanner", "avoid": "Cloud SQL (escala vertical regional)"},
                    {"when": "App mobile/web com documentos JSON flexíveis e suporte offline", "pick": "Firestore", "avoid": "Bigtable ou BigQuery"},
                    {"when": "Milhões de leituras/escritas por segundo de sensores IoT (séries temporais)", "pick": "Cloud Bigtable", "avoid": "Cloud SQL ou Firestore"},
                ],
                "glossaryEn": [
                    {"en": "Object Storage / Data Lake", "pt": "Armazenamento de objetos (Cloud Storage)", "tip": "Guarda dados brutos de qualquer formato em buckets duráveis e baratos."},
                    {"en": "Storage Classes & Lifecycle", "pt": "Classes de armazenamento e ciclo de vida", "tip": "Standard (frequente) → Nearline (30d) → Coldline (90d) → Archive (365d)."},
                    {"en": "Relational vs. NoSQL", "pt": "Relacional (SQL/ACID) vs. Não-relacional", "tip": "Relacional = Cloud SQL / Spanner. NoSQL = Firestore (docs) / Bigtable (IoT petabytes)."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Candidatos acham que a classe **Archive** do Cloud Storage leva horas para restaurar o arquivo (como fitas antigas ou rivais). NO GOOGLE CLOUD, todas as 4 classes têm a **mesma baixa latência em milissegundos** — o que muda é o preço de armazenamento vs. taxa de acesso/período mínimo!",
                "rule": "⭐ Regra de Ouro 2.1: Arquivos/Vídeos = Cloud Storage · SQL regional = Cloud SQL · SQL global = Spanner · App Mobile JSON = Firestore · IoT em petabytes = Bigtable!",
            },
            {
                "audioId": "cdl_d2_2",
                "tabLabel": "2.2 BigQuery, Looker & Streaming",
                "headline": "Transformando dados brutos em decisões em tempo real: BigQuery, Looker, Pub/Sub e Dataflow",
                "script": (
                    "Guardar dados não gera receita — o valor nasce quando você **analisa em escala** e entrega **insights confiáveis** para toda a empresa:\n\n"
                    "• **BigQuery (Enterprise Data Warehouse Serverless):** o coração analítico do Google Cloud! Permite rodar queries SQL em terabytes ou petabytes em segundos, sem gerenciar nenhum servidor ou cluster. Separa armazenamento de computação, suporta analytics em tempo real e ainda tem IA/ML embutida (**BigQuery ML**).\n\n"
                    "• **Looker (Business Intelligence Governado):** plataforma de BI que se conecta diretamente ao BigQuery para criar dashboards interativos, relatórios e analytics embarcado. Seu diferencial de prova é a **camada semântica governada (LookML)** — garante que Finanças, Vendas e Diretoria vejam exatamente a **mesma definição de receita e margem** (fonte única da verdade / *single source of truth*), acabando com a guerra de planilhas!\n\n"
                    "• **Pub/Sub (Mensageria Assíncrona & Ingestão de Eventos):** age como um 'amortecedor' global de mensagens em tempo real. Desacopla quem produz eventos (sensores, carrinhos de e-commerce, apps) de quem consome, evitando perda de dados em picos repentinos.\n\n"
                    "• **Dataflow (Processamento ETL em Batch e Streaming):** serviço totalmente serverless (baseado em Apache Beam) que lê eventos do Pub/Sub ou arquivos do Cloud Storage, limpa, transforma e enriquece os dados em tempo real ou em lote, gravando o resultado pronto no BigQuery!"
                ),
                "realExample": (
                    "❌ ERRADO: Cada diretoria baixa CSVs do ERP em planilhas locais com fórmulas diferentes de 'faturamento líquido', gerando números conflitantes na reunião do conselho.\n"
                    "✅ CERTO: Consolidar os dados em tempo real via **Pub/Sub → Dataflow → BigQuery** e publicar dashboards governados no **Looker**, garantindo uma fonte única da verdade para toda a organização."
                ),
                "decisionTable": [
                    {"when": "Analisar petabytes de histórico de vendas com SQL sem gerenciar servidores", "pick": "BigQuery (Data Warehouse serverless)", "avoid": "Rodar relatórios pesados direto no Cloud SQL de produção"},
                    {"when": "Dashboards executivos com métricas padronizadas (mesmo KPI em toda a empresa)", "pick": "Looker (BI com camada semântica governada)", "avoid": "Espalhar planilhas manuais por e-mail"},
                    {"when": "Receber picos de eventos de apps/IoT desacoplando microsserviços", "pick": "Pub/Sub (mensageria serverless)", "avoid": "Chamadas síncronas diretas que travam no pico"},
                    {"when": "Limpar, transformar e enriquecer fluxos de dados em tempo real (streaming) ou lote", "pick": "Dataflow (serverless batch + streaming)", "avoid": "Scripts manuais em VMs"},
                ],
                "glossaryEn": [
                    {"en": "Data Warehouse (OLAP)", "pt": "Armazém de dados analítico (BigQuery)", "tip": "Otimizado para consultas analíticas gigantes sobre dados consolidados."},
                    {"en": "Business Intelligence (BI)", "pt": "Inteligência de Negócios (Looker)", "tip": "Transforma dados do warehouse em painéis governados e decisões acionáveis."},
                    {"en": "Streaming Pipeline", "pt": "Pipeline em tempo real (Pub/Sub + Dataflow)", "tip": "Pub/Sub ingere/desacopla mensagens; Dataflow transforma e carrega no BigQuery."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Confundir **Pub/Sub** com **Dataflow**! Pense assim: **Pub/Sub** é o **correio/esteira** que recebe e entrega mensagens sem perder nada em picos. **Dataflow** é a **fábrica** que transforma, filtra, limpa e agrega esses dados antes de salvá-los no BigQuery!",
                "rule": "⭐ Regra de Ouro 2.2: Ingestão/desacoplamento = Pub/Sub · Transformação ETL/Streaming = Dataflow · SQL analítico em petabytes = BigQuery · Dashboards governados = Looker!",
            },
        ],
    },

    # =========================================================================
    # DOMAIN 3: INNOVATING WITH GOOGLE CLOUD AI (16%)
    # =========================================================================
    "cdl_ia": {
        "sectionBadge": "Domínio 3 · 16% da Prova · Inteligência Artificial & GenAI",
        "hintAudioId": "hint_cdl_ia",
        "lessons": [
            {
                "audioId": "cdl_d3_1",
                "tabLabel": "3.1 Buy, Configure ou Build em IA",
                "headline": "A matriz Buy vs. Configure vs. Build: escolhendo entre Gemini, APIs Prontas, AutoML/BQML e Vertex AI",
                "script": (
                    "A habilidade nº 1 do Domínio 3 na CDL 2026 é saber escolher o **menor esforço e menor custo** para adotar IA e IA Generativa conforme a maturidade da equipe:\n\n"
                    "1) **IA Tradicional vs. ML vs. IA Generativa:**\n"
                    "• **ML Preditivo:** prevê números ou categorias com base em padrões históricos (ex.: probabilidade de churn, detecção de fraude, previsão de vendas).\n"
                    "• **IA Generativa (GenAI):** cria conteúdo novo (textos, resumos, código, imagens, respostas conversacionais) a partir de modelos fundacionais como o **Gemini**.\n\n"
                    "2) **Estratégia BUY (Comprar pronto — tempo mínimo, zero equipe de ML):**\n"
                    "• **Gemini Enterprise / Gemini for Google Workspace:** produtividade imediata em e-mails, documentos, reuniões e busca corporativa.\n"
                    "• **APIs Pré-Treinadas (Pre-trained APIs):** problemas universais com zero treino — **Document AI** (extrair campos de faturas/contratos/PDFs), **Cloud Vision AI** (rótulos/OCR em imagens), **Cloud Translation** (traduzir idiomas), **Natural Language AI** (sentimento/entidades) e **Speech-to-Text / Text-to-Speech**.\n\n"
                    "3) **Estratégia CONFIGURE (Configurar com seus dados — baixo código):**\n"
                    "• **BigQuery ML:** analistas que sabem **SQL** treinam modelos direto no BigQuery sem mover dados.\n"
                    "• **AutoML:** você fornece seus próprios rótulos de negócio (ex.: fotos de defeitos exclusivos da sua fábrica) e o Google cria o modelo sem código complexo.\n"
                    "• **Model Garden:** catálogo unificado para escolher, adaptar e implantar modelos Google (**Gemini, Imagen, Veo**), modelos abertos (**Gemma, Llama**) e de parceiros.\n\n"
                    "4) **Estratégia BUILD (Construir sob medida — controle máximo):**\n"
                    "• **Vertex AI / Gemini Enterprise Agent Platform (Custom Training):** quando cientistas de dados experientes precisam de arquiteturas customizadas, controle total de código/frameworks (PyTorch/TensorFlow) ou agentes corporativos complexos."
                ),
                "realExample": (
                    "❌ ERRADO: Uma seguradora sem cientistas de dados contrata consultoria cara para treinar do zero uma rede neural customizada no Vertex AI só para ler faturas médicas em PDF e traduzir e-mails.\n"
                    "✅ CERTO: Usar a estratégia **Buy**: **Document AI** para extrair campos das faturas e **Cloud Translation API** para traduzir e-mails — entra em produção em dias com manutenção mínima!"
                ),
                "decisionTable": [
                    {"when": "Extrair campos de notas fiscais/PDFs, traduzir texto ou moderar imagens comuns (sem time de ML)", "pick": "BUY · APIs Pré-Treinadas (Document AI, Translation, Vision)", "avoid": "Treinar modelo customizado do zero"},
                    {"when": "Aumentar produtividade imediata em e-mails, docs e busca interna", "pick": "BUY · Gemini Enterprise / Gemini for Google Workspace", "avoid": "Construir LLM próprio"},
                    {"when": "Time de dados sabe SQL e dados já estão no BigQuery", "pick": "CONFIGURE · BigQuery ML", "avoid": "Exportar dados e montar infraestrutura Python customizada"},
                    {"when": "Classificar rótulos exclusivos da empresa com poucos engenheiros de ML", "pick": "CONFIGURE · AutoML (ou adaptar modelo do Model Garden)", "avoid": "API pré-treinada genérica (não conhece seus rótulos internos)"},
                    {"when": "Equipe avançada precisa de arquitetura própria e controle total de treino", "pick": "BUILD · Vertex AI / Agent Platform Custom Training", "avoid": "AutoML ou API pronta"},
                ],
                "glossaryEn": [
                    {"en": "Pre-trained APIs", "pt": "APIs pré-treinadas (Buy)", "tip": "Vision, Translation, Document AI, Speech — prontas para uso sem dados de treino."},
                    {"en": "AutoML & BigQuery ML", "pt": "ML de baixo código (Configure)", "tip": "AutoML usa seus rótulos sem código; BigQuery ML treina modelos usando SQL."},
                    {"en": "Vertex AI / Agent Platform", "pt": "Plataforma unificada de IA (Build/Configure)", "tip": "Reúne Model Garden, AutoML, Custom Training e criação de agentes corporativos."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se o enunciado diz 'equipe de analistas fluente em SQL com dados no BigQuery', a resposta é **BigQuery ML**! Se diz 'sem equipe de ML e tarefa genérica como PDFs/tradução', é **API Pré-Treinada (Document AI / Translation)**!",
                "rule": "⭐ Regra de Ouro 3.1: Genérico e rápido = BUY (APIs/Gemini) · Seus dados com SQL/pouco código = CONFIGURE (BQML/AutoML) · Arquitetura própria = BUILD (Vertex AI)!",
            },
            {
                "audioId": "cdl_d3_2",
                "tabLabel": "3.2 IA Responsável, RAG & Grounding",
                "headline": "Grounding contra alucinações, qualidade de dados, privacidade corporativa e Princípios de IA Responsável",
                "script": (
                    "Adotar IA em empresas exige confiança. Na prova CDL, líderes precisam dominar quatro pilares de **IA Responsável e Confiável**:\n\n"
                    "1) **Grounding & RAG (Combatendo Alucinações):** modelos generativos podem inventar fatos convincentes (**alucinações**). A solução corporativa é o **Grounding (Embasamento)** via **RAG (Retrieval-Augmented Generation)**: conectar o Gemini às fontes oficiais e atualizadas da empresa (manuais, políticas, banco de dados) ou à Busca do Google para ancorar cada resposta em fatos verificáveis!\n\n"
                    "2) **Qualidade de Dados & Viés (Bias):** 'lixo entra, lixo sai' (*garbage in, garbage out*). Se um modelo de crédito ou recrutamento for treinado com dados históricos incompletos ou enviesados, ele automatizará e amplificará discriminações injustas! Por isso, a governança de dados representativos e limpos vem ANTES do modelo.\n\n"
                    "3) **Princípios de IA do Google (Responsible AI):**\n"
                    "• Ser socialmente benéfica e **evitar criar ou reforçar viés injusto**.\n"
                    "• Ser construída e testada para **segurança** e **explicabilidade** (entender por que o modelo tomou uma decisão — *Explainable AI*).\n"
                    "• Manter **accountability humana** (*Human-in-the-Loop*): humanos validam decisões críticas (saúde, crédito, jurídico).\n"
                    "• Incorporar **Privacy by Design**.\n\n"
                    "4) **Privacidade Corporativa no Google Cloud:** ao usar **Vertex AI / Gemini Enterprise**, os prompts, documentos e dados da sua empresa **permanecem isolados no seu ambiente e NÃO são usados pelo Google para treinar modelos públicos**!"
                ),
                "realExample": (
                    "❌ ERRADO: Colocar um chatbot GenAI sem embasamento respondendo políticas financeiras diretamente ao cliente (risco de alucinar taxas falsas) e sem revisão humana.\n"
                    "✅ CERTO: Aplicar **Grounding (RAG)** nas políticas aprovadas da empresa, usar **Vertex AI / Gemini Enterprise** para manter dados privados isolados, testar contra viés e manter supervisão humana (*Human-in-the-Loop*) em decisões sensíveis."
                ),
                "decisionTable": [
                    {"when": "Assistente GenAI inventa respostas ou desconhece políticas internas recentes", "pick": "Grounding / RAG conectado às fontes oficiais da empresa", "avoid": "Apenas pedir 'não invente' ou treinar LLM do zero toda semana"},
                    {"when": "Modelo de RH/crédito reproduz desigualdades do histórico passado", "pick": "Auditar representatividade dos dados de treino + testes de equidade + revisão humana", "avoid": "Confiar cegamente porque 'o algoritmo é neutro'"},
                    {"when": "Jurídico teme que contratos enviados à IA vazem para modelos públicos", "pick": "Vertex AI / Gemini Enterprise (isolamento corporativo; dados NÃO treinam modelos globais)", "avoid": "Usar ferramentas públicas gratuitas sem contrato corporativo"},
                    {"when": "Auditoria exige entender por que a IA negou um pedido de empréstimo", "pick": "Explainable AI + governança e supervisão humana (accountability)", "avoid": "Modelo caixa-preta sem rastreabilidade"},
                ],
                "glossaryEn": [
                    {"en": "Grounding / RAG", "pt": "Embasamento em fontes confiáveis", "tip": "Conecta o LLM a documentos reais da empresa para reduzir drasticamente alucinações."},
                    {"en": "Hallucination", "pt": "Alucinação de IA", "tip": "Resposta fluente e confiante, porém factualmente falsa ou inventada."},
                    {"en": "Human-in-the-Loop (HITL)", "pt": "Supervisão humana no ciclo", "tip": "Mantém accountability humana em decisões de alto risco (saúde, finanças, RH)."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Quando uma questão descreve um modelo que 'dá respostas inventadas sobre os produtos da empresa', muitos marcam 'treinar um modelo fundacional do zero'. ERRADO! A resposta certa é **Grounding (RAG)** ancorando o modelo nos dados atualizados da empresa!",
                "rule": "⭐ Regra de Ouro 3.2: Alucinação = Grounding/RAG · Viés = auditar dados históricos · Alto risco = Human-in-the-Loop · Dados no Vertex AI/Gemini Enterprise = NUNCA treinam modelos públicos!",
            },
        ],
    },

    # =========================================================================
    # DOMAIN 4: MODERNIZE INFRASTRUCTURE AND APPLICATIONS (17%)
    # =========================================================================
    "cdl_modernizacao": {
        "sectionBadge": "Domínio 4 · 17% da Prova · Infraestrutura & Aplicações",
        "hintAudioId": "hint_cdl_modernizacao",
        "lessons": [
            {
                "audioId": "cdl_d4_1",
                "tabLabel": "4.1 Estratégias de Migração & Compute",
                "headline": "Rehost vs. Replatform vs. Refactor — e escolhendo entre VMs, Containers (GKE) e Serverless (Cloud Run)",
                "script": (
                    "Modernizar não significa reescrever tudo no dia 1. A CDL cobra a diferença exata entre as **3 estratégias principais de migração**:\n"
                    "• **Rehost (Lift & Shift):** mover aplicações exatamente como estão para VMs na nuvem (**Compute Engine**). É o caminho mais **rápido** (ex.: contrato de data center vencendo em 60 dias), mas ainda não aproveita todo o poder cloud-native.\n"
                    "• **Replatform (Lift & Optimize):** migrar com ajustes pontuais sem reescrever a arquitetura inteira (ex.: mover o app e trocar o banco local gerenciado na mão pelo **Cloud SQL**).\n"
                    "• **Refactor (Re-architect / Cloud-Native):** redesenhar um monólito em **microsserviços**, containers ou serverless. Dá mais trabalho inicial, mas destrava máxima agilidade, escala independente e menor custo operacional no longo prazo!\n\n"
                    "E qual opção de **Computação (Compute)** escolher?\n"
                    "• **Compute Engine (VMs / IaaS):** controle total de SO/kernel, ideal para Lift & Shift e softwares legados.\n"
                    "• **Google Kubernetes Engine — GKE (Containers):** empacota o código + dependências em containers portáveis (roda igual em dev, prod e outra nuvem!) com orquestração automatizada para dezenas de microsserviços.\n"
                    "• **Cloud Run (Serverless Containers):** executa containers sob demanda sem gerenciar clusters nem nós, com **scale-to-zero** (paga R$ 0 quando não há tráfego!).\n"
                    "• **Cloud Run Functions (Serverless orientado a eventos):** pequenos trechos de código disparados automaticamente por eventos (ex.: novo arquivo no Cloud Storage ou mensagem no Pub/Sub)."
                ),
                "realExample": (
                    "❌ ERRADO: Uma empresa cujo contrato do data center vence em 2 meses tenta fazer Refactor completo de 40 sistemas legados antes de migrar — perde o prazo e paga multas milionárias.\n"
                    "✅ CERTO: Fazer **Rehost (Lift & Shift)** rápido para o **Compute Engine** para sair do data center a tempo, e depois modernizar gradualmente as aplicações críticas para **Cloud Run** ou **GKE**!"
                ),
                "decisionTable": [
                    {"when": "Sair do data center urgentemente sem alterar código do app", "pick": "Rehost (Lift & Shift) para Compute Engine", "avoid": "Refactor completo sob prazo apertado"},
                    {"when": "Modernizar monólito para lançamentos independentes e escala cloud-native", "pick": "Refactor em microsserviços (GKE ou Cloud Run)", "avoid": "Manter tudo num único servidor gigante"},
                    {"when": "Tráfego web/API variável que zera de madrugada e precisa gerenciar zero infraestrutura", "pick": "Cloud Run (serverless com scale-to-zero)", "avoid": "Manter VMs ou cluster GKE ligado 24/7"},
                    {"when": "Executar uma ação automática quando um arquivo sobe no Cloud Storage", "pick": "Cloud Run Functions (event-driven serverless)", "avoid": "VM ligada rodando script de polling"},
                ],
                "glossaryEn": [
                    {"en": "Rehost (Lift & Shift)", "pt": "Migração direta sem mudar código", "tip": "Mais rápida para sair de um data center com prazo curto."},
                    {"en": "Refactor (Re-architect)", "pt": "Refatoração cloud-native", "tip": "Quebra monólitos em microsserviços/serverless para máxima agilidade."},
                    {"en": "Serverless & Scale-to-Zero", "pt": "Sem servidor com escala até zero", "tip": "Cloud Run e Cloud Run Functions: zero gestão de servidor, paga só pelo uso."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Diferenciar **GKE** de **Cloud Run**! Ambos rodam containers, mas se o cenário enfatizar **zero gestão de cluster, tráfego em rajadas e escalar a zero para economizar**, escolha **Cloud Run**. Se precisar de **orquestração avançada Kubernetes customizada e portabilidade híbrida/multicloud complexa**, escolha **GKE**!",
                "rule": "⭐ Regra de Ouro 4.1: Pressa = Rehost (Compute Engine) · Ajuste leve = Replatform · Máxima agilidade = Refactor · Container sem cluster/scale-to-zero = Cloud Run · Evento simples = Cloud Run Functions!",
            },
            {
                "audioId": "cdl_d4_2",
                "tabLabel": "4.2 APIs, Legado & Nuvem Híbrida",
                "headline": "Conectando o antigo ao novo com Apigee, VMware Engine, Bare Metal Solution e GKE Enterprise (Anthos)",
                "script": (
                    "Empresas reais não nascem na nuvem — elas têm sistemas legados valiosos, parcerias digitais e ambientes híbridos. O Google Cloud tem 4 peças-chave que despencam na prova CDL:\n\n"
                    "• **Apigee (Gestão Completa de APIs):** funciona como uma fachada segura e padronizada na frente de sistemas novos ou legados! Permite expor serviços para parceiros e apps mobile com **segurança (OAuth/quotas/rate limiting)**, **monitoramento/analytics**, **portal de desenvolvedores** e até **monetização de APIs** — desacoplando apps modernos de um ERP/mainframe antigo.\n\n"
                    "• **Google Cloud VMware Engine (GCVE):** permite migrar cargas **VMware vSphere** direto para a nuvem mantendo exatamente as mesmas ferramentas, processos, habilidades da equipe e licenças VMware — zero refatoração!\n\n"
                    "• **Bare Metal Solution:** servidores físicos dedicados (sem camada de virtualização compartilhada), conectados com ultrabaixa latência ao Google Cloud. Criado para bancos especializados como **Oracle** que possuem exigências rígidas de licenciamento ou hardware físico dedicado.\n\n"
                    "• **GKE Enterprise (antigo Anthos):** plataforma unificada para gerenciar, aplicar políticas de segurança e operar aplicações em containers de forma consistente no **Google Cloud, no data center on-premises e em outras nuvens públicas (AWS/Azure)**!\n\n"
                    "• **Regiões e Zonas (Alta Disponibilidade):** uma **Região** (ex.: `southamerica-east1` em São Paulo) contém múltiplas **Zonas** fisicamente isoladas (energia/rede independentes). Distribuir um app em **múltiplas zonas** garante alta disponibilidade contra falha de um data center; usar **múltiplas regiões** protege contra desastres regionais e reduz latência global."
                ),
                "realExample": (
                    "❌ ERRADO: Um banco tradicional tenta reescrever todo o seu mainframe de 30 anos antes de abrir serviços digitais para fintechs parceiras, atrasando o projeto em 3 anos.\n"
                    "✅ CERTO: Colocar o **Apigee** na frente dos sistemas legados para expor APIs modernas, seguras, medidas e monetizáveis imediatamente, enquanto moderniza o back-end em fases!"
                ),
                "decisionTable": [
                    {"when": "Expor sistemas legados a parceiros, controlar cotas, segurança e monetizar APIs", "pick": "Apigee (API Management)", "avoid": "Abrir acesso direto ao banco legado"},
                    {"when": "Sair do data center mantendo ferramentas, skills e VMs VMware vSphere", "pick": "Google Cloud VMware Engine (GCVE)", "avoid": "Converter manualmente todas as VMs ou reescrever apps"},
                    {"when": "Rodar Oracle legado que exige hardware físico dedicado por contrato de licença", "pick": "Bare Metal Solution", "avoid": "Compute Engine compartilhado ou Cloud Run"},
                    {"when": "Gerenciar clusters Kubernetes e políticas de forma única em on-prem + GCP + AWS", "pick": "GKE Enterprise (Anthos)", "avoid": "Usar consoles e políticas desconectados em cada nuvem"},
                ],
                "glossaryEn": [
                    {"en": "Apigee API Management", "pt": "Gestão completa do ciclo de vida de APIs", "tip": "Segurança, throttling, analytics, portal dev e monetização de APIs."},
                    {"en": "Google Cloud VMware Engine", "pt": "VMware gerenciado no Google Cloud", "tip": "Lift & Shift de cargas VMware mantendo ferramentas e equipe atuais."},
                    {"en": "Bare Metal Solution", "pt": "Servidores físicos dedicados", "tip": "Foco em workloads especializados como Oracle com licenciamento rígido."},
                    {"en": "GKE Enterprise (Anthos)", "pt": "Plataforma híbrida e multicloud", "tip": "Governança e operação unificadas de containers em qualquer ambiente."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Viu **'Oracle database with strict physical hardware licensing'** → **Bare Metal Solution**! Viu **'existing VMware vSphere tools and skills'** → **Google Cloud VMware Engine**! Viu **'monetize/secure APIs for partners'** → **Apigee**! Viu **'consistent management across on-prem and multiple clouds'** → **GKE Enterprise (Anthos)**!",
                "rule": "⭐ Regra de Ouro 4.2: APIs/Parceiros = Apigee · VMware = GCVE · Oracle físico = Bare Metal · Híbrido/Multicloud consistente = GKE Enterprise (Anthos)!",
            },
        ],
    },

    # =========================================================================
    # DOMAIN 5: TRUST AND SECURITY WITH GOOGLE CLOUD (17%)
    # =========================================================================
    "cdl_seguranca": {
        "sectionBadge": "Domínio 5 · 17% da Prova · Confiança & Segurança",
        "hintAudioId": "hint_cdl_seguranca",
        "lessons": [
            {
                "audioId": "cdl_d5_1",
                "tabLabel": "5.1 Tríade CIA, Zero Trust & IAM",
                "headline": "Tríade CIA, arquitetura Zero Trust (BeyondCorp), IAM com Menor Privilégio e Governança Organizacional",
                "script": (
                    "Segurança no Google Cloud começa por fundamentos claros que guiam decisões executivas:\n\n"
                    "1) **Tríade CIA (Os 3 Pilares da Segurança):**\n"
                    "• **Confidencialidade (Confidentiality):** apenas pessoas autorizadas acessam a informação (criptografia, IAM).\n"
                    "• **Integridade (Integrity):** os dados não são alterados ou corrompidos sem autorização (hashes, logs imutáveis, controle de escrita).\n"
                    "• **Disponibilidade (Availability):** os sistemas ficam acessíveis quando o negócio precisa (múltiplas zonas, proteção DDoS, backups).\n\n"
                    "2) **Zero Trust & BeyondCorp:** o modelo antigo de 'castelo com fosso' (confiar em qualquer pessoa dentro da rede corporativa ou VPN) falhou com o trabalho remoto. No modelo **Zero Trust (implementado pelo Google via BeyondCorp / Chrome Enterprise Premium)**, a localização da rede **nunca** concede confiança! Cada requisição é verificada continuamente com base na **identidade do usuário, integridade do dispositivo e contexto** — eliminando a dependência de VPNs tradicionais.\n\n"
                    "3) **IAM & Princípio do Menor Privilégio (Principle of Least Privilege):**\n"
                    "• **Autenticação** responde *'Quem é você?'* (Cloud Identity, SSO, **MFA / 2-Step Verification** contra phishing).\n"
                    "• **Autorização** responde *'O que você pode fazer?'* (**IAM**).\n"
                    "• Sempre conceda **apenas a permissão mínima necessária** usando **papéis predefinidos granulares** atribuídos a **Google Groups** (nunca dê papel `Owner` ou `Editor` para quem só precisa ler relatórios!).\n\n"
                    "4) **Hierarquia de Recursos & Organization Policies:** `Organização → Pastas (Folders) → Projetos → Recursos`. As **Organization Policies** impõem guardrails centralizados em toda a empresa (ex.: bloquear criação de buckets públicos ou restringir implantação apenas a regiões da União Europeia)."
                ),
                "realExample": (
                    "❌ ERRADO: Conceder o papel amplo `Project Editor` individualmente a 15 analistas que só precisam visualizar gráficos no BigQuery, e exigir VPN corporativa antiga para acessar apps internos.\n"
                    "✅ CERTO: Agrupar os analistas em um **Google Group**, atribuir apenas o papel granular **BigQuery Data Viewer** (menor privilégio), exigir **MFA** e adotar acesso **Zero Trust / BeyondCorp**."
                ),
                "decisionTable": [
                    {"when": "Garantir que dados financeiros não sejam alterados sem autorização", "pick": "Integridade (Tríade CIA)", "avoid": "Confundir com Confidencialidade ou Disponibilidade"},
                    {"when": "Força de trabalho remota acessando apps internos com segurança sem VPN tradicional", "pick": "Zero Trust / BeyondCorp (verifica identidade + dispositivo + contexto)", "avoid": "Confiar apenas no IP da rede/VPN"},
                    {"when": "Usuário precisa apenas consultar dados, sem editar ou deletar", "pick": "IAM · Princípio do Menor Privilégio com papel predefinido via Grupo", "avoid": "Papéis básicos amplos (Owner/Editor)"},
                    {"when": "Impedir que qualquer subsidiária crie recursos fora do Brasil ou da UE", "pick": "Organization Policies na hierarquia Organização/Pastas", "avoid": "Confiar apenas em e-mail pedindo boas práticas"},
                ],
                "glossaryEn": [
                    {"en": "CIA Triad", "pt": "Confidencialidade, Integridade e Disponibilidade", "tip": "C = segredo · I = sem adulteração · A = sempre no ar."},
                    {"en": "Zero Trust / BeyondCorp", "pt": "Confiança Zero sem perímetro VPN", "tip": "Verifica usuário, dispositivo e contexto em CADA acesso."},
                    {"en": "Principle of Least Privilege", "pt": "Princípio do Menor Privilégio (IAM)", "tip": "Conceder somente a permissão mínima exata para o trabalho."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Confundir **Autenticação** com **Autorização**! MFA / senha / SSO / chave de segurança = **Autenticação** (provar quem você é). IAM Roles / permissões = **Autorização** (o que você pode acessar). E nunca dê papéis básicos (`Owner`/`Editor`) quando existe papel predefinido mais restrito!",
                "rule": "⭐ Regra de Ouro 5.1: C=segredo, I=íntegro, A=disponível · Sem VPN = BeyondCorp/Zero Trust · IAM = Menor Privilégio em Grupos · Guardrail global = Organization Policy!",
            },
            {
                "audioId": "cdl_d5_2",
                "tabLabel": "5.2 Criptografia, Defesa & Compliance",
                "headline": "Criptografia nos 3 estados (incl. Confidential Computing), Cloud Armor, SCC, Google SecOps e Compliance",
                "script": (
                    "Para proteger a empresa contra ataques externos e passar em auditorias globais, domine as camadas de defesa do Google Cloud:\n\n"
                    "1) **Criptografia nos 3 Estados:**\n"
                    "• **Em repouso (At Rest):** habilitada **por padrão** no Google Cloud! Se a regulação exigir que sua empresa controle a rotação ou revogação das chaves, use **CMEK (Customer-Managed Encryption Keys)** via **Cloud KMS**.\n"
                    "• **Em trânsito (In Transit):** protege dados trafegando pela internet ou entre data centers via TLS/criptografia automática.\n"
                    "• **Em uso (In Use — Confidential Computing):** criptografa os dados **enquanto estão sendo processados na memória RAM**, impedindo até mesmo acesso externo de software/hipervisor — essencial para saúde, bancos e defesa!\n\n"
                    "2) **Defesa de Borda e Operações de Segurança:**\n"
                    "• **Cloud Armor:** protege aplicações web e APIs na borda global do Google contra **ataques DDoS** volumétricos e invasões web (**WAF** — SQL Injection, Cross-Site Scripting / XSS).\n"
                    "• **Security Command Center (SCC):** painel centralizado de postura de segurança na nuvem (CSPM) que detecta automaticamente **erros de configuração** (ex.: bucket aberto ao público, portas expostas), vulnerabilidades e ameaças em todos os projetos GCP.\n"
                    "• **Google SecOps (antigo Chronicle):** plataforma SIEM/SOAR em escala de nuvem que ingere petabytes de logs de segurança (GCP, outras nuvens e on-premises) para **investigação ultrarrápida (threat hunting)** e resposta automatizada a incidentes.\n\n"
                    "3) **Conformidade (Compliance — GDPR, HIPAA, ISO 27001, PCI-DSS):** o Google passa por auditorias independentes contínuas (disponíveis no *Compliance Reports Manager*) e oferece controles de **residência de dados**, mas **conformidade também é responsabilidade compartilhada**: o cliente precisa configurar corretamente seu app, contratos (como BAA no HIPAA) e governança!"
                ),
                "realExample": (
                    "❌ ERRADO: Achar que, porque o Google Cloud tem certificação PCI-DSS e HIPAA, qualquer aplicativo implantado na nuvem fica automaticamente em conformidade sem configurar controles nem assinar BAA.\n"
                    "✅ CERTO: Combinar a infraestrutura auditada do Google com **Cloud Armor** (DDoS/WAF), **Security Command Center** (detectar falhas de configuração), **CMEK/Confidential Computing** para dados ultrassensíveis e **Google SecOps** para correlação de ameaças."
                ),
                "decisionTable": [
                    {"when": "Proteger dados sensíveis ENQUANTO são processados na memória RAM", "pick": "Confidential Computing (criptografia em uso)", "avoid": "Apenas criptografia padrão em repouso"},
                    {"when": "Empresa precisa controlar ciclo de vida e revogação das próprias chaves", "pick": "CMEK com Cloud KMS", "avoid": "Chaves 100% gerenciadas pelo Google sem controle de rotação"},
                    {"when": "Bloquear ataques DDoS e SQL Injection / XSS em site/e-commerce", "pick": "Cloud Armor (DDoS + WAF)", "avoid": "Apenas IAM ou criptografia"},
                    {"when": "Ver misconfigurações (buckets públicos, vulnerabilidades) em todos os projetos GCP", "pick": "Security Command Center (SCC)", "avoid": "Auditar projetos manualmente um por um"},
                    {"when": "Analisar petabytes de logs multi-cloud/on-prem para caçar ameaças (SIEM/SOAR)", "pick": "Google SecOps (Chronicle)", "avoid": "Cloud Armor ou Cloud Monitoring básico"},
                ],
                "glossaryEn": [
                    {"en": "Confidential Computing", "pt": "Criptografia em uso (na memória)", "tip": "Protege dados durante o processamento em VMs/GKE confidenciais."},
                    {"en": "Cloud Armor", "pt": "Proteção DDoS & WAF de borda", "tip": "Filtra ataques volumétricos (DDoS) e ataques web (SQLi/XSS) antes de chegar no app."},
                    {"en": "Security Command Center", "pt": "Central de postura e riscos GCP", "tip": "Detecta buckets públicos, vulnerabilidades e anomalias nos seus projetos."},
                    {"en": "Google SecOps (Chronicle)", "pt": "SIEM/SOAR em escala de nuvem", "tip": "Ingere e correlaciona telemetria de segurança corporativa em segundos."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Cuidado com **Security Command Center** vs. **Google SecOps (Chronicle)**! Perguntou sobre **detectar misconfigurações e vulnerabilidades dentro do GCP** → **Security Command Center**. Perguntou sobre **SIEM/SOAR para reter e investigar petabytes de logs de segurança de toda a empresa (multicloud + on-prem)** → **Google SecOps (Chronicle)**!",
                "rule": "⭐ Regra de Ouro 5.2: Em uso = Confidential Computing · Controle de chaves = CMEK/KMS · DDoS/WAF = Cloud Armor · Postura GCP = SCC · SIEM/Threat Hunting = Google SecOps · Compliance = Compartilhada!",
            },
        ],
    },

    # =========================================================================
    # DOMAIN 6: SCALING WITH GOOGLE CLOUD OPERATIONS (17%)
    # =========================================================================
    "cdl_operacoes": {
        "sectionBadge": "Domínio 6 · 17% da Prova · Operações, FinOps & SRE",
        "hintAudioId": "hint_cdl_operacoes",
        "lessons": [
            {
                "audioId": "cdl_d6_1",
                "tabLabel": "6.1 Cloud FinOps & Gestão de Custos",
                "headline": "Dominando Cloud FinOps: Budgets & Alerts, Quotas, Labels, CUDs vs. SUDs, Recommender e Carbon Footprint",
                "script": (
                    "Na nuvem (OpEx), qualquer desenvolvedor pode subir recursos em segundos — por isso **Cloud FinOps** une Finanças, Engenharia e Negócios em uma cultura compartilhada de visibilidade, otimização e controle:\n\n"
                    "1) **Visibilidade & Alocação de Custos:**\n"
                    "• **Hierarquia de Recursos + Labels:** use **Projetos/Pastas** e **Labels** (pares chave-valor como `centro_custo:marketing`, `ambiente:prod`) + exportação do Cloud Billing para o **BigQuery** para saber exatamente quanto cada departamento gasta (chargeback/showback).\n\n"
                    "2) **Controle & Prevenção de Surpresas (Atenção máxima na prova!):**\n"
                    "• **Budgets & Alerts:** definem limites mensais e disparam avisos (ex.: 50%, 90%, 100%) por e-mail ou Pub/Sub — **ATENÇÃO: Budgets NÃO desligam recursos nem bloqueiam gastos automaticamente sozinhos!**\n"
                    "• **Quotas (Cotas):** impõem **tetos rígidos** de quantidade de recursos (ex.: máximo de 10 VMs com GPU no projeto de dev), prevenindo explosão de gastos por bugs ou loops infinitos!\n\n"
                    "3) **Descontos & Otimização Automática:**\n"
                    "• **Sustained Use Discounts (SUDs):** descontos **automáticos** aplicados quando VMs elegíveis rodam por boa parte do mês — sem precisar de contrato!\n"
                    "• **Committed Use Discounts (CUDs):** descontos muito maiores (até 57%–70%) quando você assume compromisso de uso previsível por **1 ou 3 anos** (ideal para cargas estáveis 24/7).\n"
                    "• **Active Assist / Recommender:** motor inteligente que identifica automaticamente **VMs ociosas**, discos órfãos e máquinas superdimensionadas (*right-sizing*) para cortar desperdício.\n\n"
                    "4) **GreenOps (Carbon Footprint Tool):** painel gratuito no console do Google Cloud que mede e exporta as emissões de carbono (Escopos 1, 2 e 3) associadas ao seu uso da nuvem para relatórios ESG!"
                ),
                "realExample": (
                    "❌ ERRADO: O diretor financeiro configura um Cloud Billing Budget de US$ 10.000 achando que o Google Cloud vai 'cortar a energia' ao atingir 100%, e acaba surpreso com uma fatura de US$ 28.000 causada por um bug em dev.\n"
                    "✅ CERTO: Combinar **Budgets & Alerts** (avisos antecipados) com **Quotas** rígidas em ambientes de teste, usar **Labels** por centro de custo, contratar **CUDs** para a base previsível 24/7 e aplicar recomendações do **Recommender**!"
                ),
                "decisionTable": [
                    {"when": "Notificar finanças quando gasto atingir 50%, 80% e 100% do orçamento", "pick": "Cloud Billing Budgets & Alerts", "avoid": "Achar que Budget bloqueia gasto sozinho"},
                    {"when": "Impedir que um bug em ambiente de testes crie 200 GPUs acidentalmente", "pick": "Quotas (limites rígidos de recursos por projeto)", "avoid": "Apenas e-mail de alerta"},
                    {"when": "Dividir a fatura mensal por departamento, aplicativo e ambiente", "pick": "Labels + Resource Hierarchy + Billing Export no BigQuery", "avoid": "Colocar tudo em um projeto único sem etiquetas"},
                    {"when": "Máximo desconto para servidores estáveis que rodam 24/7 pelos próximos 3 anos", "pick": "Committed Use Discounts (CUDs de 1 ou 3 anos)", "avoid": "Preço on-demand cheio ou depender só de SUD"},
                    {"when": "Descobrir VMs ociosas ou superdimensionadas gerando desperdício", "pick": "Active Assist / Recommender (right-sizing)", "avoid": "Auditoria manual em planilhas"},
                    {"when": "Medir emissões de CO2 do uso de nuvem para relatório ESG anual", "pick": "Google Cloud Carbon Footprint", "avoid": "Estimativa genérica sem dados reais do consumo"},
                ],
                "glossaryEn": [
                    {"en": "Committed Use Discounts (CUDs)", "pt": "Descontos por uso comprometido", "tip": "Contrato de 1 ou 3 anos = descontos profundos para cargas estáveis 24/7."},
                    {"en": "Sustained Use Discounts (SUDs)", "pt": "Descontos por uso sustentado", "tip": "Automáticos quando recursos elegíveis ficam ligados boa parte do mês."},
                    {"en": "Recommender (Active Assist)", "pt": "Recomendador de otimização", "tip": "Sugere redimensionar (right-sizing) ou desligar recursos ociosos."},
                    {"en": "Carbon Footprint", "pt": "Pegada de carbono na nuvem", "tip": "Relatório oficial no console para métricas ESG de emissões do uso de GCP."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: A alternativa diz: 'Configure um Billing Budget para impedir automaticamente novos gastos ao atingir 100%.' **FALSO!** Budgets geram **alertas** (ou disparam Pub/Sub para uma automação customizada), mas **NÃO bloqueiam** o consumo por conta própria — quem bloqueia criação excessiva de recursos são as **Quotas**!",
                "rule": "⭐ Regra de Ouro 6.1: Avisar gasto = Budgets & Alerts · Bloquear excesso = Quotas · Ratear conta = Labels · Base 1–3 anos = CUDs · Ocioso = Recommender · CO2/ESG = Carbon Footprint!",
            },
            {
                "audioId": "cdl_d6_2",
                "tabLabel": "6.2 SRE, Observabilidade, DevOps & Suporte",
                "headline": "Cultura SRE (SLI/SLO/SLA & Error Budgets), Cloud Monitoring/Logging, DevOps/CI-CD e Planos de Suporte",
                "script": (
                    "Escalar operações modernas com confiabilidade sem frear a inovação é a essência da **Site Reliability Engineering (SRE)** criada pelo Google:\n\n"
                    "1) **SLI vs. SLO vs. SLA (Cai em TODA prova CDL!):**\n"
                    "• **SLI (Service Level Indicator):** a **métrica real** medida (ex.: 99,95% das requisições respondidas em <200 ms).\n"
                    "• **SLO (Service Level Objective):** a **meta interna** de confiabilidade acordada entre negócio e engenharia (ex.: manter SLI >= 99,9% no mês).\n"
                    "• **SLA (Service Level Agreement):** o **contrato legal externo** com o cliente, que prevê consequências/créditos financeiros se violado (geralmente mais folgado que o SLO interno, ex.: 99,5%, para dar margem de reação!).\n\n"
                    "2) **Error Budget & Blameless Postmortems:**\n"
                    "• **Error Budget (Orçamento de Erros):** é `100% - SLO` (se SLO = 99,9%, você tem 0,1% de margem de erro). Enquanto houver Error Budget, o time lança novas features rapidamente; se o orçamento acabar, **pausa novos lançamentos** e foca 100% em confiabilidade!\n"
                    "• **Blameless Postmortem (Pós-morte sem culpa):** após um incidente, analisa-se a **falha no processo/sistema**, nunca punindo o indivíduo — isso cria transparência e evita que o erro se repita.\n"
                    "• **Redução de Toil:** automatizar tarefas operacionais manuais e repetitivas.\n\n"
                    "3) **Observabilidade & DevOps:**\n"
                    "• **Cloud Monitoring** (métricas, dashboards, uptime checks e alertas) + **Cloud Logging** (armazenamento e busca centralizada de logs de auditoria e aplicações).\n"
                    "• **DevOps & CI/CD (ex.: Cloud Build):** entregas pequenas, frequentes e testadas automaticamente reduzem o risco de cada deploy e aceleram a recuperação (menor MTTR).\n\n"
                    "4) **Planos Google Cloud Support:** **Basic** (faturamento gratuito) → **Standard** (pequenas cargas, 4h P2) → **Enhanced** (produção, 1h P1, 24/7) → **Premium** (cargas críticas empresariais: **15 minutos para P1**, 24/7, **Technical Account Manager — TAM** dedicado e *Event Management* para picos como Black Friday!)."
                ),
                "realExample": (
                    "❌ ERRADO: Após uma queda em produção, a diretoria pune o engenheiro que fez o deploy, proíbe novos lançamentos por 6 meses e promete 100% de disponibilidade em contrato.\n"
                    "✅ CERTO: Definir **SLI/SLO** realistas (nunca 100% — é caro demais e trava inovação!), governar lançamentos pelo **Error Budget**, fazer **Blameless Postmortem**, automatizar testes com **CI/CD** e contratar **Premium Support** para eventos críticos!"
                ),
                "decisionTable": [
                    {"when": "Medir taxa real de sucesso / latência da aplicação", "pick": "SLI (Indicador / métrica medida)", "avoid": "Confundir com contrato SLA"},
                    {"when": "Meta interna de confiabilidade e controle de ritmo de deploys", "pick": "SLO + Error Budget", "avoid": "Buscar 100% de uptime absoluto"},
                    {"when": "Contrato comercial com penalidade/crédito ao cliente em caso de queda", "pick": "SLA (sempre menos rígido que o SLO interno)", "avoid": "Usar o mesmo número do SLO sem margem"},
                    {"when": "Aprender com uma falha grave sem criar cultura de medo", "pick": "Blameless Postmortem (foco em processo/sistema)", "avoid": "Punir o funcionário envolvido"},
                    {"when": "Evento crítico (Black Friday) exigindo resposta P1 em 15 min e TAM dedicado", "pick": "Google Cloud Premium Support", "avoid": "Basic ou Standard Support"},
                ],
                "glossaryEn": [
                    {"en": "SLI / SLO / SLA", "pt": "Indicador / Objetivo interno / Acordo contratual", "tip": "SLI = número real · SLO = meta interna · SLA = contrato com penalidade."},
                    {"en": "Error Budget", "pt": "Orçamento de erros (100% − SLO)", "tip": "Equilibra velocidade de inovação com confiabilidade; se zerar, priorize estabilidade."},
                    {"en": "Blameless Postmortem", "pt": "Análise pós-incidente sem culpa", "tip": "Corrige falhas sistêmicas e encoraja transparência."},
                    {"en": "Premium Support & TAM", "pt": "Suporte Premium (15 min P1 + TAM)", "tip": "Inclui Technical Account Manager e planejamento para eventos de pico."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: 'Qual deve ser a meta de SLO de um sistema de missão crítica?' **NUNCA 100%!** Na filosofia SRE do Google, 100% é quase sempre a meta errada porque o custo explode exponencialmente e zera o Error Budget, paralisando qualquer inovação ou atualização!",
                "rule": "⭐ Regra de Ouro 6.2: SLI = medição · SLO = meta interna · SLA = contrato · Error Budget zerou = foque em estabilidade · Incidente = Blameless Postmortem · 15 min P1 + TAM = Premium Support!",
            },
        ],
    },
}
