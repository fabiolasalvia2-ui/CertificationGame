# -*- coding: utf-8 -*-
"""Google Cloud Associate Cloud Engineer (ACE) — 2026 Official 4-Section Exam Guide.

Contains:
  - 4 official 2026 exam sections with real weights (20% / 30% / 30% / 20%)
  - 4 Age-of-Empires islands (balanced 2x2 grid on archipelago_gcp_4) + 4 boss roster entries
  - 12 super-didactic Portuguese lessons (3 per island) with:
      * Hands-on gcloud / kubectl / gcloud storage (gsutil) / Terraform HCL / IAM snippets
      * Errado vs. Certo practical cloud engineering comparisons
      * Color-coded Exam Decision Tables
      * English Exam Keywords Glossary
      * Classic ACE Exam Traps & Golden Rules
"""

from __future__ import annotations

OFFICIAL_SECTIONS = [
    {
        "sectionNumber": 1,
        "title": "Seção 1 · Configurando o Ambiente em Nuvem",
        "titleEn": "Setting Up a Cloud Solution Environment",
        "weightPercent": 20,
        "weightLabel": "~20% da prova",
        "xpMultiplier": 1.2,
        "accentHex": "#10B981",
        "categoryIds": ["ace_setup"],
        "summary": "Hierarquia de recursos (Organização, Pastas, Projetos), Cloud Identity & Grupos, habilitação de APIs (gcloud services enable), Billing Accounts, Budgets & Alerts, Billing Export no BigQuery, gcloud config configurations, Cloud Shell e Gemini Cloud Assist / Gemini CLI.",
        "focus": "Hierarquia de recursos, Cloud Identity & Grupos, APIs, Billing/Budgets/Export BigQuery, gcloud CLI, Cloud Shell e Gemini Cloud Assist",
    },
    {
        "sectionNumber": 2,
        "title": "Seção 2 · Planejando e Implementando Soluções",
        "titleEn": "Planning and Implementing a Cloud Solution",
        "weightPercent": 30,
        "weightLabel": "~30% da prova (MAIOR PESO)",
        "xpMultiplier": 1.35,
        "accentHex": "#38BDF8",
        "categoryIds": ["ace_plan_deploy"],
        "summary": "Seleção e deploy de Compute (GCE MIGs/Spot VMs/Templates vs GKE Autopilot/Standard vs Cloud Run vs Cloud Run Functions), Storage/Bancos (GCS classes/Lifecycle/Autoclass, PD/Hyperdisk, Filestore, Cloud SQL, Spanner, Firestore, Bigtable, BigQuery), VPC (subnets custom, secondary ranges, Cloud NAT, Load Balancers, HA VPN) e IaC (Terraform & Infrastructure Manager).",
        "focus": "Compute (GCE/GKE/Cloud Run), Storage & Bancos (GCS/SQL/Spanner/Firestore/Bigtable/BigQuery), VPC/Load Balancing e Terraform/Infrastructure Manager",
    },
    {
        "sectionNumber": 3,
        "title": "Seção 3 · Operação Bem-Sucedida em Produção",
        "titleEn": "Ensuring Successful Operation of a Cloud Solution",
        "weightPercent": 30,
        "weightLabel": "~30% da prova (MAIOR PESO)",
        "xpMultiplier": 1.35,
        "accentHex": "#F59E0B",
        "categoryIds": ["ace_operations"],
        "summary": "Operação de GCE (OS Login, IAP tunneling, snapshots, resize de discos, live migration, startup scripts), GKE (kubectl get/describe/logs/rollout, HPA/VPA/Cluster Autoscaler, Artifact Registry, Workload Identity), Cloud Run revisions & traffic split, Cloud Logging (Log Router Sinks & Exclusions), Cloud Monitoring (Ops Agent, Uptime Checks, Alertas, Metrics Scope), Cloud Trace e Error Reporting.",
        "focus": "Gestão diária de GCE/GKE/Cloud Run, troubleshooting kubectl/gcloud, Cloud Logging Sinks, Cloud Monitoring (Ops Agent/Alertas) e Trace",
    },
    {
        "sectionNumber": 4,
        "title": "Seção 4 · Configurando Acesso e Segurança",
        "titleEn": "Configuring Access and Security",
        "weightPercent": 20,
        "weightLabel": "~20% da prova",
        "xpMultiplier": 1.25,
        "accentHex": "#14B8A6",
        "categoryIds": ["ace_security"],
        "summary": "Herança de políticas IAM, papéis Basic vs Predefined vs Custom, IAM Conditions, Service Accounts (impersonation via serviceAccountTokenCreator sem chaves JSON!), Workload Identity Federation, Cloud Audit Logs (Admin Activity vs Data Access vs System Event) e regras de VPC Firewall (prioridade, desempate DENY e Service Accounts vs Network Tags).",
        "focus": "IAM (herança, papéis, conditions), Service Accounts sem chaves JSON, Workload Identity Federation, Cloud Audit Logs e VPC Firewall",
    },
]

TERRITORIES = [
    {
        "id": "ace_setup",
        "num": 1,
        "name": "Forte da Hierarquia & CLI",
        "short": "S1 · Setup (20%)",
        "sectionNumber": 1,
        "col": "#10B981",
        "mx": 0.27,
        "my": 0.27,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_ace_ops",
    },
    {
        "id": "ace_plan_deploy",
        "num": 2,
        "name": "Cidadela de Compute & Redes",
        "short": "S2 · Plan & Deploy (30%)",
        "sectionNumber": 2,
        "col": "#38BDF8",
        "mx": 0.74,
        "my": 0.27,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pca_citadel",
    },
    {
        "id": "ace_operations",
        "num": 3,
        "name": "Torre de Operações & GKE",
        "short": "S3 · Operations (30%)",
        "sectionNumber": 3,
        "col": "#F59E0B",
        "mx": 0.27,
        "my": 0.73,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pmle_serving",
    },
    {
        "id": "ace_security",
        "num": 4,
        "name": "Fortaleza de IAM & Firewall",
        "short": "S4 · Security (20%)",
        "sectionNumber": 4,
        "col": "#14B8A6",
        "mx": 0.73,
        "my": 0.73,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pcse_fortress",
    },
]

BOSS_ROSTER = [
    {
        "bossKey": "boss_ace",
        "terr": "ace_setup",
        "name": "Guardião da Hierarquia & CLI",
        "role": "Guardião da Seção 1 · Setup & Billing (20%)",
        "col": "#10B981",
        "sig": "anvil",
        "relic": "Selo da Organização & gcloud CLI",
        "move": "Fatura Sem Alerta & API Desabilitada",
        "audioId": "ace_d1_1",
        "audioTitle": "1.1 Hierarquia & Cloud Identity",
    },
    {
        "bossKey": "boss_pca",
        "terr": "ace_plan_deploy",
        "name": "Arquiteto de Compute & VPC",
        "role": "Guardião da Seção 2 · Plan & Deploy (30%)",
        "col": "#38BDF8",
        "sig": "horn",
        "relic": "Planta Mestra de Compute, Dados & VPC",
        "move": "Over-Provisioning & Conflito de CIDR",
        "audioId": "ace_d2_1",
        "audioTitle": "2.1 Compute: GCE, GKE & Cloud Run",
    },
    {
        "bossKey": "boss_pmle_d4",
        "terr": "ace_operations",
        "name": "Colosso das Operações & GKE",
        "role": "Guardião da Seção 3 · Operations & SRE (30%)",
        "col": "#F59E0B",
        "sig": "lightning",
        "relic": "Bússola do kubectl, IAP & Ops Agent",
        "move": "CrashLoopBackOff & Disco Cheio",
        "audioId": "ace_d3_1",
        "audioTitle": "3.1 Operando GCE: IAP, OS Login & Discos",
    },
    {
        "bossKey": "boss_pcse",
        "terr": "ace_security",
        "name": "Sentinela do Menor Privilégio",
        "role": "Guardiã da Seção 4 · IAM & Firewall (20%)",
        "col": "#14B8A6",
        "sig": "shield",
        "relic": "Égide do Workload Identity & Audit Logs",
        "move": "Chave JSON Vazada & Papel Owner",
        "audioId": "ace_d4_1",
        "audioTitle": "4.1 Herança IAM, Papéis & Conditions",
    },
]

BRIEFINGS = {
    # =========================================================================
    # SECTION 1: SETTING UP A CLOUD SOLUTION ENVIRONMENT (20%)
    # =========================================================================
    "ace_setup": {
        "sectionBadge": "Seção 1 · 20% da Prova · Hierarquia, Billing & gcloud CLI",
        "hintAudioId": "hint_ace_setup",
        "lessons": [
            {
                "audioId": "ace_d1_1",
                "tabLabel": "1.1 Hierarquia & Cloud Identity",
                "headline": "Organização, Pastas, Projetos, Cloud Identity Groups e habilitação de APIs",
                "script": (
                    "Tudo no Google Cloud vive dentro da **Hierarquia de Recursos**: **Organização → Pastas (Folders) → Projetos → Recursos**. "
                    "A Organização nasce automaticamente quando você vincula um domínio corporativo no **Cloud Identity** (ou Google Workspace). "
                    "As Pastas agrupam departamentos (`financeiro`, `engenharia`) ou ambientes (`prod`, `dev`) — e qualquer política IAM ou **Organization Policy** "
                    "(ex.: proibir IP externo em VMs) aplicada numa Pasta é herdada por todos os Projetos dentro dela!\n\n"
                    "Cada **Projeto** é a fronteira fundamental de faturamento, cotas, APIs habilitadas e isolamento de recursos. Ele tem 3 identificadores: "
                    "**Project Name** (mutável, amigável), **Project ID** (único globalmente, imutável após criado — o que você usa no `gcloud`) e **Project Number** (gerado pelo Google, usado em Service Agents).\n\n"
                    "Regra de ouro de identidades na ACE: sincronize seu Active Directory/IdP com o **Cloud Identity** (via GCDS ou SAML/SSO) e conceda permissões IAM sempre a **Google Groups** (`gcp-devops@empresa.com`), nunca a usuários individuais — quando alguém muda de equipe, basta atualizar o grupo! "
                    "E lembre-se: antes de usar um serviço em um projeto novo, habilite sua API com `gcloud services enable`."
                ),
                "codeLang": "BASH · gcloud Resource & API Setup",
                "codeSnippet": (
                    "# Criar pasta e projeto dentro da organização\n"
                    "gcloud resource-manager folders create --display-name=\"prod-env\" --organization=123456789012\n"
                    "gcloud projects create acme-checkout-prod --folder=987654321 --name=\"Checkout Prod\"\n\n"
                    "# Habilitar APIs obrigatórias no projeto (escopo por projeto!)\n"
                    "gcloud services enable compute.googleapis.com container.googleapis.com \\\n"
                    "  run.googleapis.com monitoring.googleapis.com --project=acme-checkout-prod"
                ),
                "realExample": (
                    "❌ ERRADO: Colocar produção, homologação e desenvolvimento no mesmo projeto e dar permissões IAM direto no e-mail de cada funcionário.\n"
                    "✅ CERTO: Separar `dev`, `staging` e `prod` em Projetos distintos sob Pastas dedicadas, sincronizar usuários via Cloud Identity e atribuir papéis IAM apenas a Google Groups!"
                ),
                "decisionTable": [
                    {"when": "Aplicar políticas diferentes para Dev vs Prod em 40 projetos", "pick": "Agrupar projetos em Folders (Dev / Prod) + Organization Policies", "avoid": "Configurar cada projeto manualmente ou misturar ambientes no mesmo projeto"},
                    {"when": "Gerenciar acessos de 300 engenheiros que mudam de squad com frequência", "pick": "Cloud Identity sincronizado + papéis IAM atribuídos a Google Groups", "avoid": "Contas Gmail pessoais ou bindings IAM por e-mail individual"},
                    {"when": "Erro 'API has not been used in project before or it is disabled'", "pick": "gcloud services enable <api>.googleapis.com --project=<ID>", "avoid": "Dar papel Owner ao usuário (não habilita APIs automaticamente)"},
                    {"when": "Identificador imutável escolhido na criação e usado na CLI gcloud", "pick": "Project ID (único globalmente)", "avoid": "Project Name (pode se repetir e mudar)"},
                ],
                "glossaryEn": [
                    {"en": "Resource Hierarchy", "pt": "Hierarquia de Recursos", "tip": "Organization → Folders → Projects → Resources; políticas fluem de cima para baixo."},
                    {"en": "Cloud Identity", "pt": "Provedor de identidade Google", "tip": "Gerencia usuários/grupos corporativos sem exigir licenças pagas do Google Workspace."},
                    {"en": "Organization Policy", "pt": "Política Organizacional", "tip": "Guardrails centralizados (ex.: restringir regiões, bloquear IPs externos ou chaves JSON)."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: A prova pergunta se você precisa comprar licenças do Google Workspace para ter o nó de Organização no GCP. NÃO! O **Cloud Identity Free** já cria a Organização e permite gerenciar usuários e grupos corporativos sem custo extra!",
                "rule": "⭐ Regra de Ouro 1.1: Isolamento = Projetos separados · Guardrails em lote = Folders + Org Policies · Acesso = Cloud Identity + Google Groups · APIs = `gcloud services enable`!",
            },
            {
                "audioId": "ace_d1_2",
                "tabLabel": "1.2 Billing, Budgets & BigQuery",
                "headline": "Contas de Faturamento, Budgets & Alerts (a pegadinha!), Labels e Export no BigQuery",
                "script": (
                    "Cada projeto ativo precisa estar vinculado a exatamente UMA **Cloud Billing Account** (uma mesma Billing Account pode pagar vários projetos). "
                    "O papel **Billing Account Administrator** gerencia pagamentos e vinculação de projetos; já o **Project Billing Manager** só vincula/desvincula projetos sem ver cartões ou faturas globais.\n\n"
                    "Para governança financeira (FinOps), domine 3 ferramentas oficiais da ACE:\n"
                    "1. **Budgets & Alerts:** disparam notificações por e-mail ou **Pub/Sub** ao atingir percentuais (ex.: 50%, 90%, 100%) do gasto real ou previsto. "
                    "**ATENÇÃO MÁXIMA:** um Budget Alert **NÃO bloqueia gastos nem desliga VMs automaticamente!** Para cortar gastos em um projeto sandbox ao bater 100%, você precisa conectar o Budget a um tópico **Pub/Sub → Cloud Run Function** que chama a Billing API para desvincular o faturamento (jamais faça isso em produção!).\n"
                    "2. **Billing Export to BigQuery:** exporta custos detalhados (Standard ou Detailed usage cost) continuamente para o BigQuery, onde você cruza gastos por **Labels** (`env=prod`, `cost_center=fin`) e monta dashboards no **Looker Studio**.\n"
                    "3. **Cotas (Quotas) vs Budgets:** Cotas limitam tecnicamente recursos (ex.: máx. 24 vCPUs ou 2 GPUs por região) e podem ser aumentadas em *IAM & Admin → Quotas*."
                ),
                "codeLang": "BASH · Billing Link & SQL de Custos por Label",
                "codeSnippet": (
                    "# Listar contas de faturamento e vincular projeto\n"
                    "gcloud billing accounts list\n"
                    "gcloud billing projects link acme-checkout-prod \\\n"
                    "  --billing-account=01A2B3-C4D5E6-F7G8H9\n\n"
                    "# Consultar gasto mensal por label 'team' no Billing Export (BigQuery)\n"
                    "bq query --use_legacy_sql=false '\n"
                    "  SELECT lbl.value AS team, ROUND(SUM(cost), 2) AS total_usd\n"
                    "  FROM `finops.gcp_billing_export_v1_01A2B3`, UNNEST(labels) AS lbl\n"
                    "  WHERE lbl.key = \"team\" AND invoice.month = \"202612\"\n"
                    "  GROUP BY 1 ORDER BY 2 DESC'"
                ),
                "realExample": (
                    "❌ ERRADO: Criar um Budget de US$ 1.000 no projeto de laboratório achando que o GCP vai parar as VMs automaticamente quando atingir US$ 1.000.\n"
                    "✅ CERTO: Configurar o Budget com notificação via Pub/Sub acionando uma Cloud Run Function para desabilitar o billing (apenas em sandbox!) ou aplicar Cotas de vCPU/API e monitorar o gasto detalhado via Billing Export no BigQuery."
                ),
                "decisionTable": [
                    {"when": "Analisar custos por departamento/label com SQL e criar painel no Looker Studio", "pick": "Billing Export para BigQuery + Labels nos recursos", "avoid": "Baixar CSV manual do console todo mês"},
                    {"when": "Impedir que projeto de testes/sandbox estoure US$ 500 automaticamente", "pick": "Budget Alert → Pub/Sub → Cloud Run Function (unlink billing)", "avoid": "Apenas criar Budget Alert por e-mail (não para cobrança)"},
                    {"when": "Estimar custo de migração antes de subir recursos", "pick": "Google Cloud Pricing Calculator", "avoid": "Provisionar tudo em produção para ver a fatura"},
                    {"when": "Erro 'Quota CPUS exceeded in region us-central1'", "pick": "Solicitar aumento em IAM & Admin → Quotas (ou usar outra região)", "avoid": "Aumentar o valor do Budget (Budget não altera cota técnica)"},
                ],
                "glossaryEn": [
                    {"en": "Billing Export to BigQuery", "pt": "Exportação de faturamento", "tip": "Grava cada linha de custo/SKU/label no BigQuery para análise FinOps e Looker Studio."},
                    {"en": "Budget Alert + Pub/Sub", "pt": "Alerta de orçamento programático", "tip": "Budgets apenas notificam; automação exige Pub/Sub + Cloud Run Function."},
                    {"en": "Labels vs Quotas", "pt": "Etiquetas vs Cotas", "tip": "Labels (chave:valor) rateiam custo no billing; Quotas impõem teto técnico de uso."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Nunca confunda **Budget** com **Hard Cap (limite rígido)**! Budgets SOMENTE alertam. Além disso, o Billing Export para BigQuery **não é retroativo** — ele só exporta dados a partir do momento em que é ativado!",
                "rule": "⭐ Regra de Ouro 1.2: Rateio detalhado = Labels + Billing Export no BigQuery · Budget só alerta (cap automático = Pub/Sub + Function em sandbox) · Teto de vCPU = Quotas!",
            },
            {
                "audioId": "ace_d1_3",
                "tabLabel": "1.3 gcloud, Cloud Shell & Gemini CLI",
                "headline": "gcloud config configurations, Cloud Shell persistente e Gemini Cloud Assist / CLI",
                "script": (
                    "A ACE é a certificação mais mão-na-massa do Google Cloud — você precisa dominar a CLI `gcloud`!\n\n"
                    "• **`gcloud init` vs `gcloud config configurations`:** quando você trabalha com múltiplos projetos e contas (`dev`, `staging`, `prod`), "
                    "NUNCA fique reexecutando `gcloud init` toda hora! Crie perfis nomeados com `gcloud config configurations create prod`, defina `account`, `project`, `compute/region` e `compute/zone` com `gcloud config set`, e alterne em 1 segundo com `gcloud config configurations activate prod` (ou sobrescreva pontualmente via `--project=` ou variável `CLOUDSDK_CORE_PROJECT`).\n\n"
                    "• **Cloud Shell:** terminal Linux gerenciado no navegador já autenticado com `gcloud`, `kubectl`, `terraform`, `bq` e `git` pré-instalados. "
                    "Atenção ao armazenamento: a VM do Cloud Shell é **efêmera** (reciclada após ~20 min de inatividade — pacotes instalados com `apt` fora da home somem!), mas o diretório **`$HOME` tem um disco persistente gratuito de 5 GB** mantido entre sessões!\n\n"
                    "• **Gemini Cloud Assist & Gemini CLI (2026!):** habilite `cloudaicompanion.googleapis.com` e conceda `roles/cloudaicompanion.user` para usar o **Gemini Cloud Assist** no Console ou o **Gemini CLI** no terminal para gerar comandos `gcloud`/`kubectl`/Terraform, explicar erros de log/IAM e acelerar troubleshooting — sempre revisando comandos destrutivos antes de executá-los em produção!"
                ),
                "codeLang": "BASH · gcloud Named Configurations & Cloud Shell",
                "codeSnippet": (
                    "# Criar configuração isolada para Produção\n"
                    "gcloud config configurations create prod\n"
                    "gcloud config set account admin@acme.com\n"
                    "gcloud config set project acme-checkout-prod\n"
                    "gcloud config set compute/region southamerica-east1\n"
                    "gcloud config set compute/zone southamerica-east1-a\n\n"
                    "# Alternar rapidamente entre ambientes e checar config ativa\n"
                    "gcloud config configurations activate dev\n"
                    "gcloud config list"
                ),
                "realExample": (
                    "❌ ERRADO: Instalar ferramentas customizadas em `/usr/local/bin` no Cloud Shell e rodar `gcloud init` 10 vezes por dia para alternar entre Dev e Prod.\n"
                    "✅ CERTO: Salvar scripts e binários em `$HOME` (persistente de 5 GB no Cloud Shell) e alternar ambientes com `gcloud config configurations activate <nome>`!"
                ),
                "decisionTable": [
                    {"when": "Alternar frequentemente entre projetos/contas/regiões dev e prod na CLI", "pick": "gcloud config configurations create + activate", "avoid": "Rodar gcloud init repetidamente"},
                    {"when": "Manter scripts bash e arquivos Terraform salvos no Cloud Shell entre sessões", "pick": "Salvar dentro de $HOME (5 GB persistente) ou repositório Git", "avoid": "Salvar em /tmp ou depender de pacotes apt fora de $HOME"},
                    {"when": "Usar Gemini Cloud Assist / Gemini CLI para ajudar com comandos e diagnósticos", "pick": "Habilitar cloudaicompanion.googleapis.com + roles/cloudaicompanion.user", "avoid": "Conceder papel Editor/Owner ou executar comandos gerados sem revisão"},
                    {"when": "Executar um único comando gcloud em outro projeto sem trocar a config padrão", "pick": "Flag --project=OUTRO_ID (ou flag --configuration=prod)", "avoid": "Alterar o projeto padrão globalmente e esquecer de voltar"},
                ],
                "glossaryEn": [
                    {"en": "Named Configurations", "pt": "Perfis nomeados do gcloud", "tip": "Armazenam account, project, region e zone por ambiente; alternáveis com activate."},
                    {"en": "Cloud Shell $HOME", "pt": "Disco persistente de 5 GB", "tip": "Sobrevive ao desligamento da VM efêmera do Cloud Shell (diferente de /tmp e /etc)."},
                    {"en": "Gemini Cloud Assist", "pt": "Assistente IA do Google Cloud", "tip": "Requer API cloudaicompanion.googleapis.com e papel roles/cloudaicompanion.user."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: `gcloud config set project` muda o padrão permanentemente na configuração ativa. Se o enunciado pede para manter o ambiente padrão intacto e alternar facilmente entre 3 ambientes (Dev, QA, Prod) com contas diferentes, a resposta SEMPRE é **gcloud config configurations**!",
                "rule": "⭐ Regra de Ouro 1.3: Múltiplos ambientes na CLI = `gcloud config configurations` · Cloud Shell = VM efêmera + `$HOME` 5 GB persistente · Gemini Cloud Assist = API `cloudaicompanion` + revisão humana!",
            },
        ],
    },

    # =========================================================================
    # SECTION 2: PLANNING AND IMPLEMENTING A CLOUD SOLUTION (30% — TOP WEIGHT!)
    # =========================================================================
    "ace_plan_deploy": {
        "sectionBadge": "Seção 2 · 30% da Prova (MAIOR PESO!) · Compute, Dados, VPC & IaC",
        "hintAudioId": "hint_ace_plan_deploy",
        "lessons": [
            {
                "audioId": "ace_d2_1",
                "tabLabel": "2.1 Compute: GCE, GKE & Cloud Run",
                "headline": "Escolhendo e implantando Compute Engine (MIGs/Spot), GKE (Autopilot vs Standard) e Cloud Run",
                "script": (
                    "Na Seção 2 (30% da prova!), saber escolher o serviço de computação exato pelo nível de controle vs. esforço operacional vale muitos pontos:\n\n"
                    "• **Compute Engine (IaaS / VMs):** quando precisa de controle total do SO, software legado, licença BYOL (**Sole-Tenant Nodes**) ou disco persistente específico. "
                    "Para alta disponibilidade e autoescala, crie um **Instance Template** (imutável!) e um **Regional Managed Instance Group (MIG)** com health check (autohealing) e autoscaler. "
                    "Para jobs batch tolerantes a interrupção com checkpoint → **Spot VMs** (`--provisioning-model=SPOT`, até 91% de desconto!).\n"
                    "• **GKE (Kubernetes gerenciado):** escolha **GKE Autopilot** por padrão (Google gerencia nodes, segurança e autoscaling; você paga só pelos Pods!) — só escolha **GKE Standard** se precisar de controle de node pools, kernel customizado, DaemonSets privilegiados ou tipos de máquina específicos.\n"
                    "• **Cloud Run (Containers Serverless):** escolha #1 para APIs/serviços containerizados stateless com tráfego variável — escala até **zero** (paga só por requisição), aceita qualquer linguagem/binário e tem zero gestão de cluster!\n"
                    "• **Cloud Run Functions (2ª geração):** funções leves acionadas por eventos únicos (ex.: novo arquivo no Cloud Storage ou mensagem Pub/Sub via Eventarc) sem nem escrever Dockerfile."
                ),
                "codeLang": "BASH · MIG Regional, GKE Autopilot & Cloud Run",
                "codeSnippet": (
                    "# 1. Compute Engine: Template + Regional MIG com Autoscaling\n"
                    "gcloud compute instance-templates create web-tpl-v1 \\\n"
                    "  --machine-type=e2-medium --tags=http-server\n"
                    "gcloud compute instance-groups managed create web-mig \\\n"
                    "  --template=web-tpl-v1 --size=3 --region=us-central1\n"
                    "gcloud compute instance-groups managed set-autoscaling web-mig \\\n"
                    "  --region=us-central1 --min-num-replicas=2 --max-num-replicas=10 \\\n"
                    "  --target-cpu-utilization=0.70\n\n"
                    "# 2. GKE Autopilot & 3. Cloud Run serverless\n"
                    "gcloud container clusters create-auto prod-autopilot --region=us-central1\n"
                    "gcloud run deploy checkout-api --image=us-central1-docker.pkg.dev/p/repo/api:v1 \\\n"
                    "  --region=us-central1 --allow-unauthenticated"
                ),
                "realExample": (
                    "❌ ERRADO: Subir um cluster GKE Standard de 3 nodes 24/7 para rodar um pequeno serviço containerizado que recebe requisições apenas em horário comercial.\n"
                    "✅ CERTO: Implantar no **Cloud Run** (escala a zero à noite, zero gestão de nodes e custo proporcional ao uso real) — ou usar **Spot VMs** se for um batch tolerante a falhas!"
                ),
                "decisionTable": [
                    {"when": "App stateless em container com picos e períodos ociosos (escala a zero)", "pick": "Cloud Run", "avoid": "GKE Standard 24/7 ou VMs GCE manuais"},
                    {"when": "Microsserviços Kubernetes sem querer gerenciar node pools nem upgrades", "pick": "GKE Autopilot (create-auto)", "avoid": "GKE Standard sem requisito de controle de nó"},
                    {"when": "Batch longo com checkpoint tolerante a preempção buscando custo mínimo", "pick": "Compute Engine Spot VMs (--provisioning-model=SPOT)", "avoid": "VMs on-demand padrão"},
                    {"when": "App legado dependente de SO Windows/Linux com HA contra queda de zona", "pick": "Regional MIG + Instance Template + Health Check", "avoid": "Zonal MIG (não sobrevive à queda de uma zona inteira)"},
                ],
                "glossaryEn": [
                    {"en": "Regional MIG", "pt": "Grupo gerenciado regional", "tip": "Espalha VMs por múltiplas zonas na região, protegendo contra falha zonal."},
                    {"en": "Spot VMs", "pt": "VMs excedentes de baixíssimo custo", "tip": "Até 91% mais baratas, podem ser interrompidas pelo GCP a qualquer momento."},
                    {"en": "GKE Autopilot", "pt": "GKE totalmente gerenciado", "tip": "Google gerencia os nós; você configura apenas Pods e paga pelos recursos dos Pods."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Um **Instance Template é IMUTÁVEL**! Se a questão pergunta como atualizar a imagem ou o machine-type de um MIG existente, você NÃO edita o template — você cria um **novo Instance Template** (`v2`) e inicia um **rolling update** no MIG!",
                "rule": "⭐ Regra de Ouro 2.1: Evento simples = Cloud Run Functions · Container stateless/scale-to-zero = Cloud Run · K8s sem gerir nós = GKE Autopilot · Batch barato = Spot VMs · HA de VMs = Regional MIG!",
            },
            {
                "audioId": "ace_d2_2",
                "tabLabel": "2.2 Storage & Bancos de Dados",
                "headline": "Cloud Storage (Classes/Lifecycle/Autoclass), Block/NFS e a Matriz Definitiva de Bancos GCP",
                "script": (
                    "Você precisa acertar 100% das escolhas de armazenamento e banco de dados na ACE:\n\n"
                    "1. **Cloud Storage (Objetos):** todas as 4 classes têm a **mesma baixa latência em ms e a mesma API**, mudando apenas custo de armazenamento vs. custo de leitura e **duração mínima**: "
                    "**Standard** (0 dias — acesso frequente), **Nearline** (30 dias — <1x/mês), **Coldline** (90 dias — <1x/trimestre), **Archive** (365 dias — <1x/ano, auditoria/DR). "
                    "Use **Object Lifecycle Management** quando a regra de idade é previsível (ex.: mover para Coldline após 90 dias e deletar após 7 anos), ou **Autoclass** quando o padrão de acesso é imprevisível! Sempre prefira **Uniform Bucket-Level Access** (controle apenas via IAM, sem ACLs legadas).\n\n"
                    "2. **Disco & Arquivos:** **Persistent Disk / Hyperdisk** (bloco para 1 VM; Hyperdisk ajusta IOPS/throughput dinamicamente) · **Filestore** (NFS gerenciado compartilhado **ReadWriteMany** entre várias VMs ou Pods GKE).\n\n"
                    "3. **Bancos de Dados:**\n"
                    "   • **Cloud SQL:** relacional gerenciado regional (PostgreSQL, MySQL, SQL Server) até ~64 TB — apps corporativos clássicos (OLTP regional).\n"
                    "   • **Cloud Spanner:** SQL relacional **globalmente distribuído**, escala horizontal ilimitada, consistência forte ACID e 99,999% SLA.\n"
                    "   • **Firestore:** NoSQL de documentos serverless, tempo real + sync offline para apps web/mobile.\n"
                    "   • **Cloud Bigtable:** NoSQL wide-column de petabytes, latência <10 ms e altíssima taxa de escrita (IoT, telemetria, séries temporais, adtech).\n"
                    "   • **BigQuery:** Data Warehouse analítico serverless (OLAP/BI em petabytes via SQL)."
                ),
                "codeLang": "BASH · gcloud storage (Autoclass & Lifecycle)",
                "codeSnippet": (
                    "# Criar bucket regional seguro com Uniform Access e Autoclass\n"
                    "gcloud storage buckets create gs://acme-datalake-br \\\n"
                    "  --location=southamerica-east1 \\\n"
                    "  --uniform-bucket-level-access \\\n"
                    "  --enable-autoclass\n\n"
                    "# Aplicar regra de Lifecycle (ex.: Archive após 365d, deletar após 2555d)\n"
                    "gcloud storage buckets update gs://acme-audit-logs \\\n"
                    "  --lifecycle-file=lifecycle-7y.json"
                ),
                "realExample": (
                    "❌ ERRADO: Usar Cloud SQL para ingerir 300.000 leituras de sensores IoT por segundo com retenção de petabytes, ou achar que Archive Storage demora horas para restaurar como fita.\n"
                    "✅ CERTO: Usar **Cloud Bigtable** para séries temporais/IoT de altíssima vazão (<10 ms) e lembrar que o **Cloud Storage Archive** entrega dados em milissegundos (mas cobra taxa de recuperação e mínimo de 365 dias)!"
                ),
                "decisionTable": [
                    {"when": "Objetos com padrão de acesso imprevisível (otimizar custo sem regras manuais)", "pick": "Cloud Storage Autoclass", "avoid": "Deixar tudo em Standard ou adivinhar idade de Lifecycle"},
                    {"when": "Sistema de arquivos NFS compartilhado (ReadWriteMany) entre múltiplas VMs/Pods", "pick": "Filestore", "avoid": "Persistent Disk em modo escrita simultânea (não é filesystem compartilhado)"},
                    {"when": "Banco SQL global multi-região com escrita horizontal e consistência forte ACID", "pick": "Cloud Spanner", "avoid": "Cloud SQL (escala vertical regional; réplicas são só leitura)"},
                    {"when": "Ingestão massiva IoT / telemetria / time-series em petabytes (<10 ms)", "pick": "Cloud Bigtable", "avoid": "Firestore ou Cloud SQL"},
                ],
                "glossaryEn": [
                    {"en": "Autoclass", "pt": "Transição automática de classe", "tip": "Move objetos automaticamente entre Standard/Nearline/Coldline/Archive conforme uso real."},
                    {"en": "Uniform Bucket-Level Access", "pt": "Acesso uniforme por IAM", "tip": "Desabilita ACLs legadas por objeto e unifica controle de acesso no IAM."},
                    {"en": "Hyperdisk", "pt": "Disco de bloco dinâmico", "tip": "Permite provisionar e ajustar IOPS e throughput independentemente do tamanho do disco."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Se você deleta um objeto do **Archive** com apenas 60 dias de vida, você paga **taxa de exclusão antecipada (early deletion fee)** pelos 305 dias restantes (mínimo: Nearline 30d, Coldline 90d, Archive 365d)! E lembre: `gcloud storage` é o comando moderno recomendado no lugar do antigo `gsutil`.",
                "rule": "⭐ Regra de Ouro 2.2: SQL regional = Cloud SQL · SQL global horizontal = Spanner · Mobile/Docs = Firestore · IoT/Time-series = Bigtable · BI Petabyte = BigQuery · NFS compartilhado = Filestore!",
            },
            {
                "audioId": "ace_d2_3",
                "tabLabel": "2.3 VPC, Load Balancing & Terraform",
                "headline": "VPC Custom-Mode, Secondary Ranges (GKE), Cloud NAT, Load Balancers e Terraform/Infra Manager",
                "script": (
                    "No Google Cloud, a **VPC é um recurso GLOBAL** e as **Subnets são REGIONAIS** (abrangem todas as zonas daquela região!). "
                    "Em produção, crie SEMPRE VPCs em **Custom Mode** (nunca Auto Mode, pois o bloco `10.128.0.0/9` conflita com redes on-premises e VPC Peering). "
                    "Precisa de mais IPs numa subnet ativa? Use `gcloud compute networks subnets expand-ip-range` — expande sem downtime (mas nunca pode encolher!).\n\n"
                    "Conceitos de rede obrigatórios na ACE:\n"
                    "• **GKE VPC-Native (Alias IPs):** exige **Secondary IP Ranges** na subnet (um range para Pods e outro para Services).\n"
                    "• **VMs Privadas (sem IP externo):** ative **Private Google Access** na subnet para acessar APIs do Google (`BigQuery`, `GCS`) internamente, e configure **Cloud NAT** (com Cloud Router) para saída à internet pública (ex.: `apt update`) sem expor entrada pública!\n"
                    "• **Conectividade Híbrida & Multi-VPC:** **Shared VPC** centraliza rede num Host Project para vários Service Projects; **VPC Peering** liga duas VPCs mas **NÃO é transitivo**; **HA VPN** entrega túnel IPsec criptografado com **99,99% SLA** (via BGP no Cloud Router).\n"
                    "• **Load Balancers:** HTTP(S) global com IP Anycast único + roteamento por URL + Cloud Armor → **Global External Application Load Balancer**.\n"
                    "• **IaC (Terraform & Infrastructure Manager):** guarde o arquivo de estado (`terraform.tfstate`) em um **bucket Cloud Storage versionado** (remote backend — nunca no Git nem no notebook!) e conheça o **Google Cloud Infrastructure Manager**, serviço gerenciado que executa módulos Terraform direto no GCP!"
                ),
                "codeLang": "HCL · Terraform VPC Custom + Subnet GKE + Remote State",
                "codeSnippet": (
                    "terraform {\n"
                    "  backend \"gcs\" {\n"
                    "    bucket = \"acme-tfstate-prod\"  # bucket versionado!\n"
                    "    prefix = \"network/vpc-prod\"\n"
                    "  }\n"
                    "}\n\n"
                    "resource \"google_compute_subnetwork\" \"gke_subnet\" {\n"
                    "  name                     = \"sub-gke-us-central1\"\n"
                    "  region                   = \"us-central1\"\n"
                    "  network                  = google_compute_network.vpc_prod.id\n"
                    "  ip_cidr_range            = \"10.10.0.0/20\"\n"
                    "  private_ip_google_access = true\n"
                    "  secondary_ip_range { range_name = \"pods\";     ip_cidr_range = \"10.20.0.0/14\" }\n"
                    "  secondary_ip_range { range_name = \"services\"; ip_cidr_range = \"10.24.0.0/20\" }\n"
                    "}"
                ),
                "realExample": (
                    "❌ ERRADO: Dar IPs externos temporários a VMs privadas só para baixarem patches do `apt`, ou commitar `terraform.tfstate` dentro do repositório Git.\n"
                    "✅ CERTO: Manter VMs 100% privadas com **Cloud NAT** (saída internet) + **Private Google Access** (APIs GCP) e armazenar `terraform.tfstate` em um **GCS Remote Backend com Object Versioning**!"
                ),
                "decisionTable": [
                    {"when": "VMs sem IP público precisam baixar atualizações da internet (ex.: GitHub/apt)", "pick": "Cloud NAT (junto com Cloud Router)", "avoid": "Atribuir IP externo ou criar NAT VM manual"},
                    {"when": "VMs sem IP público precisam chamar Cloud Storage ou BigQuery", "pick": "Private Google Access na subnet", "avoid": "Enviar tráfego pela internet pública"},
                    {"when": "Subnet /24 ficou sem IPs disponíveis em produção sem downtime", "pick": "gcloud compute networks subnets expand-ip-range", "avoid": "Recriar a subnet ou migrar todas as VMs"},
                    {"when": "App HTTP/S global com 1 IP Anycast, TLS e roteamento /api vs /static", "pick": "Global External Application Load Balancer", "avoid": "External Passthrough Network Load Balancer (L4 regional)"},
                ],
                "glossaryEn": [
                    {"en": "Cloud NAT", "pt": "NAT gerenciado de saída", "tip": "Permite tráfego de saída à internet para VMs/GKE privados sem permitir entrada."},
                    {"en": "Shared VPC", "pt": "VPC compartilhada centralizada", "tip": "Time de redes controla subnets/firewalls no Host Project; squads criam VMs nos Service Projects."},
                    {"en": "Infrastructure Manager", "pt": "Terraform gerenciado pelo GCP", "tip": "Automatiza deploy e gestão de estado Terraform nativamente via API/gcloud."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: **VPC Network Peering NÃO é transitivo!** Se VPC-A faz peering com VPC-B, e VPC-B faz peering com VPC-C, VPC-A **NÃO** conversa com VPC-C! Para arquiteturas centralizadas entre projetos da mesma organização, prefira **Shared VPC**.",
                "rule": "⭐ Regra de Ouro 2.3: VPC é global, Subnet é regional · Saída internet privada = Cloud NAT · APIs GCP privadas = Private Google Access · State Terraform = GCS versionado!",
            },
        ],
    },

    # =========================================================================
    # SECTION 3: ENSURING SUCCESSFUL OPERATION OF A CLOUD SOLUTION (30% — TOP WEIGHT!)
    # =========================================================================
    "ace_operations": {
        "sectionBadge": "Seção 3 · 30% da Prova (MAIOR PESO!) · GCE, GKE, Cloud Run & Observabilidade",
        "hintAudioId": "hint_ace_operations",
        "lessons": [
            {
                "audioId": "ace_d3_1",
                "tabLabel": "3.1 Operando GCE: IAP, OS Login & Discos",
                "headline": "Acesso seguro a VMs privadas (IAP + OS Login), resize online de discos, Snapshots e Serial Console",
                "script": (
                    "Operar Compute Engine no nível ACE significa gerenciar VMs com segurança máxima e zero downtime:\n\n"
                    "• **SSH sem IP Público (IAP TCP Forwarding):** em produção, VMs não devem ter IP externo nem SSH aberto para `0.0.0.0/0`! "
                    "Use **Identity-Aware Proxy (IAP)**: crie uma regra de firewall permitindo TCP `22` (ou `3389` RDP) SOMENTE do bloco oficial do IAP **`35.235.240.0/20`**, "
                    "conceda `roles/iap.tunnelResourceAccessor` e conecte com `gcloud compute ssh VM --tunnel-through-iap`!\n"
                    "• **OS Login (`enable-oslogin=TRUE`):** substitui o caos de chaves SSH manuais nos metadados pela gestão centralizada via **IAM** (`roles/compute.osLogin` ou `roles/compute.osAdminLogin`). Se o funcionário sai da empresa, o acesso SSH morre na hora!\n"
                    "• **Resize de Disco Online:** rodar `gcloud compute disks resize` aumenta o bloco virtual sem reiniciar a VM, **MAS o sistema de arquivos Linux (`df -h`) só enxerga o espaço novo depois de expandir a partição e o filesystem (`growpart` + `resize2fs`/`xfs_growfs`) dentro do SO!**\n"
                    "• **Snapshots & Live Migration:** Snapshots são **incrementais** (ótimos para backup barato e restauração em outra região/zona via Snapshot Schedule). VMs padrão fazem **Live Migration** durante manutenção de host, mas VMs com **GPU ou Local SSD** NÃO suportam live migration (`onHostMaintenance=TERMINATE`). Para depurar falha de boot ou startup script, leia o **Serial Console** (`get-serial-port-output`)."
                ),
                "codeLang": "BASH · IAP SSH, OS Login, Disk Resize & Snapshots",
                "codeSnippet": (
                    "# 1. Firewall para IAP SSH + conexão segura sem IP externo\n"
                    "gcloud compute firewall-rules create allow-ssh-iap \\\n"
                    "  --network=vpc-prod --direction=INGRESS --action=ALLOW \\\n"
                    "  --rules=tcp:22 --source-ranges=35.235.240.0/20\n"
                    "gcloud compute ssh app-vm-1 --zone=us-central1-a --tunnel-through-iap\n\n"
                    "# 2. Expandir disco online (depois expandir FS no SO com resize2fs/xfs_growfs!)\n"
                    "gcloud compute disks resize data-disk-1 --size=500GB --zone=us-central1-a\n\n"
                    "# 3. Ler logs de boot / startup script no Serial Console\n"
                    "gcloud compute instances get-serial-port-output app-vm-1 --zone=us-central1-a"
                ),
                "realExample": (
                    "❌ ERRADO: Abrir TCP 22 para `0.0.0.0/0` com IP público para fazer manutenção rápida, ou achar que `gcloud compute disks resize` já libera espaço no `df -h` sozinho.\n"
                    "✅ CERTO: Usar **IAP (`35.235.240.0/20`) + OS Login** para SSH sem IP externo, e após `disks resize` executar `growpart` + `resize2fs`/`xfs_growfs` dentro da VM!"
                ),
                "decisionTable": [
                    {"when": "Fazer SSH/RDP em VM privada sem IP externo nem bastion host", "pick": "IAP Tunneling (--tunnel-through-iap + 35.235.240.0/20)", "avoid": "Criar IP público temporário ou manter bastion host manual"},
                    {"when": "Revogar SSH automaticamente quando funcionário sai do Cloud Identity", "pick": "OS Login (enable-oslogin=TRUE + roles/compute.osLogin)", "avoid": "Chaves SSH gravadas manualmente nos metadados do projeto"},
                    {"when": "Disco foi redimensionado via gcloud mas `df -h` mostra o tamanho antigo", "pick": "Expandir partição e filesystem no SO (growpart + resize2fs/xfs_growfs)", "avoid": "Criar snapshot e recriar a VM inteira"},
                    {"when": "VM não responde a SSH após boot e startup script suspeito falhou", "pick": "gcloud compute instances get-serial-port-output", "avoid": "Tentar ver Cloud Trace (não captura boot do kernel)"},
                ],
                "glossaryEn": [
                    {"en": "IAP TCP Forwarding", "pt": "Túnel SSH/RDP via IAP", "tip": "Origem fixa 35.235.240.0/20; dispensa IP público e bastion host."},
                    {"en": "OS Login", "pt": "Login Linux integrado ao IAM", "tip": "Associa conta Linux à identidade Google/IAM com suporte a 2FA e auditoria."},
                    {"en": "Incremental Snapshot", "pt": "Snapshot incremental de disco", "tip": "Salva apenas blocos alterados desde o snapshot anterior; pode restaurar em outra região."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Decore o CIDR **`35.235.240.0/20`**! Ele cai diretamente em questões sobre acesso SSH/RDP a VMs privadas via **Identity-Aware Proxy (IAP)** — e lembre que além do firewall, o usuário precisa de `roles/iap.tunnelResourceAccessor`!",
                "rule": "⭐ Regra de Ouro 3.1: SSH em VM privada = IAP (`35.235.240.0/20`) + OS Login · Disk resize exige crescer filesystem no SO · Erro de boot = Serial Console!",
            },
            {
                "audioId": "ace_d3_2",
                "tabLabel": "3.2 GKE, kubectl & Cloud Run Ops",
                "headline": "Troubleshooting com kubectl, Autoscaling GKE (HPA/VPA/CA), Artifact Registry e Cloud Run Canary",
                "script": (
                    "Domine os comandos reais que o engenheiro ACE digita todo dia no GKE e no Cloud Run:\n\n"
                    "1. **Conectar e diagnosticar GKE:**\n"
                    "   • `gcloud container clusters get-credentials <cluster> --region=<reg>` configura o `kubectl`.\n"
                    "   • **`ImagePullBackOff`:** rode `kubectl describe pod <pod>` — quase sempre é nome de imagem errado ou falta de `roles/artifactregistry.reader` no Service Account do node/workload para puxar do **Artifact Registry**!\n"
                    "   • **`CrashLoopBackOff`:** o container inicia e quebra → veja o log do container que morreu com **`kubectl logs <pod> --previous`** e faça rollback rápido com **`kubectl rollout undo deployment/<nome>`**!\n"
                    "   • **`Pending` (`Insufficient cpu/memory`):** não cabe em nenhum nó → **HPA** (Horizontal Pod Autoscaler) só cria mais Pods; quem adiciona **Nós** ao cluster é o **Cluster Autoscaler** (ou Node Auto-Provisioning / GKE Autopilot)!\n\n"
                    "2. **Cloud Run em Produção:** cada deploy gera uma **Revision** imutável. Para canary seguro, implante com `--no-traffic --tag=canary` (gera URL exclusiva de teste!), divida tráfego com `gcloud run services update-traffic --to-revisions=v2=10,v1=90`, use **`--min-instances`** para zerar *cold starts* e **`--max-instances`** para proteger bancos downstream contra picos!"
                ),
                "codeLang": "BASH · kubectl Troubleshooting & Cloud Run Canary",
                "codeSnippet": (
                    "# Configurar kubectl e diagnosticar Pod falhando\n"
                    "gcloud container clusters get-credentials prod-gke --region=us-central1\n"
                    "kubectl describe pod checkout-7d9f8b-x2k9p -n prod\n"
                    "kubectl logs checkout-7d9f8b-x2k9p -n prod --previous\n"
                    "kubectl rollout undo deployment/checkout -n prod\n\n"
                    "# Cloud Run: deploy canary sem tráfego + split 10% / 90%\n"
                    "gcloud run deploy billing-api --image=...:v2 --no-traffic --tag=canary\n"
                    "gcloud run services update-traffic billing-api \\\n"
                    "  --to-revisions=billing-api-v2=10,billing-api-v1=90 --region=us-central1"
                ),
                "realExample": (
                    "❌ ERRADO: Ver Pods em status `Pending` por falta de CPU e aumentar o `maxReplicas` do HPA (só cria mais Pods travados em Pending!).\n"
                    "✅ CERTO: Habilitar o **Cluster Autoscaler** no node pool (para provisionar novos nós quando Pods ficarem Pending) e ajustar corretamente `resources.requests` nos manifests!"
                ),
                "decisionTable": [
                    {"when": "Pod em CrashLoopBackOff após novo deploy no GKE", "pick": "kubectl logs <pod> --previous + kubectl rollout undo deployment/...", "avoid": "Deletar o cluster ou reiniciar o nó inteiro"},
                    {"when": "Pods em estado Pending com erro 'Insufficient cpu'", "pick": "Cluster Autoscaler (escala Nós) + revisar Pod requests", "avoid": "Aumentar apenas HPA (HPA escala Pods, não Nós)"},
                    {"when": "Testar nova versão no Cloud Run com 10% do tráfego e rollback instantâneo", "pick": "Deploy --no-traffic --tag=canary + update-traffic --to-revisions", "avoid": "Criar segundo serviço Cloud Run separado"},
                    {"when": "Eliminar cold start no Cloud Run E limitar conexões no Cloud SQL", "pick": "Configurar --min-instances (sem cold start) e --max-instances (teto)", "avoid": "Migrar tudo para Compute Engine sem necessidade"},
                ],
                "glossaryEn": [
                    {"en": "HPA vs Cluster Autoscaler", "pt": "Escala de Pods vs Nós", "tip": "HPA ajusta réplicas de Pods; Cluster Autoscaler adiciona/remove Nós (VMs) no pool."},
                    {"en": "Artifact Registry", "pt": "Registro universal de artefatos", "tip": "Substituto oficial do legado Container Registry (gcr.io); guarda Docker, Maven, npm, Python."},
                    {"en": "Cloud Run Revisions", "pt": "Versões imutáveis do Cloud Run", "tip": "Permitem tags de preview, canary split de tráfego e rollback em segundos."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Nunca confunda **HPA**, **VPA** e **Cluster Autoscaler**! HPA = mais/menos Pods; VPA = recomenda/ajusta CPU/RAM por Pod (evite usar VPA no modo Auto na mesma métrica CPU/mem que o HPA!); Cluster Autoscaler = mais/menos VMs (Nós)!",
                "rule": "⭐ Regra de Ouro 3.2: `Pending` = Cluster Autoscaler · `ImagePullBackOff` = `describe pod` + `artifactregistry.reader` · `CrashLoopBackOff` = `logs --previous` + `rollout undo` · Cloud Run = `--min-instances` (cold start) & `update-traffic`!",
            },
            {
                "audioId": "ace_d3_3",
                "tabLabel": "3.3 Logging, Monitoring & Trace",
                "headline": "Log Router Sinks, Exclusion Filters, Ops Agent, Uptime Checks, Metrics Scope e Cloud Trace",
                "script": (
                    "A observabilidade do Google Cloud (**Cloud Observability**) é campeã de questões na Seção 3:\n\n"
                    "1. **Cloud Logging & Log Router:** todos os logs passam pelo Log Router, onde você cria **Sinks** para rotear cópias para:\n"
                    "   • **Cloud Storage** (arquivo morto barato para retenção regulatória de 5–7 anos);\n"
                    "   • **BigQuery** (análise SQL rápida de tendências de erro);\n"
                    "   • **Pub/Sub** (streaming em tempo real para SIEM externo como Splunk/Datadog);\n"
                    "   • **Log Buckets** (busca nativa no Logs Explorer com retenção customizável de 1 a 3.650 dias).\n"
                    "   Para cortar custos de logs ruidosos (ex.: `DEBUG` ou health checks), crie **Exclusion Filters** no sink `_Default` (o sink `_Required` de Audit Logs é gratuito e imutável!).\n\n"
                    "2. **Cloud Monitoring:** sem agente, o GCP só mede CPU, disco I/O e rede do hypervisor — **ele NÃO vê memória RAM usada nem espaço livre no disco dentro do SO!** Para coletar RAM, espaço em disco e logs de apps em VMs GCE, instale o **Ops Agent** (agente unificado que substituiu os antigos agentes separados de Logging e Monitoring!).\n"
                    "   Use **Uptime Checks** + **Alerting Policies** para testar endpoints HTTP de fora; use um **Scoping Project (Metrics Scope)** dedicado para monitorar dezenas de projetos num único painel!\n\n"
                    "3. **Trace & Error Reporting:** **Cloud Trace** encontra qual microsserviço/RPC causou lentidão (latência distribuída); **Error Reporting** agrupa e alerta sobre exceções/stack traces."
                ),
                "codeLang": "BASH · Log Router Sinks & Consulta gcloud logging",
                "codeSnippet": (
                    "# 1. Exportar logs de auditoria/erro para BigQuery para análise SQL\n"
                    "gcloud logging sinks create bq-errors-sink \\\n"
                    "  bigquery.googleapis.com/projects/acme-sec/datasets/prod_logs \\\n"
                    "  --log-filter='severity >= ERROR'\n\n"
                    "# 2. Arquivar logs por 7 anos em bucket Cloud Storage econômico\n"
                    "gcloud logging sinks create gcs-archive-sink \\\n"
                    "  storage.googleapis.com/acme-logs-archive-7y\n\n"
                    "# 3. Filtrar logs recentes direto pela CLI\n"
                    "gcloud logging read 'resource.type=\"cloud_run_revision\" AND severity>=ERROR' --limit=20"
                ),
                "realExample": (
                    "❌ ERRADO: Tentar criar um alerta de 'Memória RAM > 85%' em VMs Compute Engine padrão sem instalar o Ops Agent — a métrica simplesmente não existe!\n"
                    "✅ CERTO: Instalar o **Ops Agent** (via VM Manager Ops Agent Policy em escala) para enviar métricas de RAM/disco e logs da aplicação ao Cloud Observability!"
                ),
                "decisionTable": [
                    {"when": "Monitorar uso de RAM e espaço livre em disco dentro de VMs GCE", "pick": "Instalar Ops Agent (unificado para métricas + logs)", "avoid": "Métricas padrão do hypervisor (só mostram CPU/rede/IOPS)"},
                    {"when": "Guardar logs por 7 anos com menor custo vs consultar logs em SQL", "pick": "Log Router Sink → Cloud Storage (7 anos) / BigQuery (SQL)", "avoid": "Aumentar retenção de tudo sem avaliar custo ou fazer script manual"},
                    {"when": "Reduzir fatura de Cloud Logging causada por logs DEBUG de health checks", "pick": "Exclusion Filter no sink _Default", "avoid": "Desativar Cloud Audit Logs (não pode desativar Admin Activity)"},
                    {"when": "Descobrir qual microsserviço causou latência de 2s em uma requisição", "pick": "Cloud Trace", "avoid": "Uptime Checks (só medem se a URL está no ar)"},
                ],
                "glossaryEn": [
                    {"en": "Ops Agent", "pt": "Agente unificado de VM", "tip": "Coleta RAM, espaço em disco e logs de SO/aplicação em VMs Compute Engine."},
                    {"en": "Log Router Sink", "pt": "Roteador de saída de logs", "tip": "Envia logs filtrados para GCS, BigQuery, Pub/Sub ou outro Log Bucket."},
                    {"en": "Metrics Scope", "pt": "Escopo de monitoramento multi-projeto", "tip": "Permite que um Scoping Project central monitore métricas de dezenas de projetos."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Após criar um **Log Router Sink** para BigQuery ou Cloud Storage, o sink gera uma **writer identity** (Service Account) — você PRECISA conceder permissão de escrita (`BigQuery Data Editor` ou `Storage Object Creator`) para essa `writerIdentity` no destino, senão nenhum log chega lá!",
                "rule": "⭐ Regra de Ouro 3.3: RAM/Disco em VM = Ops Agent · Arquivo barato = Sink GCS · SQL em logs = Sink BigQuery · Cortar ruído = Exclusion Filter · Multi-projeto = Metrics Scope · Latência distribuída = Cloud Trace!",
            },
        ],
    },

    # =========================================================================
    # SECTION 4: CONFIGURING ACCESS AND SECURITY (20%)
    # =========================================================================
    "ace_security": {
        "sectionBadge": "Seção 4 · 20% da Prova · IAM, Service Accounts, Audit Logs & Firewall",
        "hintAudioId": "hint_ace_security",
        "lessons": [
            {
                "audioId": "ace_d4_1",
                "tabLabel": "4.1 Herança IAM, Papéis & Conditions",
                "headline": "Herança aditiva do IAM, Basic vs Predefined vs Custom Roles e IAM Conditions",
                "script": (
                    "No Google Cloud IAM, uma política responde **QUEM (Principal)** pode fazer **O QUÊ (Role)** em **QUAL RECURSO**:\n\n"
                    "• **Herança de Políticas (Regra #1 de prova!):** políticas de permissão (**Allow**) fluem de cima para baixo (`Org → Folder → Project → Resource`) e são **estritamente ADITIVAS (união)**. "
                    "Um Projeto **NUNCA consegue remover** uma permissão Allow herdada de uma Pasta ou da Organização! Se alguém herdou `Editor` da Pasta, só removendo na Pasta (ou criando uma **IAM Deny Policy**) você tira o acesso.\n"
                    "• **Escolha de Papéis (Princípio do Menor Privilégio):**\n"
                    "  1. **Basic Roles** (`Owner`, `Editor`, `Viewer`): amplos demais — **EVITE em produção!** (Até `Viewer` lê dados de quase todos os serviços!).\n"
                    "  2. **Predefined Roles** (ex.: `roles/storage.objectViewer`, `roles/bigquery.jobUser`): gerenciados pelo Google, granulares — **SEMPRE a primeira escolha!**\n"
                    "  3. **Custom Roles:** crie SOMENTE quando nenhum papel predefinido entregar o conjunto mínimo exato (ex.: só `compute.instances.start` e `stop` sem `delete`). Você passa a ser responsável por manter esse papel.\n"
                    "• **IAM Conditions:** concedem acesso condicional — ex.: acesso temporário até sexta 18h (`request.time < timestamp(...)`) ou restrito a objetos com prefixo específico (`resource.name.startsWith(...)`)!"
                ),
                "codeLang": "BASH · IAM Policy Binding com IAM Condition Temporária",
                "codeSnippet": (
                    "# Conceder acesso temporário e restrito a um prefixo de bucket via IAM Condition\n"
                    "gcloud projects add-iam-policy-binding acme-data-prod \\\n"
                    "  --member='group:contractors-etl@acme.com' \\\n"
                    "  --role='roles/storage.objectAdmin' \\\n"
                    "  --condition='expression=request.time < timestamp(\"2026-12-31T18:00:00Z\") && \n"
                    "resource.name.startsWith(\"projects/_/buckets/acme-staging/objects/temp/\"),\n"
                    "title=TempContractorAccess'"
                ),
                "realExample": (
                    "❌ ERRADO: Conceder `roles/viewer` a um analista que só precisa ver uma tabela do BigQuery, ou tentar remover um papel no nível do Projeto quando ele foi herdado da Pasta.\n"
                    "✅ CERTO: Conceder o papel **Predefined** exato no menor escopo possível (ex.: `roles/bigquery.dataViewer` no dataset + `roles/bigquery.jobUser` no projeto) e usar **IAM Conditions** para acessos temporários!"
                ),
                "decisionTable": [
                    {"when": "Usuário ainda tem acesso de escrita mesmo após remover o binding no Projeto", "pick": "Inspecionar/remover o binding herdado na Folder ou Organization (ou IAM Deny)", "avoid": "Tentar sobrescrever Allow com política no recurso filho"},
                    {"when": "Atender menor privilégio com menor manutenção administrativa", "pick": "Predefined Roles no nível mais granular (ex.: dataset/bucket)", "avoid": "Basic Roles (Viewer/Editor/Owner)"},
                    {"when": "Operador só pode iniciar/parar VMs e nenhum papel predefinido separa isso", "pick": "Custom Role (compute.instances.start/stop/get)", "avoid": "Compute Instance Admin (permite deletar VMs!)"},
                    {"when": "Liberar acesso a um consultor apenas até sexta-feira às 18h", "pick": "IAM Condition com request.time < timestamp(...)", "avoid": "Lembrete manual no calendário para revogar acesso"},
                ],
                "glossaryEn": [
                    {"en": "Additive Inheritance", "pt": "Herança aditiva do IAM", "tip": "Permissões Allow se somam do topo (Org) até o recurso; filhos nunca revogam Allow do pai."},
                    {"en": "Predefined vs Custom Role", "pt": "Papel predefinido vs customizado", "tip": "Prefira Predefined (Google atualiza); use Custom só se nenhum Predefined for restrito o bastante."},
                    {"en": "IAM Conditions", "pt": "Condições dinâmicas IAM", "tip": "Restringem acesso por data/hora (expiração automática), prefixo de recurso ou tag."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Para rodar queries no BigQuery, `roles/bigquery.dataViewer` sozinho **NÃO basta** — o usuário precisa de `roles/bigquery.jobUser` no projeto para criar o job de consulta (e `dataViewer` no dataset/tabela)! E lembre: Custom Roles **não** suportam permissões no nível de Folder diretamente (são criados no nível de Org ou Project).",
                "rule": "⭐ Regra de Ouro 4.1: IAM Allow soma de cima para baixo (filho não revoga pai) · Ordem de escolha: Predefined → Custom → NUNCA Basic em prod · Acesso com prazo = IAM Conditions!",
            },
            {
                "audioId": "ace_d4_2",
                "tabLabel": "4.2 Service Accounts & Workload Identity",
                "headline": "Zero chaves JSON! Service Accounts dedicadas, Impersonation e Workload Identity Federation",
                "script": (
                    "Se uma alternativa na prova ACE sugerir **'baixar uma chave JSON de Service Account e salvar no código/GitHub/servidor'**, acenda o alerta vermelho — quase sempre é a alternativa ERRADA!\n\n"
                    "Os 4 padrões modernos sem chaves JSON que o Google exige na prova:\n"
                    "1. **Workloads no GCP (GCE / Cloud Run / Cloud Build):** crie uma **Service Account dedicada** com menor privilégio (NUNCA use a *Compute Engine default service account*, pois ela vem com o papel `Editor`!) e anexe-a diretamente ao recurso. Para poder anexar uma SA a um recurso, quem faz o deploy precisa de **`roles/iam.serviceAccountUser`** (`iam.serviceAccounts.actAs`) naquela SA!\n"
                    "2. **GKE Pods → APIs GCP:** ative **Workload Identity Federation for GKE** — mapeia uma *Kubernetes Service Account (KSA)* para uma *Google IAM Service Account (GSA)* via `roles/iam.workloadIdentityUser`, isolando permissões por Pod sem chaves JSON!\n"
                    "3. **CI/CD Externo / Multi-Cloud (GitHub Actions, AWS, Azure, On-Prem):** configure **Workload Identity Federation** (troca tokens OIDC/SAML curtos por credenciais temporárias do GCP — zero segredo estático!).\n"
                    "4. **Humanos executando comandos privilegiados:** use **Service Account Impersonation** — conceda **`roles/iam.serviceAccountTokenCreator`** ao engenheiro na SA alvo e rode `gcloud ... --impersonate-service-account=SA_EMAIL` (gera token curto auditável sem arquivo JSON no notebook!)."
                ),
                "codeLang": "BASH · SA Impersonation & Workload Identity GKE",
                "codeSnippet": (
                    "# 1. Permitir que um engenheiro personifique uma SA (sem baixar chave JSON!)\n"
                    "gcloud iam service-accounts add-iam-policy-binding \\\n"
                    "  db-migrator@acme-prod.iam.gserviceaccount.com \\\n"
                    "  --member='user:ana@acme.com' \\\n"
                    "  --role='roles/iam.serviceAccountTokenCreator'\n\n"
                    "# Executar comando com token temporário personificado\n"
                    "gcloud storage ls gs://acme-prod-backups \\\n"
                    "  --impersonate-service-account=db-migrator@acme-prod.iam.gserviceaccount.com\n\n"
                    "# 2. Vincular Kubernetes SA (KSA) -> Google SA (GSA) no GKE Workload Identity\n"
                    "gcloud iam service-accounts add-iam-policy-binding \\\n"
                    "  app-gsa@acme-prod.iam.gserviceaccount.com \\\n"
                    "  --role='roles/iam.workloadIdentityUser' \\\n"
                    "  --member='serviceAccount:acme-prod.svc.id.goog[prod-ns/app-ksa]'"
                ),
                "realExample": (
                    "❌ ERRADO: Gerar uma chave JSON de Service Account, colar em GitHub Secrets para o CI/CD e deixar VMs usando a Compute Engine Default Service Account (`Editor`).\n"
                    "✅ CERTO: Bloquear criação de chaves via Org Policy (`iam.disableServiceAccountKeyCreation`), usar **Workload Identity Federation** no GitHub Actions/GKE e **Impersonation (`serviceAccountTokenCreator`)** para humanos!"
                ),
                "decisionTable": [
                    {"when": "Engenheiro precisa rodar script gcloud temporário com privilégio de uma SA", "pick": "roles/iam.serviceAccountTokenCreator + --impersonate-service-account", "avoid": "Baixar arquivo JSON da Service Account"},
                    {"when": "GitHub Actions / AWS / Azure precisa fazer deploy no GCP sem chave estática", "pick": "Workload Identity Federation (Pool + OIDC Provider)", "avoid": "Armazenar JSON key em Secrets externos"},
                    {"when": "Pods diferentes no mesmo cluster GKE precisam de permissões GCP diferentes", "pick": "Workload Identity Federation for GKE (KSA → GSA)", "avoid": "Dar todas as permissões na SA do nó GKE"},
                    {"when": "Erro 'PERMISSION_DENIED: iam.serviceAccounts.actAs' ao criar VM/Cloud Run", "pick": "Conceder roles/iam.serviceAccountUser na SA específica de runtime", "avoid": "Conceder Owner ou TokenCreator no projeto inteiro"},
                ],
                "glossaryEn": [
                    {"en": "SA Impersonation", "pt": "Personificação de Service Account", "tip": "Gera tokens temporários via roles/iam.serviceAccountTokenCreator sem baixar chaves JSON."},
                    {"en": "Workload Identity Federation", "pt": "Federação de Identidade de Workloads", "tip": "Autenticação sem chaves para GKE Pods e workloads externos (GitHub/AWS/Azure/on-prem)."},
                    {"en": "serviceAccountUser (actAs)", "pt": "Permissão de anexar uma SA", "tip": "Necessária para criar uma VM/Cloud Run/Job que executará usando aquela Service Account."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Não confunda `roles/iam.serviceAccountUser` com `roles/iam.serviceAccountTokenCreator`! **`serviceAccountUser` (`actAs`)** permite **anexar** a SA a um recurso (VM, Cloud Run, Dataflow). **`serviceAccountTokenCreator`** permite **personificar** a SA gerando tokens OAuth/OIDC temporários (`--impersonate-service-account`)!",
                "rule": "⭐ Regra de Ouro 4.2: ZERO chaves JSON! Humanos = Impersonation (`serviceAccountTokenCreator`) · Externo/GKE = Workload Identity Federation · Anexar SA em VM = `serviceAccountUser`!",
            },
            {
                "audioId": "ace_d4_3",
                "tabLabel": "4.3 Audit Logs & VPC Firewall",
                "headline": "Cloud Audit Logs (Admin vs Data Access) e Regras de VPC Firewall (Prioridade, Desempate & SAs)",
                "script": (
                    "Para fechar a Seção 4 com gabarito, domine as duas últimas armas de segurança da prova:\n\n"
                    "1. **Cloud Audit Logs (quem fez o quê, onde e quando):**\n"
                    "   • **Admin Activity:** grava criação/modificação/exclusão de recursos e mudanças de IAM — **SEMPRE LIGADO, GRATUITO, retenção de 400 dias** e não pode ser desabilitado!\n"
                    "   • **System Event:** ações internas do Google (ex.: live migration de VM) — **SEMPRE LIGADO, GRATUITO, 400 dias**.\n"
                    "   • **Data Access:** grava leituras e escritas de **dados do usuário** (ex.: quem leu um arquivo do Cloud Storage ou inseriu linha) — **DESLIGADO por padrão** (exceto BigQuery!), tem retenção padrão de 30 dias e gera custo de volume!\n"
                    "   • **Policy Denied:** registra bloqueios por políticas de segurança (ex.: VPC Service Controls) — ligado por padrão.\n\n"
                    "2. **VPC Firewall Rules:** são **stateful** (se o tráfego de entrada é permitido, a resposta de saída também é!) e avaliadas por **prioridade numérica de `0` (mais alta) a `65535` (mais baixa)**.\n"
                    "   • Em caso de **empate na mesma prioridade**, **`DENY` SEMPRE vence `ALLOW`!**\n"
                    "   • Toda VPC tem 2 regras implícitas na prioridade `65535`: **Allow all Egress** e **Deny all Ingress**.\n"
                    "   • **Alvos seguros:** prefira **`--target-service-accounts` / `--source-service-accounts`** em vez de **Network Tags**, pois Tags podem ser editadas por qualquer usuário com permissão de editar instâncias, enquanto Service Accounts exigem permissão IAM (`actAs`)!"
                ),
                "codeLang": "BASH · VPC Firewall com Service Accounts & Prioridade",
                "codeSnippet": (
                    "# Permitir PostgreSQL (5432) APENAS das VMs com SA de backend para VMs com SA de banco\n"
                    "gcloud compute firewall-rules create allow-backend-to-db \\\n"
                    "  --network=vpc-prod --direction=INGRESS --action=ALLOW --priority=1000 \\\n"
                    "  --rules=tcp:5432 \\\n"
                    "  --source-service-accounts=backend-sa@acme-prod.iam.gserviceaccount.com \\\n"
                    "  --target-service-accounts=db-sa@acme-prod.iam.gserviceaccount.com\n\n"
                    "# Bloquear explicitamente sub-rede específica com prioridade mais alta (número menor!)\n"
                    "gcloud compute firewall-rules create deny-rogue-cidr \\\n"
                    "  --network=vpc-prod --direction=INGRESS --action=DENY --priority=500 \\\n"
                    "  --rules=all --source-ranges=10.99.0.0/16"
                ),
                "realExample": (
                    "❌ ERRADO: Achar que prioridade 2000 vence prioridade 500 no VPC Firewall, ou tentar investigar 'quem baixou um arquivo do Cloud Storage' sem nunca ter habilitado Data Access Audit Logs.\n"
                    "✅ CERTO: Lembrar que **menor número = maior prioridade** (`500` vence `2000`; empate = `DENY` vence!), habilitar **Data Access Audit Logs** nos serviços sensíveis (ex.: Cloud Storage) e usar **Service Accounts** como origem/alvo de regras de firewall!"
                ),
                "decisionTable": [
                    {"when": "Investigar quem deletou uma VM ou alterou uma regra IAM ontem", "pick": "Admin Activity Audit Logs (sempre ativo, 400d, gratuito)", "avoid": "Habilitar Data Access (não é necessário para ações de controle)"},
                    {"when": "Auditar quem leu/baixou arquivos confidenciais no Cloud Storage", "pick": "Habilitar Data Access Audit Logs para Cloud Storage (DATA_READ)", "avoid": "Achar que já está gravado por padrão (só BigQuery vem ligado)"},
                    {"when": "Duas regras de firewall têm a MESMA prioridade (500): uma ALLOW e uma DENY", "pick": "DENY vence ALLOW automaticamente", "avoid": "Achar que ALLOW vence ou que a mais antiga vence"},
                    {"when": "Impedir que devs com acesso a VMs burlem o firewall trocando labels/tags", "pick": "Firewall baseado em Service Accounts (--source/target-service-accounts)", "avoid": "Network Tags (fáceis de alterar por editores de VM)"},
                ],
                "glossaryEn": [
                    {"en": "Admin Activity vs Data Access", "pt": "Logs de Controle vs Dados", "tip": "Admin Activity = sempre ligado (400d grátis). Data Access = desligado por padrão (exceto BQ)."},
                    {"en": "Stateful VPC Firewall", "pt": "Firewall com estado", "tip": "Prioridade 0..65535 (menor ganha); empate = DENY ganha; 65535 implícito = Allow Egress / Deny Ingress."},
                    {"en": "Service Account Firewall Filter", "pt": "Filtro por identidade de VM", "tip": "Mais seguro que Network Tags porque é governado pelo IAM (actAs)."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Você **NÃO pode** misturar `--source-service-accounts` com `--source-tags` na mesma regra de firewall (nem `--target-service-accounts` com `--target-tags`)! Escolha um método por regra — e em cenários que citam 'impedir spoofing de tags por desenvolvedores', escolha sempre **Service Accounts**!",
                "rule": "⭐ Regra de Ouro 4.3: Admin Activity = sempre ON (400d) · Data Access (GCS) = habilitar manualmente · Firewall = menor número vence, empate = DENY, Service Accounts > Network Tags!",
            },
        ],
    },
}
