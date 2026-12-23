"""Google Cloud Professional Cloud Security Engineer (PCSE) — 2026 Official 5-Section Exam Guide.

Contains:
  - 5 official 2026 exam sections with exact blueprint weights (24 / 22 / 20 / 20 / 14% = 100%)
  - 5 Age-of-Empires islands (top 3 + bottom 2 on archipelago_gcp_5) + 5 boss roster entries
  - 15 super-didactic Portuguese lessons (3 per island, pcse_d1_1..pcse_d5_3) with:
      * Realistic gcloud / IAM Deny JSON / Org Policy YAML / Cloud Armor CEL / VPC-SC / Binary Auth / Model Armor snippets
      * Errado vs. Certo security engineering examples
      * Color-coded Exam Decision Tables
      * English Exam Keywords Glossary
      * Classic PCSE Exam Traps & Golden Rules
"""

from __future__ import annotations

OFFICIAL_SECTIONS = [
    {
        "sectionNumber": 1,
        "title": "Seção 1 · Configurando Acesso & Identidade",
        "titleEn": "Configuring Access",
        "weightPercent": 24,
        "weightLabel": "24% da prova (MAIOR PESO)",
        "xpMultiplier": 1.35,
        "accentHex": "#14B8A6",
        "categoryIds": ["pcse_acesso"],
        "summary": "Cloud Identity & GCDS, SSO SAML/OIDC, Workforce vs. Workload Identity Federation (zero chaves JSON), IAM Hierarchy, Deny Policies, Principal Access Boundary (PAB), IAM Conditions, PAM (JIT), BeyondCorp Enterprise & IAP.",
        "focus": "Cloud Identity, GCDS, Workforce/Workload Identity Federation, IAM Deny/PAB/Conditions, PAM, IAP e BeyondCorp Enterprise",
    },
    {
        "sectionNumber": 2,
        "title": "Seção 2 · Comunicações Seguras & Perímetros",
        "titleEn": "Securing Communications & Establishing Boundary Protection",
        "weightPercent": 22,
        "weightLabel": "22% da prova (2º MAIOR PESO)",
        "xpMultiplier": 1.30,
        "accentHex": "#38BDF8",
        "categoryIds": ["pcse_rede"],
        "summary": "VPC Service Controls (Dry-Run, Access Context Manager, Ingress/Egress, restricted.googleapis.com), Cloud Armor (WAF OWASP, Adaptive Protection DDoS, Rate Limiting), Cloud NGFW & Cloud IDS, Packet Mirroring, Shared VPC, PSC, Cloud NAT e TLS/mTLS.",
        "focus": "VPC Service Controls, Cloud Armor WAF/DDoS, Cloud NGFW/IDS, Packet Mirroring, Shared VPC, Private Service Connect, Cloud NAT e Certificate Manager",
    },
    {
        "sectionNumber": 3,
        "title": "Seção 3 · Garantindo Proteção de Dados",
        "titleEn": "Ensuring Data Protection",
        "weightPercent": 20,
        "weightLabel": "20% da prova",
        "xpMultiplier": 1.25,
        "accentHex": "#A855F7",
        "categoryIds": ["pcse_dados"],
        "summary": "Hierarquia de criptografia (Google-managed, CMEK, CSEK, Cloud HSM, Cloud EKM), rotação KMS e separação de funções, Secret Manager, Sensitive Data Protection (Cloud DLP: Redaction, FPE, CryptoDeterministic), Confidential Computing, Shielded VMs e Bucket Lock.",
        "focus": "Cloud KMS (CMEK/CSEK/HSM/EKM), Secret Manager, Cloud DLP (Sensitive Data Protection), Confidential VMs/Space, Shielded VMs e Bucket Lock",
    },
    {
        "sectionNumber": 4,
        "title": "Seção 4 · Gerenciando Operações de Segurança",
        "titleEn": "Managing Operations",
        "weightPercent": 20,
        "weightLabel": "20% da prova",
        "xpMultiplier": 1.25,
        "accentHex": "#F59E0B",
        "categoryIds": ["pcse_operacoes"],
        "summary": "Security Command Center (SHA, ETD, CTD, VMT, Web Security Scanner, Attack Path Simulation), Google SecOps (Chronicle SIEM/SOAR), Cloud Audit Logs (Admin/Data/System/Policy Denied) + Log Bucket Lock, Binary Authorization, Artifact Analysis e GKE Security.",
        "focus": "Security Command Center (Enterprise/Premium), Google SecOps (Chronicle SIEM/SOAR), Cloud Audit Logs imutáveis, Binary Authorization, Artifact Analysis e GKE hardening",
    },
    {
        "sectionNumber": 5,
        "title": "Seção 5 · Requisitos de Conformidade & Governança",
        "titleEn": "Supporting Compliance Requirements",
        "weightPercent": 14,
        "weightLabel": "14% da prova",
        "xpMultiplier": 1.15,
        "accentHex": "#FB7185",
        "categoryIds": ["pcse_compliance"],
        "summary": "Organization Policy Service (guardrails preventivos e custom CEL), Assured Workloads (EU/US FedRAMP/HIPAA/Sovereign Controls), Access Transparency & Access Approval, Model Armor & SAIF para GenAI, e mapeamento PCI-DSS / HIPAA / GDPR / LGPD.",
        "focus": "Organization Policy Service, Assured Workloads, Access Transparency & Approval, Model Armor / SAIF e conformidade PCI-DSS / HIPAA / GDPR / LGPD",
    },
]

TERRITORIES = [
    {
        "id": "pcse_acesso",
        "num": 1,
        "name": "Fortaleza de Identidade & Zero Trust",
        "short": "S1 · Acesso (24%)",
        "sectionNumber": 1,
        "col": "#14B8A6",
        "mx": 0.18,
        "my": 0.28,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pcse_fortress",
    },
    {
        "id": "pcse_rede",
        "num": 2,
        "name": "Cidadela de Perímetro & VPC-SC",
        "short": "S2 · Rede & VPC-SC (22%)",
        "sectionNumber": 2,
        "col": "#38BDF8",
        "mx": 0.50,
        "my": 0.28,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pca_citadel",
    },
    {
        "id": "pcse_dados",
        "num": 3,
        "name": "Cofre Criptográfico KMS & DLP",
        "short": "S3 · Dados & KMS (20%)",
        "sectionNumber": 3,
        "col": "#A855F7",
        "mx": 0.82,
        "my": 0.28,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pmle_dados",
    },
    {
        "id": "pcse_operacoes",
        "num": 4,
        "name": "Torre de SCC, SecOps & Supply Chain",
        "short": "S4 · Operações (20%)",
        "sectionNumber": 4,
        "col": "#F59E0B",
        "mx": 0.31,
        "my": 0.71,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_pmle_monitor",
    },
    {
        "id": "pcse_compliance",
        "num": 5,
        "name": "Tribunal de Org Policy & Sovereign",
        "short": "S5 · Compliance (14%)",
        "sectionNumber": 5,
        "col": "#FB7185",
        "mx": 0.67,
        "my": 0.71,
        "cx": 0.18,
        "cy": 0.56,
        "ex": 0.79,
        "ey": 0.56,
        "arenaKey": "arena_etica_seguranca",
    },
]

BOSS_ROSTER = [
    {
        "bossKey": "boss_pcse",
        "terr": "pcse_acesso",
        "name": "Infiltrador de Credenciais",
        "role": "Guardião da Seção 1 · Acesso & IAM (24%)",
        "col": "#14B8A6",
        "sig": "shield",
        "relic": "Selo Zero Trust · WIF, Deny & PAM",
        "move": "Vazamento de Chave JSON Estática",
        "audioId": "pcse_d1_1",
        "audioTitle": "1.1 Cloud Identity, GCDS & Federação",
    },
    {
        "bossKey": "boss_pca",
        "terr": "pcse_rede",
        "name": "Espectro da Exfiltração",
        "role": "Guardião da Seção 2 · Rede & VPC-SC (22%)",
        "col": "#38BDF8",
        "sig": "horn",
        "relic": "Domo VPC-SC & Escudo Cloud Armor",
        "move": "Exfiltração por Bucket Externo",
        "audioId": "pcse_d2_1",
        "audioTitle": "2.1 VPC Service Controls & Perímetros",
    },
    {
        "bossKey": "boss_pmle_d2",
        "terr": "pcse_dados",
        "name": "Quimera da Chave Exposta",
        "role": "Guardiã da Seção 3 · Proteção de Dados (20%)",
        "col": "#A855F7",
        "sig": "lightning",
        "relic": "Cofre CMEK, EKM, DLP & Confidential VM",
        "move": "Segredo Hardcoded & PII Sem Máscara",
        "audioId": "pcse_d3_1",
        "audioTitle": "3.1 Hierarquia KMS: CMEK, CSEK, HSM & EKM",
    },
    {
        "bossKey": "boss_pmle_d6",
        "terr": "pcse_operacoes",
        "name": "Arconte das Ameaças Persistentes",
        "role": "Guardião da Seção 4 · Operações & SCC (20%)",
        "col": "#F59E0B",
        "sig": "bell",
        "relic": "Olho do SCC, SecOps & Binary Auth",
        "move": "Container Não Assinado & Log Violado",
        "audioId": "pcse_d4_1",
        "audioTitle": "4.1 Security Command Center & SecOps",
    },
    {
        "bossKey": "boss_q10",
        "terr": "pcse_compliance",
        "name": "Colosso da Não-Conformidade",
        "role": "Guardião da Seção 5 · Compliance & SAIF (14%)",
        "col": "#FB7185",
        "sig": "fanfare",
        "relic": "Égide Org Policy, Assured Workloads & Model Armor",
        "move": "Deploy Fora da Região & Prompt Injection",
        "audioId": "pcse_d5_1",
        "audioTitle": "5.1 Organization Policy & Guardrails",
    },
]

BRIEFINGS = {
    # =========================================================================
    # SECTION 1: CONFIGURING ACCESS (24% — LARGEST WEIGHT!)
    # =========================================================================
    "pcse_acesso": {
        "sectionBadge": "Seção 1 · 24% da Prova (Maior Peso) · Configurando Acesso & Identidade",
        "hintAudioId": "hint_pcse_acesso",
        "lessons": [
            {
                "audioId": "pcse_d1_1",
                "tabLabel": "1.1 Cloud Identity, GCDS & Federação",
                "headline": "Cloud Identity, GCDS, Workforce vs. Workload Identity Federation — fim definitivo das chaves JSON",
                "script": (
                    "A Seção 1 vale **24% da PCSE** (maior domínio do exame!) e gira em torno de um princípio inegociável: "
                    "**identidade federada de curta duração e ZERO credenciais estáticas**.\n\n"
                    "Domine os 4 pilares de identidade corporativa no Google Cloud:\n"
                    "• **Cloud Identity + GCDS (Google Cloud Directory Sync):** sincroniza usuários e grupos **unidirecionalmente** do Active Directory/LDAP on-premises para o Cloud Identity. "
                    "Atenção: o GCDS **NUNCA sincroniza senhas**! Para autenticar com a senha corporativa existente, combine GCDS com **SSO (SAML 2.0 / OIDC)** apontando para seu IdP (Okta, Entra ID, AD FS) — ou use Password Sync apenas se não houver SSO.\n"
                    "• **Workforce Identity Federation (HUMANOS):** permite que funcionários e terceiros façam login no Google Cloud Console, gcloud e APIs usando diretamente seu IdP externo (SAML/OIDC) **SEM criar contas no Cloud Identity**!\n"
                    "• **Workload Identity Federation — WIF (MÁQUINAS / CARGAS):** permite que workloads em **AWS, Azure, GitHub Actions, GitLab CI, on-premises ou GKE** troquem um token OIDC/AWS STS nativo por um token temporário do Google Cloud via STS — **eliminando 100% as chaves JSON de Service Account**!"
                ),
                "codeLang": "BASH · Workload Identity Federation (GitHub Actions)",
                "codeSnippet": (
                    "gcloud iam workload-identity-pools providers create-oidc \"github-provider\" \\\n"
                    "  --location=\"global\" \\\n"
                    "  --workload-identity-pool=\"ci-pool\" \\\n"
                    "  --issuer-uri=\"https://token.actions.githubusercontent.com\" \\\n"
                    "  --attribute-mapping=\"google.subject=assertion.sub,attribute.repository=assertion.repository\" \\\n"
                    "  --attribute-condition=\"assertion.repository_owner == 'acme-corp'\""
                ),
                "realExample": (
                    "❌ ERRADO: Gerar uma chave JSON de Service Account, salvar em GitHub Secrets ou em uma instância AWS EC2 e prometer rotacioná-la manualmente a cada 90 dias.\n"
                    "✅ CERTO: Configurar Workload Identity Federation com `--attribute-condition` restringindo o repositório/org exata, e conceder `roles/iam.workloadIdentityUser` (ou acesso direto ao principalSet) com tokens de curta duração!"
                ),
                "decisionTable": [
                    {"when": "Sincronizar usuários/grupos do Active Directory mantendo login no IdP corporativo", "pick": "Cloud Identity + GCDS (unidirecional) + SSO SAML/OIDC", "avoid": "Criar contas manuais ou esperar que GCDS sincronize senhas"},
                    {"when": "Autenticar HUMANOS de um IdP externo (Okta/Entra) SEM criar contas no Cloud Identity", "pick": "Workforce Identity Federation", "avoid": "Workload Identity Federation (é para máquinas/apps!)"},
                    {"when": "GitHub Actions, AWS EC2 ou Azure VM acessando GCP sem chave JSON estática", "pick": "Workload Identity Federation (WIF) + attribute-condition", "avoid": "Exportar chave JSON de Service Account e guardar em cofre externo"},
                    {"when": "Usar WIF em provedor OIDC público (ex.: GitHub) com segurança estrita", "pick": "Sempre definir `--attribute-condition` travando org/repo/branch", "avoid": "Confiar no issuer-uri sem filtro de repositório"},
                ],
                "glossaryEn": [
                    {"en": "GCDS (Directory Sync)", "pt": "Sync unidirecional AD → Google", "tip": "Sincroniza usuários/grupos do LDAP/AD; NUNCA sincroniza senhas (use SSO!)."},
                    {"en": "Workforce Identity Federation", "pt": "Federação para HUMANOS", "tip": "Colaboradores acessam GCP via Okta/Entra ID sem provisionar contas Cloud Identity."},
                    {"en": "Workload Identity Federation", "pt": "Federação para WORKLOADS", "tip": "Troca tokens AWS/Azure/OIDC por tokens temporários GCP sem chaves JSON."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: A prova ama confundir **Workforce** (pessoas/humanos acessando Console/CLI via IdP externo sem Cloud Identity) com **Workload** (aplicações, pipelines CI/CD, AWS/Azure/GKE). Leia uma letra extra com lupa: *WorkFORCE = força de trabalho humana; WorkLOAD = carga de trabalho de máquina*!",
                "rule": "⭐ Regra de Ouro 1.1: Humanos sem Cloud Identity = Workforce IF · Máquinas/CI/AWS/Azure sem chave JSON = Workload IF · AD→GCP = GCDS (sem senha) + SSO!",
            },
            {
                "audioId": "pcse_d1_2",
                "tabLabel": "1.2 IAM, Deny, PAB & PAM",
                "headline": "Hierarquia IAM, Deny Policies, Principal Access Boundary (PAB), Conditions e PAM (JIT)",
                "script": (
                    "Na hierarquia de recursos do Google Cloud (**Organization → Folder → Project → Resource**), as políticas de **Allow** são estritamente **aditivas (união)**: uma permissão concedida na Org não pode ser removida por um Allow menor no projeto.\n\n"
                    "Para impor bloqueios irrevogáveis e privilégio mínimo moderno, o PCSE 2026 cobra 4 controles essenciais:\n"
                    "• **IAM Deny Policies:** sempre têm **precedência sobre Allow**! Uma regra Deny anexada na Org ou Folder bloqueia permissões específicas (ex.: `kms.googleapis.com/cryptoKeyVersions.destroy`) mesmo para `Project Owners`, suportando `exceptionPrincipals` (ex.: grupo de SecOps) e `denialCondition` em CEL (ex.: por Resource Tags).\n"
                    "• **Principal Access Boundary (PAB):** define um limite máximo de **quais recursos um principal (usuário/SA/pool) pode acessar** — mesmo que alguém conceda a ele `Owner` em um projeto de produção ou em outra organização externa, o PAB bloqueia o acesso lateral!\n"
                    "• **IAM Conditions:** concedem acesso condicional via CEL (janela de tempo `request.time`, prefixo de objeto GCS, tag de recurso ou tipo de serviço).\n"
                    "• **Privileged Access Manager (PAM):** elimina privilégios permanentes (*standing privileges*) oferecendo elevação **Just-in-Time (JIT)** com justificativa, fluxo de aprovação obrigatória, expiração automática e auditoria completa!"
                ),
                "codeLang": "JSON · IAM Deny Policy (Com Exceção de SecOps)",
                "codeSnippet": (
                    "{\n"
                    "  \"displayName\": \"deny-kms-destroy-except-secops\",\n"
                    "  \"rules\": [{\n"
                    "    \"denyRule\": {\n"
                    "      \"deniedPrincipals\": [\"principalSet://goog/public:all\"],\n"
                    "      \"exceptionPrincipals\": [\"principalSet://goog/group/secops-admins@acme.com\"],\n"
                    "      \"deniedPermissions\": [\"cloudkms.googleapis.com/cryptoKeyVersions.destroy\"],\n"
                    "      \"denialCondition\": {\n"
                    "        \"expression\": \"resource.matchTag('123456789/env', 'prod')\"\n"
                    "      }\n"
                    "    }\n"
                    "  }]\n"
                    "}"
                ),
                "realExample": (
                    "❌ ERRADO: Deixar 20 engenheiros SRE com `roles/owner` permanente em produção para responder a incidentes raros às 3h da manhã.\n"
                    "✅ CERTO: Remover privilégios permanentes e criar um Entitlement no **Privileged Access Manager (PAM)** que concede uma role predefinida específica por 2 horas somente após aprovação de um par — combinado com **IAM Deny** protegendo recursos críticos!"
                ),
                "decisionTable": [
                    {"when": "Impedir até mesmo Project Owners de deletar logs ou destruir chaves KMS", "pick": "IAM Deny Policy na Org/Folder (+ exceptionPrincipals para SecOps)", "avoid": "Confiar apenas em remover roles Allow no projeto"},
                    {"when": "Restringir QUAIS projetos/organizações um contratado ou SA pode tocar (anti-movimento lateral)", "pick": "Principal Access Boundary (PAB)", "avoid": "Apenas VPC Firewall ou IAM Condition isolada"},
                    {"when": "Eliminar privilégios permanentes (standing access) para SREs com aprovação e expiração", "pick": "Privileged Access Manager (PAM) — Just-in-Time", "avoid": "IAM Conditions estáticas ou Basic Role Owner permanente"},
                    {"when": "Liberar acesso a objetos GCS somente com prefixo `finance/` até sexta-feira", "pick": "IAM Conditions (CEL em request.time + resource.name)", "avoid": "Criar dezenas de buckets ou custom roles redundantes"},
                ],
                "glossaryEn": [
                    {"en": "IAM Deny Policy", "pt": "Bloqueio explícito prioritário", "tip": "Sempre vence qualquer Allow herdado; suporta exceptionPrincipals e tags."},
                    {"en": "Principal Access Boundary (PAB)", "pt": "Fronteira de alcance do principal", "tip": "Trava quais recursos uma identidade pode acessar, inclusive contra acesso a orgs externas."},
                    {"en": "Privileged Access Manager (PAM)", "pt": "Acesso privilegiado Just-in-Time", "tip": "Substitui standing privileges por elevação temporária auditada com aprovação."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Não confunda **IAM Deny Policy** com **Principal Access Boundary (PAB)** nem com **Organization Policy**! Deny bloqueia **PERMISSÕES específicas** (o que fazer); PAB restringe **QUAIS RECURSOS/PROJETOS um principal** pode alcançar (onde atuar); Org Policy restringe **CONFIGURAÇÕES de recursos** (ex.: proibir IP externo ou chave de SA)!",
                "rule": "⭐ Regra de Ouro 1.2: Deny vence Allow · PAB trava quais recursos a identidade alcança · PAM zera standing privileges com JIT · Prefira Google Groups + Predefined Roles!",
            },
            {
                "audioId": "pcse_d1_3",
                "tabLabel": "1.3 Service Accounts, IAP & BeyondCorp",
                "headline": "Impersonation de Service Accounts, Identity-Aware Proxy (IAP) e Zero Trust BeyondCorp Enterprise",
                "script": (
                    "Service Accounts comprometidas são o vetor nº 1 de invasão em nuvem. Siga o trio de ouro da PCSE para Service Accounts:\n"
                    "1. **Nunca use a Default Service Account** do Compute Engine/App Engine (ela nasce com `roles/editor` se `iam.automaticIamGrantsForDefaultServiceAccounts` não estiver ativo!) — crie uma **SA dedicada por workload** com privilégio mínimo.\n"
                    "2. **Use Service Account Impersonation** (`roles/iam.serviceAccountTokenCreator` + `--impersonate-service-account`) para que desenvolvedores/Terraform obtenham tokens OAuth2 curtos (1h) em nome da SA **sem baixar chaves JSON**!\n"
                    "3. **Proteja `roles/iam.serviceAccountUser` (`actAs`)**: quem tem `actAs` em uma SA privilegiada pode anexá-la a uma VM e escalar privilégios — conceda `serviceAccountUser` somente no nível da SA específica, nunca no projeto inteiro!\n\n"
                    "Para acesso humano a apps internos e administração de VMs **sem VPN e sem IP público**:\n"
                    "• **Identity-Aware Proxy (IAP):** autentica e autoriza CADA requisição HTTPS (apps no Cloud Run/GKE/Compute) e faz **TCP Forwarding** (SSH/RDP) para VMs sem IP externo liberando apenas o range do Google **`35.235.240.0/20`** no firewall!\n"
                    "• **Chrome Enterprise Premium (antigo BeyondCorp Enterprise):** une IAP + **Endpoint Verification** + **Access Context Manager** para exigir identidade + postura do dispositivo (disco criptografado, SO atualizado, corporativo) + proteção contra DLP/malware no navegador!"
                ),
                "codeLang": "BASH · IAP TCP Tunneling (Zero Bastion / Zero IP Público)",
                "codeSnippet": (
                    "# 1. Liberar APENAS o range oficial do IAP TCP Forwarding no firewall\n"
                    "gcloud compute firewall-rules create allow-ssh-from-iap \\\n"
                    "  --network=prod-vpc --direction=INGRESS --action=ALLOW \\\n"
                    "  --rules=tcp:22 --source-ranges=35.235.240.0/20 --target-tags=iap-ssh\n\n"
                    "# 2. Conectar via túnel IAP + impersonation sem chave JSON nem IP externo\n"
                    "gcloud compute ssh app-vm-01 --zone=us-central1-a --tunnel-through-iap"
                ),
                "realExample": (
                    "❌ ERRADO: Subir uma VM Bastion com IP público exposto na porta 22 para a internet e distribuir chaves privadas SSH estáticas para os engenheiros.\n"
                    "✅ CERTO: Remover todos os IPs públicos das VMs, liberar `35.235.240.0/20` no firewall, atribuir `roles/iap.tunnelResourceAccessor` + **OS Login** e conectar com `--tunnel-through-iap` (100% auditado no IAM!)."
                ),
                "decisionTable": [
                    {"when": "SSH/RDP em VMs privadas sem IP público e sem gerenciar Bastion Host", "pick": "IAP TCP Forwarding (`35.235.240.0/20`) + OS Login", "avoid": "Bastion Host com IP público ou 0.0.0.0/0 na porta 22"},
                    {"when": "Acesso Zero Trust a app web interno considerando postura do notebook (sem VPN)", "pick": "IAP + Chrome Enterprise Premium (BeyondCorp) + Access Context Manager", "avoid": "VPN tradicional confiando apenas em IP da rede"},
                    {"when": "Dev ou pipeline precisa agir temporariamente como uma SA sem chave JSON", "pick": "Service Account Impersonation (`serviceAccountTokenCreator`)", "avoid": "Criar chave JSON de SA e guardar no laptop"},
                    {"when": "Evitar que novas VMs herdem `roles/editor` na Compute Engine Default SA", "pick": "Org Policy `iam.automaticIamGrantsForDefaultServiceAccounts` + SA dedicada", "avoid": "Usar a Default SA e tentar restringir apenas via OAuth Scopes"},
                ],
                "glossaryEn": [
                    {"en": "35.235.240.0/20", "pt": "CIDR oficial IAP TCP Forwarding", "tip": "Memorize este range! É a única origem necessária no firewall para SSH/RDP via IAP."},
                    {"en": "Service Account Impersonation", "pt": "Assunção temporária de SA", "tip": "Usa `roles/iam.serviceAccountTokenCreator` para gerar tokens curtos sem chave JSON."},
                    {"en": "Chrome Enterprise Premium", "pt": "Antigo BeyondCorp Enterprise", "tip": "Zero Trust baseado em identidade + postura do endpoint (Endpoint Verification)."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: `roles/iam.serviceAccountUser` (`iam.serviceAccounts.actAs`) permite **anexar** uma SA a um recurso (VM/Cloud Run/Dataflow), enquanto `roles/iam.serviceAccountTokenCreator` permite **impersonar** (gerar tokens curtos diretamente via API/CLI). Conceder `serviceAccountUser` no nível do projeto deixa o dev anexar a SA mais poderosa do projeto a uma VM!",
                "rule": "⭐ Regra de Ouro 1.3: SSH sem IP público/bastion = IAP (`35.235.240.0/20`) + OS Login · Zero Trust web/device = IAP + BeyondCorp · Sem chave JSON local = SA Impersonation!",
            },
        ],
    },

    # =========================================================================
    # SECTION 2: SECURING COMMUNICATIONS & ESTABLISHING BOUNDARY PROTECTION (22%)
    # =========================================================================
    "pcse_rede": {
        "sectionBadge": "Seção 2 · 22% da Prova (2º Maior Peso) · Comunicações Seguras & Perímetros",
        "hintAudioId": "hint_pcse_rede",
        "lessons": [
            {
                "audioId": "pcse_d2_1",
                "tabLabel": "2.1 VPC Service Controls & Perímetros",
                "headline": "VPC Service Controls: bloqueando exfiltração de APIs gerenciadas, Dry-Run, Ingress/Egress e VIP restrito",
                "script": (
                    "IAM controla **QUEM** pode chamar uma API, mas NÃO impede um funcionário com permissão legítima (ou uma VM comprometida com credencial válida) "
                    "de executar `gsutil cp gs://bucket-empresa/* gs://bucket-pessoal-atacante/`! **VPC Service Controls (VPC-SC)** resolve exatamente isso criando um **perímetro orientado a contexto** ao redor de serviços gerenciados (Cloud Storage, BigQuery, Vertex AI, Secret Manager, KMS).\n\n"
                    "Conceitos de VPC-SC que caem com garantia quase 100% na PCSE:\n"
                    "• **Dry-Run Mode:** SEMPRE implante mudanças de perímetro em **Dry-Run** primeiro! Ele registra violações (`vpcServiceControlsUniqueIdentifier`) nos Policy Denied Audit Logs sem bloquear o tráfego de produção.\n"
                    "• **Access Context Manager (Access Levels):** libera entrada externa autorizada por critérios como IP corporativo, postura do dispositivo (BeyondCorp) ou identidade.\n"
                    "• **Ingress & Egress Rules:** forma moderna e granular de permitir que um projeto/identidade/serviço específico cruze a fronteira do perímetro (prefira **Ingress/Egress Rules** a *Perimeter Bridges*, pois Bridges abrem comunicação bidirecional irrestrita!).\n"
                    "• **Private Google Access + `restricted.googleapis.com` (`199.36.153.4/30`):** obrigatório para acessar APIs protegidas por VPC-SC de forma privada (inclusive via Cloud Interconnect/HA VPN!), pois garante que o tráfego nunca alcance APIs fora do suporte do VPC-SC (diferente de `private.googleapis.com` `199.36.153.8/30`)."
                ),
                "codeLang": "YAML · VPC-SC Egress Rule & Dry-Run CLI",
                "codeSnippet": (
                    "# Egress rule granular: permite exportar SOMENTE para um bucket parceiro\n"
                    "- egressFrom:\n"
                    "    identities: [\"serviceAccount:etl-sa@prod-proj.iam.gserviceaccount.com\"]\n"
                    "  egressTo:\n"
                    "    operations:\n"
                    "      - serviceName: storage.googleapis.com\n"
                    "        methodSelectors: [{ method: \"google.storage.objects.create\" }]\n"
                    "    resources: [\"projects/998877665544\"]\n\n"
                    "# Testar antes de aplicar (Dry-Run):\n"
                    "gcloud access-context-manager perimeters dry-run update prod_perim \\\n"
                    "  --set-egress-policies=egress.yaml"
                ),
                "realExample": (
                    "❌ ERRADO: Ativar um perímetro VPC-SC diretamente em modo Enforced sobre 30 projetos produtivos ou criar um Perimeter Bridge amplo só para liberar uma tabela BigQuery para um parceiro.\n"
                    "✅ CERTO: Começar em **Dry-Run Mode**, revisar violações em Audit Logs, usar **Ingress/Egress Rules** cirúrgicas (por identidade + projeto + método) e apontar DNS `*.googleapis.com` para `restricted.googleapis.com` (`199.36.153.4/30`)!"
                ),
                "decisionTable": [
                    {"when": "Impedir cópia de dados do GCS/BigQuery para um projeto externo mesmo com IAM válido", "pick": "VPC Service Controls Perimeter", "avoid": "Apenas IAM Roles ou VPC Firewall Rules (não inspecionam APIs SaaS)"},
                    {"when": "Validar impacto de VPC-SC em produção sem derrubar pipelines ativos", "pick": "VPC-SC Dry-Run Mode + análise de Policy Denied Logs", "avoid": "Aplicar modo Enforced direto em produção"},
                    {"when": "Permitir que UMA SA específica leia UM dataset de outro perímetro/projeto", "pick": "VPC-SC Ingress / Egress Rule granular", "avoid": "Perimeter Bridge (abre tráfego amplo nos dois sentidos)"},
                    {"when": "Tráfego híbrido on-prem (Interconnect/VPN) acessando APIs sob VPC-SC", "pick": "VIP `restricted.googleapis.com` (`199.36.153.4/30`) + Private DNS", "avoid": "VIP `private.googleapis.com` ou egress pela internet pública"},
                ],
                "glossaryEn": [
                    {"en": "restricted.googleapis.com", "pt": "VIP 199.36.153.4/30 (VPC-SC)", "tip": "Apenas APIs suportadas pelo VPC-SC; reduz superfície de exfiltração via APIs não suportadas."},
                    {"en": "Dry-Run Perimeter", "pt": "Modo simulação VPC-SC", "tip": "Loga violações sem derrubar o tráfego real; essencial antes de enforce."},
                    {"en": "Ingress / Egress Rules", "pt": "Exceções granulares de fronteira", "tip": "Substituem Perimeter Bridges com controle por identidade, recurso e método."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Firewall de VPC (L3/L4) **NÃO** impede uma VM com Private Google Access de copiar dados para o bucket pessoal de um atacante, porque o IP de destino (`googleapis.com`) é o mesmo! Somente **VPC Service Controls** entende o projeto de destino da API e bloqueia a exfiltração!",
                "rule": "⭐ Regra de Ouro 2.1: Anti-exfiltração de APIs = VPC-SC · Testar seguro = Dry-Run · Exceção fina = Ingress/Egress Rule · VIP privado seguro = restricted.googleapis.com (`199.36.153.4/30`)!",
            },
            {
                "audioId": "pcse_d2_2",
                "tabLabel": "2.2 Cloud Armor, NGFW & Cloud IDS",
                "headline": "Defesa em profundidade na borda e na VPC: Cloud Armor WAF/DDoS, Cloud NGFW IPS, Cloud IDS e Packet Mirroring",
                "script": (
                    "O PCSE exige saber **exatamente qual camada de defesa de rede escolher** conforme o ponto de tráfego (borda HTTP externa vs. tráfego interno L3–L7 dentro da VPC):\n\n"
                    "• **Google Cloud Armor (Borda L7/L3-L4):** anexado ao **External Application Load Balancer** (ou Backend Services/Cloud CDN). Protege contra **DDoS** (SYN flood na borda + **Adaptive Protection** com ML contra HTTP floods L7), aplica regras **WAF OWASP** pré-configuradas (`sqli-v33-stable`, `xss-v33-stable`, `rce`, `lfi`), **Rate Limiting** (`throttle` / `rate-based-ban`), Geo-blocking e **Preview Mode** para testar regras antes de bloquear clientes reais!\n"
                    "• **Cloud NGFW (Next-Generation Firewall):** evolução dos VPC Firewalls com **Hierarchical Firewall Policies** (Org/Folder/VPC), **IAM-governed Secure Tags** (mais seguras que Network Tags comuns, pois exigem permissão IAM!) e **Cloud NGFW Enterprise** com **IPS inline** (inspeciona e **BLOQUEIA** ameaças L7 em tempo real via Palo Alto Networks).\n"
                    "• **Cloud IDS (Intrusion Detection System):** serviço gerenciado **out-of-band** (usa **Packet Mirroring** internamente) para **DETECTAR e ALERTAR** malware, spyware e tráfego C2 leste-oeste e norte-sul — **não bloqueia inline**!\n"
                    "• **Packet Mirroring:** clona pacotes L3/L4 brutos (payload completo!) de uma sub-rede/VM para coletores (IDS/forense de terceiros) atrás de um **Internal Passthrough Network Load Balancer**, sem adicionar latência ao fluxo principal."
                ),
                "codeLang": "BASH · Cloud Armor WAF OWASP + Rate-Based Ban (CEL)",
                "codeSnippet": (
                    "# Regra 1: Bloquear SQLi e XSS usando assinaturas OWASP ModSecurity\n"
                    "gcloud compute security-policies rules create 1000 \\\n"
                    "  --security-policy=prod-waf-policy \\\n"
                    "  --expression=\"evaluatePreconfiguredWaf('sqli-v33-stable') || evaluatePreconfiguredWaf('xss-v33-stable')\" \\\n"
                    "  --action=deny-403\n\n"
                    "# Regra 2: Rate-based ban (>100 req/min por IP → banir por 600s)\n"
                    "gcloud compute security-policies rules create 2000 \\\n"
                    "  --security-policy=prod-waf-policy --src-ip-ranges=\"*\" \\\n"
                    "  --action=rate-based-ban --ban-duration-sec=600 \\\n"
                    "  --rate-limit-threshold-count=100 --rate-limit-threshold-interval-sec=60 \\\n"
                    "  --conform-action=allow --exceed-action=deny-429 --enforce-on-key=IP"
                ),
                "realExample": (
                    "❌ ERRADO: Tentar anexar Cloud Armor diretamente a uma VM interna para inspecionar tráfego leste-oeste, ou usar Cloud IDS achando que ele bloqueia pacotes maliciosos inline.\n"
                    "✅ CERTO: **Cloud Armor** na borda (External ALB) para WAF/DDoS, **Cloud NGFW Enterprise** para **IPS inline** (bloqueio L7 na VPC), **Cloud IDS** para **detecção out-of-band** gerenciada, e **Packet Mirroring** quando precisa enviar cópia integral de pacotes a um appliance forense customizado!"
                ),
                "decisionTable": [
                    {"when": "Bloquear SQLi/XSS, Geo-blocking, Rate Limit ou DDoS L7 na borda HTTP(S)", "pick": "Cloud Armor (+ Adaptive Protection para DDoS L7 ML)", "avoid": "VPC Firewall Rules (só enxergam L3/L4 IP/porta)"},
                    {"when": "Bloquear intrusões L7/C2 INLINE no tráfego interno da VPC (IPS)", "pick": "Cloud NGFW Enterprise (IPS inline + Secure Tags)", "avoid": "Cloud IDS (apenas detecta out-of-band, não bloqueia)"},
                    {"when": "Detectar malware/C2 leste-oeste na VPC sem gerenciar appliances e sem risco inline", "pick": "Cloud IDS (gerenciado, out-of-band)", "avoid": "VPC Flow Logs (só metadados de fluxo, sem payload L7)"},
                    {"when": "Enviar cópia integral de pacotes (payload completo) a um IDS/forense de terceiros", "pick": "Packet Mirroring → Internal Passthrough NLB", "avoid": "Cloud Logging / VPC Flow Logs (não capturam payload)"},
                ],
                "glossaryEn": [
                    {"en": "Adaptive Protection", "pt": "Defesa DDoS L7 por ML (Cloud Armor)", "tip": "Aprende baseline de tráfego, detecta floods L7 anômalos e sugere regras automáticas."},
                    {"en": "Cloud IDS vs NGFW Enterprise", "pt": "Detecção out-of-band vs IPS inline", "tip": "IDS = alerta via espelhamento; NGFW Enterprise = inspeciona e bloqueia inline."},
                    {"en": "Secure Tags (IAM-governed)", "pt": "Tags de firewall governadas por IAM", "tip": "Substituem Network Tags clássicas porque evitam que quem cria VM mude a própria tag de firewall."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: **VPC Flow Logs** gravam apenas metadados de conexão (IP origem/destino, porta, bytes — SEM payload!) e funcionam por amostragem; se o cenário exige inspecionar **payload completo** de pacotes para forense/DLP/IDS de terceiros, a resposta SEMPRE é **Packet Mirroring** (ou Cloud IDS se gerenciado)!",
                "rule": "⭐ Regra de Ouro 2.2: Borda WAF/DDoS = Cloud Armor · Bloqueio L7 inline na VPC = Cloud NGFW Enterprise · Detecção gerenciada = Cloud IDS · Payload bruto p/ appliance = Packet Mirroring!",
            },
            {
                "audioId": "pcse_d2_3",
                "tabLabel": "2.3 Shared VPC, PSC, NAT & mTLS",
                "headline": "Segmentação corporativa: Shared VPC, Private Service Connect (PSC), Cloud NAT e TLS/mTLS com Certificate Manager",
                "script": (
                    "Além do perímetro e WAF, a PCSE testa a arquitetura de **isolamento, conectividade privada e criptografia em trânsito** entre equipes, produtores de serviço e internet:\n\n"
                    "• **Shared VPC:** separa claramente a governança de rede (**Host Project** controlado por NetSec Admins — donos de sub-redes, rotas, firewalls e Interconnect) das cargas de trabalho (**Service Projects** controlados por times de aplicação com permissão granular `roles/compute.networkUser` apenas na sua sub-rede!).\n"
                    "• **Private Service Connect (PSC):** padrão-ouro moderno para conectar consumidores a produtores (Google APIs, SaaS ou outras VPCs da própria empresa) usando um IP privado local na VPC do consumidor. **Vantagens sobre VPC Peering:** sem limite de mesh/escala, sem transitividade indesejada, **funciona mesmo com faixas RFC 1918 sobrepostas** e o acesso é estritamente unidirecional (consumidor → produtor)!\n"
                    "• **Cloud NAT & Secure Web Proxy (SWP):** **Cloud NAT** dá saída de internet (patches/APIs) para VMs sem IP externo bloqueando qualquer entrada não solicitada; quando precisa filtrar egress por **FQDN/URL/identidade TLS**, adicione **Secure Web Proxy**!\n"
                    "• **TLS/mTLS & Certificate Manager:** use **SSL Policies (`RESTRICTED` / `MODERN`, TLS 1.2+)** no Load Balancer para proibir cifras fracas; use **Certificate Manager** (wildcard via DNS Authorization) e **`ServerTlsPolicy` + `TrustConfig`** para **mutual TLS (mTLS)** autenticando certificados dos clientes na borda!"
                ),
                "codeLang": "BASH · SSL Policy TLS 1.2+ & Private Service Connect",
                "codeSnippet": (
                    "# 1. Impor TLS 1.2+ com perfil RESTRICTED no Load Balancer\n"
                    "gcloud compute ssl-policies create strict-tls-policy \\\n"
                    "  --profile=RESTRICTED --min-tls-version=1.2\n\n"
                    "# 2. Criar endpoint Private Service Connect (sem peering nem overlap de IP)\n"
                    "gcloud compute forwarding-rules create psc-billing-ep \\\n"
                    "  --region=us-central1 --network=consumer-vpc --subnet=app-subnet \\\n"
                    "  --address=psc-internal-ip \\\n"
                    "  --target-service-attachment=projects/billing-prod/regions/us-central1/serviceAttachments/api-sa"
                ),
                "realExample": (
                    "❌ ERRADO: Usar VPC Network Peering em malha para conectar 50 VPCs de clientes internos com CIDRs `10.0.0.0/16` sobrepostos, ou dar IP público a VMs privadas só para baixar updates do `apt`.\n"
                    "✅ CERTO: Usar **Private Service Connect (PSC)** para expor serviços entre VPCs com IPs sobrepostos e controle unidirecional, e **Cloud NAT** (+ Secure Web Proxy se exigir allowlist de domínios) para egress seguro sem IP público!"
                ),
                "decisionTable": [
                    {"when": "Time central de NetSec controla firewalls/redes e devs só implantam VMs em sub-redes específicas", "pick": "Shared VPC (Host Project + Service Projects)", "avoid": "VPC Peering entre dezenas de projetos gerenciados pelos devs"},
                    {"when": "Conectar 40 VPCs consumidoras (com IPs sobrepostos!) a um serviço privado produtor", "pick": "Private Service Connect (PSC Service Attachment + Endpoint)", "avoid": "VPC Peering (não tolera IP overlap e tem limite de peers)"},
                    {"when": "VMs sem IP externo precisam baixar patches externos sem expor entrada da internet", "pick": "Cloud NAT (ou Secure Web Proxy p/ filtro por domínio FQDN)", "avoid": "Atribuir External IP temporário às VMs"},
                    {"when": "Exigir TLS 1.2+ moderno e validar certificado digital do CLIENTE no Load Balancer", "pick": "SSL Policy (RESTRICTED, TLS 1.2+) + Certificate Manager + mTLS TrustConfig", "avoid": "Confiar no perfil COMPATIBLE padrão sem validação de cliente"},
                ],
                "glossaryEn": [
                    {"en": "Shared VPC", "pt": "Separação NetSec (Host) vs Apps (Service)", "tip": "NetSec controla sub-redes/firewalls no Host Project; devs recebem networkUser por sub-rede."},
                    {"en": "Private Service Connect (PSC)", "pt": "Endpoint privado sem peering", "tip": "Resolve sobreposição de IPs RFC 1918, escala para milhares de consumidores e é unidirecional."},
                    {"en": "Mutual TLS (mTLS)", "pt": "Autenticação TLS bidirecional", "tip": "Valida certificado do cliente no LB via Certificate Manager TrustConfig + ServerTlsPolicy."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: **Cloud NAT** permite egress de internet sem IP público, mas ele **NÃO faz filtragem por domínio/URL (FQDN)**! Se a questão exigir bloquear egress exceto para `*.debian.org` ou `api.stripe.com`, combine ou use **Secure Web Proxy (SWP)** (ou Cloud NGFW com FQDN objects)!",
                "rule": "⭐ Regra de Ouro 2.3: Governança central NetSec = Shared VPC · IPs sobrepostos / SaaS privado = PSC · Egress sem IP público = Cloud NAT · Filtro FQDN = Secure Web Proxy · Cifras fortes/mTLS = SSL Policy + Certificate Manager!",
            },
        ],
    },

    # =========================================================================
    # SECTION 3: ENSURING DATA PROTECTION (20%)
    # =========================================================================
    "pcse_dados": {
        "sectionBadge": "Seção 3 · 20% da Prova · Proteção de Dados, KMS, DLP & Confidential",
        "hintAudioId": "hint_pcse_dados",
        "lessons": [
            {
                "audioId": "pcse_d3_1",
                "tabLabel": "3.1 Hierarquia KMS: CMEK, CSEK, HSM & EKM",
                "headline": "A escada da criptografia em repouso: Google-managed → CMEK → Cloud HSM → Cloud EKM → CSEK",
                "script": (
                    "No Google Cloud, **todo dado em repouso é criptografado por padrão** usando **Envelope Encryption** (chunks encriptados com DEKs — Data Encryption Keys — que por sua vez são envolvidas por KEKs — Key Encryption Keys). O que muda na PCSE é **quem controla a KEK e onde ela vive**:\n\n"
                    "1. **Google-managed (GMEK):** padrão automático, zero operação (AES-256).\n"
                    "2. **CMEK (Customer-Managed Encryption Keys):** a KEK fica no **Cloud KMS** (software); você controla rotação, IAM, revogação e destruição (crypto-shredding!).\n"
                    "3. **Cloud HSM:** CMEK protegido dentro de módulos de hardware certificados **FIPS 140-2 Nível 3** operados pelo Google.\n"
                    "4. **Cloud EKM (External Key Manager):** a chave vive **FORA do Google Cloud** (em KMS parceiro ou HSM on-premises — *Hold Your Own Key*)! Garante soberania total, revogação instantânea externa e suporta **Key Access Justifications** (ver e aprovar o motivo de cada uso da chave!).\n"
                    "5. **CSEK (Customer-Supplied Encryption Keys):** você envia a chave AES-256 bruta no cabeçalho de CADA chamada API (suportado apenas no **Compute Engine** e **Cloud Storage**; o Google nunca armazena a chave — se você perdê-la, os dados são irrecuperáveis!).\n\n"
                    "Regra crítica de **Rotação & Separação de Funções**: rotacionar uma chave CMEK cria uma nova versão primária para **NOVOS dados**; versões antigas permanecem ativas para descriptografar dados antigos (para re-criptografar objetos antigos, é preciso reescrevê-los!). E **SEMPRE coloque o Cloud KMS em um projeto dedicado separado**, garantindo **Separation of Duties** entre Admins de Dados e Admins de Chaves!"
                ),
                "codeLang": "BASH · Cloud HSM CMEK com Rotação Automática + IAM",
                "codeSnippet": (
                    "# Criar chave CMEK protegida por hardware (FIPS 140-2 L3) com rotação a cada 90 dias\n"
                    "gcloud kms keys create pii-bq-key \\\n"
                    "  --keyring=prod-hsm-ring --location=us-central1 \\\n"
                    "  --purpose=encryption --protection-level=hsm \\\n"
                    "  --rotation-period=90d --next-rotation-time=2027-01-01T00:00:00Z\n\n"
                    "# Conceder uso APENAS ao Service Agent do BigQuery (Separação de Funções!)\n"
                    "gcloud kms keys add-iam-policy-binding pii-bq-key \\\n"
                    "  --keyring=prod-hsm-ring --location=us-central1 \\\n"
                    "  --member=\"serviceAccount:bq-123456789@bigquery-encryption.iam.gserviceaccount.com\" \\\n"
                    "  --role=\"roles/cloudkms.cryptoKeyEncrypterDecrypter\""
                ),
                "realExample": (
                    "❌ ERRADO: Criar as chaves KMS dentro do mesmo projeto onde o time de dados tem `roles/owner`, ou desabilitar a versão antiga da chave logo após rotacionar (quebrando a leitura de todos os arquivos existentes!).\n"
                    "✅ CERTO: Isolar o Cloud KMS em um **projeto dedicado de segurança** (`sec-kms-prod`), manter versões anteriores ativas até re-criptografar, e usar **Cloud EKM** se compliance proibir a chave residir dentro do Google Cloud!"
                ),
                "decisionTable": [
                    {"when": "Controle de rotação/revogação de chaves com hardware FIPS 140-2 Nível 3 na nuvem", "pick": "Cloud HSM (CMEK com protection-level=hsm)", "avoid": "CSEK ou software KMS padrão"},
                    {"when": "Regulador exige que a chave NUNCA fique armazenada dentro do Google Cloud (HYOK)", "pick": "Cloud EKM (+ Key Access Justifications)", "avoid": "Cloud HSM (ainda reside na infraestrutura Google)"},
                    {"when": "Passar chave bruta em cada requisição GCS/Compute sem persistir KEK na nuvem", "pick": "CSEK (Customer-Supplied Encryption Keys)", "avoid": "Tentar usar CSEK no BigQuery ou Cloud SQL (não suportado!)"},
                    {"when": "Impedir que Owners do projeto de aplicação destruam ou leiam políticas de chaves KMS", "pick": "Projeto KMS centralizado separado (Separation of Duties)", "avoid": "Manter KeyRing no mesmo projeto dos dados"},
                ],
                "glossaryEn": [
                    {"en": "CMEK vs CSEK", "pt": "Gerenciada no KMS vs Fornecida por chamada", "tip": "CMEK vive no Cloud KMS (amplo suporte); CSEK vai em cada API call (só GCS e Compute)."},
                    {"en": "Cloud EKM (HYOK)", "pt": "External Key Manager", "tip": "Chave fica fora do Google Cloud; suporta Key Access Justifications e soberania máxima."},
                    {"en": "Separation of Duties", "pt": "Separação de funções no KMS", "tip": "Admin de chaves em projeto KMS separado; Admin de dados sem `roles/cloudkms.admin`."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Rotação automática no Cloud KMS **NÃO** re-criptografa dados antigos automaticamente no Cloud Storage ou BigQuery! Se a questão disser que após a rotação os arquivos antigos ficaram ilegíveis, alguém **desabilitou ou destruiu a versão anterior** da chave; se pedir para migrar dados antigos para a versão nova, é preciso reescrever/copiar os objetos (ex.: `gcloud storage objects update --encryption-key`)!",
                "rule": "⭐ Regra de Ouro 3.1: Hardware FIPS 140-2 L3 = Cloud HSM · Chave FORA do GCP = Cloud EKM · Por API call (GCS/CE) = CSEK · KMS sempre em projeto separado · Rotação só vale para novos dados!",
            },
            {
                "audioId": "pcse_d3_2",
                "tabLabel": "3.2 Secret Manager & Cloud DLP (SDP)",
                "headline": "Secret Manager para segredos rotacionados + Sensitive Data Protection (Cloud DLP) para descoberta e desidentificação",
                "script": (
                    "Segredos vazados em código, variáveis de ambiente estáticas ou metadados de VM e PII espalhado em buckets/BigQuery são dois temas favoritos da Seção 3:\n\n"
                    "• **Secret Manager:** cofre centralizado para senhas, API keys e certificados. Recursos obrigatórios para a prova: **versões imutáveis**, **IAM por segredo** (`roles/secretmanager.secretAccessor`), **replicação automática ou regional (`user-managed`)** para residência de dados, **CMEK**, auditoria de acesso e **rotação automática** via notificações no **Pub/Sub** acionando Cloud Run/Functions!\n"
                    "• **Sensitive Data Protection (antigo Cloud DLP):** atua em 3 frentes:\n"
                    "  1. **Discovery / Data Profiling:** escaneia automaticamente toda a organização (BigQuery, Cloud Storage, Cloud SQL, Vertex AI) para mapear onde existe PII sem criar jobs manuais.\n"
                    "  2. **Inspection:** detecta mais de 150 *InfoTypes* nativos (CPF, SSN, cartão de crédito, API keys) + *Custom InfoTypes* (regex/dicionários).\n"
                    "  3. **De-identification (escolha a técnica certa!):**\n"
                    "     - **Redaction / Character Masking:** apaga ou mascara (`***-**-1234`) — irreversível, destrói JOINs.\n"
                    "     - **Format-Preserving Encryption (`cryptoReplaceFfxFpeConfig`):** mantém o **mesmo formato/tamanho** (ex.: 16 dígitos numéricos para legado de cartão!) e é **reversível** com KMS.\n"
                    "     - **CryptoDeterministicConfig:** gera token pseudonimizado **consistente** (preserva JOINs entre tabelas!) e **reversível** via chave KMS.\n"
                    "     - **CryptoHashConfig:** hash HMAC consistente (preserva JOINs), mas **irreversível**."
                ),
                "codeLang": "JSON · Cloud DLP Format-Preserving Encryption (FPE)",
                "codeSnippet": (
                    "{\n"
                    "  \"primitiveTransformation\": {\n"
                    "    \"cryptoReplaceFfxFpeConfig\": {\n"
                    "      \"cryptoKey\": {\n"
                    "        \"kmsWrapped\": {\n"
                    "          \"cryptoKeyName\": \"projects/sec-kms/locations/us/keyRings/dlp/cryptoKeys/pan-fpe\",\n"
                    "          \"wrappedKey\": \"CiQA...base64...\"\n"
                    "        }\n"
                    "      },\n"
                    "      \"commonAlphabet\": \"NUMERIC\"\n"
                    "    }\n"
                    "  }\n"
                    "}"
                ),
                "realExample": (
                    "❌ ERRADO: Passar senhas de banco como texto plano no `--metadata` da VM ou em arquivos `.env` no Cloud Build, e usar `RedactConfig` em colunas de ID que precisam de JOIN analítico.\n"
                    "✅ CERTO: Montar segredos em tempo de execução direto do **Secret Manager** (via SA dedicada + rotação Pub/Sub) e usar **Cloud DLP FPE** (quando o formato/tamanho é rígido) ou **CryptoDeterministicConfig** (para preservar JOINs com reversão auditada)!"
                ),
                "decisionTable": [
                    {"when": "Armazenar senhas/chaves de API com versionamento, auditoria e rotação automática", "pick": "Secret Manager + Pub/Sub rotation + `secretAccessor` na SA", "avoid": "Cloud KMS direto (não armazena segredos!) ou env vars estáticas"},
                    {"when": "Tokenizar cartão de 16 dígitos preservando 16 dígitos numéricos (schema legado) + reversível", "pick": "Cloud DLP `cryptoReplaceFfxFpeConfig` (FPE)", "avoid": "CryptoHashConfig (gera string longa irreversível)"},
                    {"when": "Pseudonimizar paciente/cliente mantendo JOIN entre tabelas + reversão por auditor via KMS", "pick": "Cloud DLP `cryptoDeterministicConfig`", "avoid": "Redaction/Masking (quebra o JOIN e não reverte)"},
                    {"when": "Descobrir automaticamente onde há PII desconhecido em 200 datasets BigQuery/GCS da Org", "pick": "Sensitive Data Protection Data Profiling / Discovery", "avoid": "Escrever scripts regex manuais tabela por tabela"},
                ],
                "glossaryEn": [
                    {"en": "Sensitive Data Protection (SDP)", "pt": "Antigo Cloud DLP", "tip": "Descoberta (Data Profiling), inspeção de InfoTypes e desidentificação em escala."},
                    {"en": "FPE (FFX-FPE)", "pt": "Criptografia preservadora de formato", "tip": "Mantém comprimento e alfabeto (ex.: 16 dígitos) e permite re-identificação via KMS."},
                    {"en": "CryptoDeterministic vs CryptoHash", "pt": "Reversível vs Irreversível", "tip": "Ambos preservam JOINs; Deterministic permite reverter com KMS, Hash não."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: **Cloud KMS** gerencia *chaves de criptografia* (não é um cofre de senhas nem aceita armazenamento de strings de segredo com versionamento/rotação de app); **Secret Manager** é o serviço certo para armazenar senhas, tokens OAuth e certificados (e pode usar CMEK do KMS por baixo dos panos)!",
                "rule": "⭐ Regra de Ouro 3.2: Senhas/API keys = Secret Manager · Descobrir PII na Org = SDP Data Profiling · Preservar formato rígido = FPE · Preservar JOIN + reverter = CryptoDeterministic!",
            },
            {
                "audioId": "pcse_d3_3",
                "tabLabel": "3.3 Confidential Computing, Shielded & Lock",
                "headline": "Criptografia em uso (Confidential VMs & Space), integridade de boot (Shielded VMs) e imutabilidade WORM (Bucket Lock)",
                "script": (
                    "Você já protegeu dados em trânsito (TLS/mTLS) e em repouso (CMEK/HSM/EKM). Falta fechar a tríade com **dados em uso**, **integridade de boot** e **retenção imutável WORM**:\n\n"
                    "• **Confidential Computing (Encryption-in-Use):** criptografa os dados **na memória RAM durante o processamento** usando chaves geradas dentro da CPU (AMD SEV, SEV-SNP ou Intel TDX) — inacessíveis até para o hypervisor ou operadores do Google!\n"
                    "  - **Confidential VMs / Confidential GKE Nodes / Dataproc:** lift-and-shift com 1 flag, sem alterar o código da aplicação.\n"
                    "  - **Confidential Space:** ambiente isolado (**TEE — Trusted Execution Environment**) com **atestação remota** via Workload Identity Federation para **colaboração multiparte**: duas empresas cruzam dados ultrassensíveis num enclave onde o código é verificado por hash e **nenhum dos lados (nem o operador do workload) consegue ler os dados brutos do outro**!\n"
                    "• **Shielded VMs:** defendem contra rootkits e bootkits persistentes via 3 pilares: **Secure Boot** (só carrega bootloader/kernel assinados), **vTPM** (mede a cadeia de boot criptograficamente) e **Integrity Monitoring** (compara o boot atual contra o baseline e alerta violações no Cloud Logging/SCC).\n"
                    "• **Cloud Storage Bucket Lock & Object Retention:** impõem conformidade **WORM** (*Write-Once-Read-Many*, ex.: SEC 17a-4 / FINRA). Uma vez travada (*locked*), a política de retenção **NUNCA pode ser removida nem encurtada** — nem pelo Owner da Organização!"
                ),
                "codeLang": "BASH · Confidential VM + Shielded VM + Bucket Lock WORM",
                "codeSnippet": (
                    "# 1. VM com memória criptografada (AMD SEV-SNP) + proteção total de boot\n"
                    "gcloud compute instances create enclave-risk-vm \\\n"
                    "  --zone=us-central1-a --machine-type=n2d-standard-8 \\\n"
                    "  --confidential-compute-type=SEV_SNP --maintenance-policy=TERMINATE \\\n"
                    "  --shielded-secure-boot --shielded-vtpm --shielded-integrity-monitoring\n\n"
                    "# 2. Imutabilidade WORM de 7 anos no Cloud Storage (irreversível após lock!)\n"
                    "gcloud storage buckets update gs://finra-trades-archive --retention-period=7y\n"
                    "gcloud storage buckets update gs://finra-trades-archive --lock-retention-policy"
                ),
                "realExample": (
                    "❌ ERRADO: Confiar apenas em CMEK achando que protege a memória RAM durante o processamento, ou ativar Retention Policy no Cloud Storage sem travar (`--lock-retention-policy`), deixando um admin malicioso reduzir a retenção para 1 segundo.\n"
                    "✅ CERTO: Usar **Confidential VMs** (ou **Confidential Space** para colaboração multiparte), reforçar boot com **Shielded VMs** (`compute.requireShieldedVm`) e travar o **Bucket Lock** (ou Object Retention Lock) para WORM auditável!"
                ),
                "decisionTable": [
                    {"when": "Criptografar dados EM USO na memória RAM sem reescrever o app", "pick": "Confidential VMs / Confidential GKE Nodes (SEV-SNP / TDX)", "avoid": "CMEK/HSM (criptografam apenas em repouso, não em RAM)"},
                    {"when": "Dois bancos/parceiros analisam dados juntos sem revelar dados brutos um ao outro", "pick": "Confidential Space (TEE atestado + WIF)", "avoid": "BigQuery dataset compartilhado padrão"},
                    {"when": "Bloquear rootkits/bootkits e detectar kernel adulterado no boot da VM", "pick": "Shielded VM (Secure Boot + vTPM + Integrity Monitoring)", "avoid": "Apenas firewall de rede ou antivírus em user-space"},
                    {"when": "Compliance WORM (SEC 17a-4) impedindo deleção por 7 anos até por Org Admins", "pick": "Cloud Storage Bucket Lock (Retention Policy travada) / Object Retention", "avoid": "IAM Deny isolado ou Object Versioning (permite deletar versões)"},
                ],
                "glossaryEn": [
                    {"en": "Confidential Space", "pt": "Enclave multiparte atestado", "tip": "Permite colaboração entre empresas sem expor dados brutos; WIF valida o digest da imagem."},
                    {"en": "Shielded VM (vTPM + Secure Boot)", "pt": "Integridade de boot verificável", "tip": "Secure Boot bloqueia binários não assinados; vTPM + Integrity Monitoring detectam adulterações."},
                    {"en": "Bucket Lock (WORM)", "pt": "Retenção imutável irreversível", "tip": "Após travado, ninguém pode deletar objetos antes do prazo nem encurtar a retenção."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: **Object Versioning** protege contra deleção acidental, mas um administrador ainda pode apagar versões antigas! E **Retention Policy** sem **Lock** pode ser editada ou removida! Para compliance WORM regulatório à prova de administrador, a resposta SEMPRE exige **Bucket Lock** (ou **Object Retention em modo Locked**)!",
                "rule": "⭐ Regra de Ouro 3.3: Em uso (RAM) = Confidential VM · Multiparte cego = Confidential Space · Anti-rootkit de boot = Shielded VM · Imutável WORM = Bucket Lock!",
            },
        ],
    },

    # =========================================================================
    # SECTION 4: MANAGING OPERATIONS (20%)
    # =========================================================================
    "pcse_operacoes": {
        "sectionBadge": "Seção 4 · 20% da Prova · Operações, SCC, SecOps, Audit Logs & Supply Chain",
        "hintAudioId": "hint_pcse_operacoes",
        "lessons": [
            {
                "audioId": "pcse_d4_1",
                "tabLabel": "4.1 Security Command Center & SecOps",
                "headline": "Security Command Center (SHA, ETD, CTD, VMT, Attack Paths) e Google Security Operations (Chronicle SIEM/SOAR)",
                "script": (
                    "Na Seção 4 (20% da prova), você precisa diferenciar cirurgicamente cada detector do **Security Command Center (SCC Premium / Enterprise)** e quando escalar para o **Google Security Operations (antigo Chronicle SIEM & SOAR)**:\n\n"
                    "• **Security Health Analytics (SHA):** detecta **misconfigurations** de postura (CSPM) — buckets públicos, firewall `0.0.0.0/0`, MFA desligado, chaves KMS sem rotação.\n"
                    "• **Event Threat Detection (ETD):** analisa streams de **Cloud Audit Logs, DNS Logs e VPC Flow Logs** em tempo real para detectar ataques ativos — cryptomining via DNS, brute-force SSH, exfiltração de dados, IAM anomalous grant.\n"
                    "• **Container Threat Detection (CTD):** monitora o runtime de nós **GKE** para detectar binários adicionados em execução, scripts maliciosos e **reverse shells** dentro de pods!\n"
                    "• **VM Threat Detection (VMT):** detecção **agentless no nível do hypervisor** (varre a memória da VM de fora!) para flagrar cryptominers e kernel rootkits sem instalar agente no SO!\n"
                    "• **Web Security Scanner:** escaneia apps web em App Engine/GKE/Compute buscando XSS, Flash injection e bibliotecas desatualizadas.\n"
                    "• **Attack Path Simulation & Toxic Combinations:** simula como um invasor encadearia vulnerabilidades + permissões IAM para atingir ativos de alto valor — priorizando o que corrigir primeiro!\n"
                    "• **Google Security Operations (SecOps / Chronicle):** SIEM + SOAR em escala petabyte para correlacionar telemetria **multi-cloud / on-prem** (GCP + AWS + Okta + EDR) com retenção padrão de 12 meses, regras **YARA-L** e **playbooks SOAR** de resposta automatizada!"
                ),
                "codeLang": "YARA-L · Regra de Detecção Multi-Cloud no Google SecOps",
                "codeSnippet": (
                    "rule gcp_sa_key_created_and_used_external_ip {\n"
                    "  meta:\n"
                    "    author = \"SecOps\"\n"
                    "    severity = \"HIGH\"\n"
                    "  events:\n"
                    "    $create.metadata.product_event_type = \"google.iam.admin.v1.CreateServiceAccountKey\"\n"
                    "    $create.principal.user.email_addresses = $actor\n"
                    "    $use.metadata.vendor_name = \"Google Cloud Platform\"\n"
                    "    $use.principal.ip != /^10\\.|^192\\.168\\./\n"
                    "  match:\n"
                    "    $actor over 30m\n"
                    "  condition:\n"
                    "    $create and $use\n"
                    "}"
                ),
                "realExample": (
                    "❌ ERRADO: Instalar agentes de terceiros em 2.000 VMs só para detectar cryptomining em memória, ou tentar usar Security Health Analytics (SHA) para detectar um reverse shell em tempo real no GKE.\n"
                    "✅ CERTO: Usar **VM Threat Detection** (agentless no hypervisor) para VMs, **Container Threat Detection** para runtime GKE, **Event Threat Detection** para ameaças em logs, **Attack Path Simulation** para priorizar riscos encadeados, e **Google SecOps (Chronicle)** para SIEM/SOAR multi-cloud!"
                ),
                "decisionTable": [
                    {"when": "Detectar buckets públicos, MFA desativado ou portas abertas (postura)", "pick": "SCC · Security Health Analytics (SHA)", "avoid": "Event Threat Detection (foca em ameaças ativas em logs)"},
                    {"when": "Detectar cryptomining/rootkit em VMs SEM instalar agente no sistema operacional", "pick": "SCC · VM Threat Detection (hypervisor-level)", "avoid": "Web Security Scanner ou agentes manuais"},
                    {"when": "Detectar binário malicioso adicionado ou reverse shell em pods GKE em execução", "pick": "SCC · Container Threat Detection (CTD)", "avoid": "Artifact Analysis (só escaneia imagens estáticas antes do runtime)"},
                    {"when": "Correlacionar logs GCP + AWS + Okta com regras YARA-L e playbooks automatizados", "pick": "Google Security Operations (Chronicle SIEM + SOAR)", "avoid": "Cloud Monitoring Alerts simples"},
                ],
                "glossaryEn": [
                    {"en": "VM Threat Detection (VMT)", "pt": "Detecção agentless no hypervisor", "tip": "Detecta cryptominers e rootkits na memória da VM sem instalar agente no guest OS."},
                    {"en": "Attack Path Simulation", "pt": "Simulação de caminho de ataque", "tip": "Identifica Toxic Combinations e prioriza exposições reais até ativos críticos."},
                    {"en": "Google SecOps (Chronicle)", "pt": "SIEM + SOAR em escala petabyte", "tip": "Correlação multi-cloud/on-prem com regras YARA-L e resposta automatizada SOAR."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Não confunda **Artifact Analysis** (escaneia CVEs **estaticamente** nas imagens no Artifact Registry) com **Container Threat Detection** (detecta ataques **em tempo de execução / runtime** dentro dos pods GKE, como reverse shell ou binário injetado)!",
                "rule": "⭐ Regra de Ouro 4.1: Postura = SHA · Logs de ataque = ETD · Runtime GKE = CTD · VM agentless = VMT · Prioridade encadeada = Attack Path · SIEM/SOAR multi-cloud = Google SecOps!",
            },
            {
                "audioId": "pcse_d4_2",
                "tabLabel": "4.2 Cloud Audit Logs & Forense Imutável",
                "headline": "Os 4 tipos de Cloud Audit Logs, Aggregated Log Sinks na Org e Log Buckets travados para auditoria forense",
                "script": (
                    "Para investigar incidentes e passar em auditorias, você precisa saber de cor o comportamento padrão dos **4 tipos de Cloud Audit Logs**:\n\n"
                    "1. **Admin Activity:** operações que modificam configuração ou metadados (ex.: `SetIamPolicy`, criar VM/bucket). **SEMPRE ligado, gratuito, retenção 400 dias**, impossível desligar!\n"
                    "2. **System Event:** ações automáticas de infraestrutura do próprio Google (ex.: live migration). **SEMPRE ligado, gratuito, retenção 400 dias**.\n"
                    "3. **Policy Denied:** registra quando um serviço Google bloqueia acesso por violação de **VPC Service Controls**, **IAM Deny** ou política de segurança. **SEMPRE ligado**!\n"
                    "4. **Data Access (`ADMIN_READ`, `DATA_READ`, `DATA_WRITE`):** registra QUEM leu metadados ou leu/gravou dados do usuário (ex.: `storage.objects.get`). **DESLIGADO por padrão** (exceto BigQuery!) devido ao volume/custo — habilite explicitamente na Org/Folder/Project!\n\n"
                    "Arquitetura forense padrão da PCSE: crie um **Organization-level Aggregated Log Sink (`--include-children`)** roteando logs de todos os projetos atuais e futuros para um **projeto de segurança dedicado**, gravando em um **Cloud Logging Bucket com `--locked`** (ou GCS Bucket Lock) para imutabilidade total, e via **Pub/Sub** para o **Google SecOps / SIEM**!"
                ),
                "codeLang": "BASH · Aggregated Org Log Sink + Log Bucket Imutável",
                "codeSnippet": (
                    "# 1. Criar Log Bucket com 7 anos de retenção no projeto central de segurança\n"
                    "gcloud logging buckets create org-audit-immutable \\\n"
                    "  --project=sec-logging-prod --location=us-central1 --retention-days=2555\n"
                    "gcloud logging buckets update org-audit-immutable \\\n"
                    "  --project=sec-logging-prod --location=us-central1 --locked\n\n"
                    "# 2. Criar Aggregated Sink na Org cobrindo TODOS os folders e projetos futuros\n"
                    "gcloud logging sinks create org-central-audit \\\n"
                    "  logging.googleapis.com/projects/sec-logging-prod/locations/us-central1/buckets/org-audit-immutable \\\n"
                    "  --organization=123456789012 --include-children \\\n"
                    "  --log-filter='logName:\"cloudaudit.googleapis.com\"'"
                ),
                "realExample": (
                    "❌ ERRADO: Investigar vazamento de arquivos no Cloud Storage esperando que `storage.objects.get` esteja salvo por padrão, ou deixar logs apenas no bucket `_Default` (30 dias) de cada projeto.\n"
                    "✅ CERTO: Habilitar **Data Access Audit Logs (`DATA_READ`)** para Cloud Storage na Org/Folder e centralizar via **Aggregated Sink (`--include-children`)** em um **Log Bucket travado (`--locked`)** em projeto de segurança isolado!"
                ),
                "decisionTable": [
                    {"when": "Auditar quem leu objetos no Cloud Storage ou segredos no Secret Manager", "pick": "Habilitar Data Access Audit Logs (`DATA_READ`)", "avoid": "Confiar em Admin Activity (só grava mudanças de config/IAM)"},
                    {"when": "Diagnosticar bloqueio de VPC-SC ou IAM Deny em uma chamada de API", "pick": "Consultar Policy Denied Audit Logs", "avoid": "Procurar apenas em System Event Logs"},
                    {"when": "Coletar logs de 300 projetos atuais e futuros sem permitir adulteração por Project Owners", "pick": "Aggregated Log Sink na Org (`--include-children`) → projeto central + Log Bucket `--locked`", "avoid": "Criar sink manual dentro de cada projeto"},
                    {"when": "Enviar logs em tempo real do Cloud Logging para SIEM externo (Splunk/SecOps)", "pick": "Log Sink → Pub/Sub Topic → Dataflow / Conector SIEM", "avoid": "Exportar arquivos JSON manuais do Cloud Storage a cada semana"},
                ],
                "glossaryEn": [
                    {"en": "Data Access Audit Logs", "pt": "Logs de leitura/escrita de dados", "tip": "DESLIGADOS por padrão (exceto BigQuery!); precisam ser ativados explicitamente."},
                    {"en": "Aggregated Sink (--include-children)", "pt": "Roteador centralizado na Org/Folder", "tip": "Captura automaticamente logs de todos os projetos existentes e futuros."},
                    {"en": "Locked Log Bucket", "pt": "Bucket de logs imutável", "tip": "Impede redução da retenção ou exclusão prematura — ideal para forense e compliance."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Duas pegadinhas amadas pela PCSE: (1) **Data Access Audit Logs** estão desligados por padrão na maioria dos serviços, **EXCETO BigQuery** (onde vêm ligados por padrão!); (2) Um Log Sink na Org **SEM `--include-children`** captura apenas logs gerados no nó da própria Org e IGNORA os projetos filhos!",
                "rule": "⭐ Regra de Ouro 4.2: Leitura de dados = ativar Data Access Logs · Bloqueio VPC-SC/Deny = Policy Denied · Forense multi-projeto = Org Sink `--include-children` + Log Bucket `--locked`!",
            },
            {
                "audioId": "pcse_d4_3",
                "tabLabel": "4.3 Binary Authorization & GKE Security",
                "headline": "Segurança de Supply Chain (Artifact Analysis + Binary Authorization) e Hardening de GKE (Autopilot, WIF, Dataplane V2, gVisor)",
                "script": (
                    "Para proteger pipelines CI/CD e clusters Kubernetes em produção, a PCSE combina **segurança da cadeia de suprimentos (SLSA)** com **defesa em profundidade no GKE**:\n\n"
                    "• **Artifact Registry + Artifact Analysis:** armazena imagens privadas e executa **escaneamento contínuo de vulnerabilidades (CVEs)** em pacotes OS e linguagens.\n"
                    "• **Binary Authorization:** guardião de admissão no **GKE** e **Cloud Run** que **BLOQUEIA** o deploy de qualquer imagem que não possua uma **Attestation** assinada criptograficamente (via chave assimétrica no Cloud KMS) comprovando que passou no Cloud Build + scan sem CVEs críticos! "
                    "Suporta **Dry-Run** (testa sem bloquear), **Admission Whitelist Patterns** (para imagens oficiais do sistema) e **Breakglass** (emergência controlada com registro obrigatório em Audit Logs!).\n"
                    "• **GKE Security Hardening (checklist da prova):**\n"
                    "  - **GKE Autopilot:** hardened por padrão (Shielded Nodes, Workload Identity, Dataplane V2, sem acesso root ao nó).\n"
                    "  - **Workload Identity Federation for GKE:** vincula Kubernetes SA (KSA) → Google SA (GSA) com privilégio mínimo — zero JSON keys e proteção contra roubo do metadata server!\n"
                    "  - **Dataplane V2 (eBPF):** enforcement nativo de **Kubernetes NetworkPolicies** + visibilidade de tráfego pod-a-pod.\n"
                    "  - **GKE Sandbox (gVisor):** isolamento de kernel em user-space para rodar código não confiável / multi-tenant!"
                ),
                "codeLang": "YAML · Binary Authorization Policy (Require Attestation)",
                "codeSnippet": (
                    "defaultAdmissionRule:\n"
                    "  evaluationMode: REQUIRE_ATTESTATION\n"
                    "  enforcementMode: ENFORCED_BLOCK_AND_AUDIT_LOG\n"
                    "  requireAttestationsBy:\n"
                    "    - projects/sec-supply-chain/attestors/qa-cve-passed-attestor\n"
                    "admissionWhitelistPatterns:\n"
                    "  - namePattern: gcr.io/google-containers/*\n"
                    "  - namePattern: us-docker.pkg.dev/prod-sec/approved-base/*\n"
                    "globalPolicyEvaluationMode: ENABLE"
                ),
                "realExample": (
                    "❌ ERRADO: Permitir que desenvolvedores façam deploy no GKE puxando imagens `:latest` direto do Docker Hub público sem verificação de CVEs nem assinatura, e usar a Compute Default SA do nó para todos os pods.\n"
                    "✅ CERTO: Exigir imagens por **digest SHA-256** no **Artifact Registry**, escanear com **Artifact Analysis**, assinar via **KMS Attestor** e impor **Binary Authorization**, rodando em **GKE** com **Workload Identity**, **Dataplane V2** e **gVisor** para cargas não confiáveis!"
                ),
                "decisionTable": [
                    {"when": "Impedir deploy no GKE/Cloud Run de containers não testados ou com CVEs críticos", "pick": "Artifact Analysis + Binary Authorization (KMS Attestor + image digest)", "avoid": "Apenas IAM no cluster ou tag `:prod` mutável"},
                    {"when": "Deploy emergencial de hotfix bloqueado pelo Binary Authorization com auditoria", "pick": "Annotation `alpha.image-policy.k8s.io/break-glass: \"true\"`", "avoid": "Desativar Binary Authorization no cluster inteiro"},
                    {"when": "Cada pod GKE acessar apenas seu próprio bucket GCS sem chaves JSON", "pick": "Workload Identity Federation for GKE (KSA → GSA)", "avoid": "Dar acesso amplo à Service Account dos nós (node SA)"},
                    {"when": "Executar código untrusted/multi-tenant no GKE + microsegmentar tráfego entre pods", "pick": "GKE Sandbox (gVisor) + Dataplane V2 (NetworkPolicies)", "avoid": "Containers privilegiados no mesmo kernel sem NetworkPolicy"},
                ],
                "glossaryEn": [
                    {"en": "Binary Authorization", "pt": "Controle criptográfico de admissão", "tip": "Exige Attestations assinadas via KMS e imagens referenciadas por digest SHA-256."},
                    {"en": "Breakglass", "pt": "Exceção de emergência auditada", "tip": "Permite deploy emergencial mesmo falhando na política, gravando alerta no Audit Log."},
                    {"en": "GKE Sandbox (gVisor) + Dataplane V2", "pt": "Isolamento de kernel + eBPF NetworkPolicy", "tip": "gVisor protege o kernel contra código untrusted; Dataplane V2 impõe NetworkPolicies."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: **Binary Authorization** exige que a imagem no manifesto Kubernetes seja referenciada pelo **digest imutável (`@sha256:...`)** e NÃO por tag mutável (`:latest` ou `:v1`) — porque uma tag pode ser sobrescrita por um atacante depois da assinatura!",
                "rule": "⭐ Regra de Ouro 4.3: Supply Chain = Artifact Analysis + Binary Auth (digest SHA-256 + KMS Attestor) · Emergência = Breakglass · GKE pods = Workload Identity + Dataplane V2 + gVisor!",
            },
        ],
    },

    # =========================================================================
    # SECTION 5: SUPPORTING COMPLIANCE REQUIREMENTS (14%)
    # =========================================================================
    "pcse_compliance": {
        "sectionBadge": "Seção 5 · 14% da Prova · Compliance, Org Policy, Assured Workloads & Model Armor",
        "hintAudioId": "hint_pcse_compliance",
        "lessons": [
            {
                "audioId": "pcse_d5_1",
                "tabLabel": "5.1 Organization Policy & Guardrails",
                "headline": "Organization Policy Service: guardrails preventivos globais, Custom CEL Constraints e Dry-Run",
                "script": (
                    "Enquanto o IAM controla **QUEM** pode agir sobre um recurso, o **Organization Policy Service** controla **COMO** os recursos podem ser configurados em toda a hierarquia (Org → Folder → Project) — aplicando-se **inclusive contra `Project Owners`**!\n\n"
                    "Memorize as constraints campeãs de prova na PCSE:\n"
                    "• `constraints/gcp.resourceLocations`: restringe **residência de dados** a regiões/multi-regiões permitidas (ex.: `in:eu-locations` ou `in:southamerica-east1-locations`).\n"
                    "• `constraints/iam.disableServiceAccountKeyCreation`: **proíbe criar novas chaves JSON** de Service Accounts (pilar nº 1 contra credenciais estáticas!).\n"
                    "• `constraints/iam.allowedPolicyMemberDomains` (**Domain Restricted Sharing**): bloqueia adicionar contas externas (`@gmail.com` ou outros domínios) em políticas IAM, permitindo apenas o **Customer ID** do seu Cloud Identity!\n"
                    "• `constraints/compute.requireShieldedVm` e `constraints/compute.vmExternalIpAccess`: obrigam Shielded VMs e bloqueiam IPs públicos em VMs.\n"
                    "• `constraints/storage.uniformBucketLevelAccess`: elimina ACLs legadas e exige controle 100% via IAM.\n"
                    "• **Custom Organization Policies (CEL)** + **Dry-Run Mode:** permitem criar regras sob medida (ex.: exigir versão mínima de TLS ou CMEK em clusters GKE/Dataproc) e **testar o impacto em Dry-Run** antes de bloquear pipelines!"
                ),
                "codeLang": "YAML · Org Policy (Residência EU + Domain Restricted Sharing)",
                "codeSnippet": (
                    "# 1. Impor residência de recursos estritamente na União Europeia\n"
                    "name: organizations/123456789012/policies/gcp.resourceLocations\n"
                    "spec:\n"
                    "  rules:\n"
                    "    - values:\n"
                    "        allowedValues: [\"in:eu-locations\"]\n\n"
                    "# 2. Bloquear compartilhamento IAM com contas fora do Customer ID corporativo\n"
                    "name: organizations/123456789012/policies/iam.allowedPolicyMemberDomains\n"
                    "spec:\n"
                    "  rules:\n"
                    "    - values:\n"
                    "        allowedValues: [\"C01ab2c3d\"]"
                ),
                "realExample": (
                    "❌ ERRADO: Confiar em políticas escritas num wiki pedindo aos desenvolvedores que não criem VMs nos EUA nem concedam IAM a e-mails `@gmail.com`.\n"
                    "✅ CERTO: Aplicar **Organization Policies preventivas** (`gcp.resourceLocations`, `iam.allowedPolicyMemberDomains`, `iam.disableServiceAccountKeyCreation`, `compute.requireShieldedVm`) testando primeiro com **Dry-Run Org Policy**!"
                ),
                "decisionTable": [
                    {"when": "Impedir qualquer projeto de criar recursos fora da Europa ou Brasil", "pick": "Org Policy `constraints/gcp.resourceLocations`", "avoid": "Alertas pós-fato no SCC (detectivo, não preventivo!)"},
                    {"when": "Proibir Project Owners de compartilhar recursos com `@gmail.com` ou domínios externos", "pick": "Org Policy `constraints/iam.allowedPolicyMemberDomains` (Customer ID)", "avoid": "VPC Service Controls ou revisão manual mensal de IAM"},
                    {"when": "Garantir que nenhuma chave JSON de SA seja criada na organização", "pick": "Org Policy `constraints/iam.disableServiceAccountKeyCreation`", "avoid": "Apenas monitorar logs após a criação da chave"},
                    {"when": "Criar guardrail sob medida (ex.: exigir configuração específica em GKE/Cloud SQL) sem quebrar CI/CD", "pick": "Custom Organization Policy (CEL) + Dry-Run Mode", "avoid": "Desativar projetos ou aplicar bloqueio cego"},
                ],
                "glossaryEn": [
                    {"en": "gcp.resourceLocations", "pt": "Constraint de residência de dados", "tip": "Aceita value groups como `in:eu-locations` ou regiões específicas; bloqueia criação fora da lista."},
                    {"en": "iam.allowedPolicyMemberDomains", "pt": "Domain Restricted Sharing", "tip": "Usa o Directory Customer ID (ex.: `C01ab2c3d`) para barrar identidades externas no IAM."},
                    {"en": "Dry-Run Org Policy", "pt": "Simulação preventiva", "tip": "Avalia violações nos Audit Logs antes de ativar a política em modo Enforced."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: Organization Policies são **preventivas para NOVOS recursos/operações** — ativar `compute.requireShieldedVm` ou `iam.disableServiceAccountKeyCreation` **NÃO destrói VMs antigas nem revoga chaves JSON já existentes**! Você precisa combinar a Org Policy preventiva com remediação (ou SCC) dos recursos legados!",
                "rule": "⭐ Regra de Ouro 5.1: Guardrail preventivo acima até de Project Owners = Organization Policy · Residência = `gcp.resourceLocations` · Barrar `@gmail.com` = `iam.allowedPolicyMemberDomains` · Testar antes = Dry-Run!",
            },
            {
                "audioId": "pcse_d5_2",
                "tabLabel": "5.2 Assured Workloads & Access Approval",
                "headline": "Soberania e controle sobre o provedor: Assured Workloads, Access Transparency e Access Approval",
                "script": (
                    "Empresas reguladas (governo, bancos europeus, saúde nos EUA) exigem não apenas segurança contra invasores externos, mas **garantias contratuais e técnicas sobre localização de dados e acesso de engenheiros de suporte do próprio Google**:\n\n"
                    "• **Assured Workloads:** provisiona automaticamente um **Folder** blindado com controles contínuos de compliance para regimes específicos (**EU Regions and Support**, **US FedRAMP High / IL4 / HIPAA / CJIS**, **Canada / Japan / Sovereign Controls by Partners**). Ele impõe automaticamente: (1) residência de dados na jurisdição escolhida, (2) **restrição de pessoal de suporte** por localização/autorização e (3) bloqueio de serviços fora do escopo do regime!\n"
                    "• **Access Transparency (Visibilidade / Detectivo):** grava logs detalhados quase em tempo real **toda vez que um funcionário do Google acessa conteúdo do cliente** (mostrando motivo/número do chamado, recurso acessado e carimbo de data/hora).\n"
                    "• **Access Approval (Controle / Preventivo):** vai um passo além — **IMPEDE** que engenheiros de suporte do Google acessem dados ou configurações do cliente até que um aprovador autorizado da sua empresa **assine criptograficamente a aprovação**!\n"
                    "• **Combo Soberania Máxima:** **Assured Workloads + Cloud EKM (chave externa) + Key Access Justifications + Access Approval**!"
                ),
                "codeLang": "BASH · Criar Folder Compliance no Assured Workloads",
                "codeSnippet": (
                    "gcloud assured workloads create \\\n"
                    "  --organization=123456789012 \\\n"
                    "  --location=europe-west4 \\\n"
                    "  --display-name=\"eu-banking-sovereign\" \\\n"
                    "  --compliance-regime=EU_REGIONS_AND_SUPPORT \\\n"
                    "  --billing-account=billingAccounts/012345-6789AB-CDEF01 \\\n"
                    "  --partner=NONE"
                ),
                "realExample": (
                    "❌ ERRADO: Ativar apenas `gcp.resourceLocations` achando que isso também restringe a nacionalidade/localização da equipe de suporte do Google, ou habilitar só Access Transparency quando o auditor exige bloqueio prévio de acesso administrativo.\n"
                    "✅ CERTO: Usar **Assured Workloads** (`EU_REGIONS_AND_SUPPORT` / `FEDRAMP_HIGH` / `Sovereign Controls`) para residência + restrição de suporte, **Access Transparency** para auditoria e **Access Approval** para exigir aprovação criptográfica prévia!"
                ),
                "decisionTable": [
                    {"when": "Garantir residência EU/US + suporte restrito por jurisdição + serviços elegíveis (FedRAMP/EU)", "pick": "Assured Workloads (Folder com compliance regime)", "avoid": "Apenas `gcp.resourceLocations` (não restringe equipe de suporte!)"},
                    {"when": "Auditar/registrar quando o suporte Google acessa dados do cliente e por quê", "pick": "Access Transparency", "avoid": "Cloud Audit Logs Data Access (só audita usuários da sua empresa)"},
                    {"when": "BLOQUEAR acesso do suporte Google até aprovação criptográfica explícita do cliente", "pick": "Access Approval (+ Access Transparency)", "avoid": "Apenas Access Transparency (só registra, não bloqueia!)"},
                    {"when": "Soberania máxima exigindo revogação externa de chaves + justificativa por chamada", "pick": "Assured Workloads + Cloud EKM + Key Access Justifications", "avoid": "Google-managed encryption keys padrão"},
                ],
                "glossaryEn": [
                    {"en": "Assured Workloads", "pt": "Folders prontos de soberania/compliance", "tip": "Combina residência de dados + restrição de pessoal de suporte + guardrails do regime."},
                    {"en": "Access Transparency", "pt": "Logs de acesso da equipe Google", "tip": "Detectivo: informa quem no Google acessou, quando e qual ticket justificou."},
                    {"en": "Access Approval", "pt": "Aprovação prévia para acesso Google", "tip": "Preventivo: bloqueia suporte Google até o cliente aprovar criptograficamente."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: A diferença entre **Access Transparency** e **Access Approval** cai quase sempre! *Transparency = enxergar/logar* (detectivo); *Approval = bloquear até você clicar em Aprovar* (preventivo). E lembre: **Data Access Audit Logs** registram acessos dos *seus* usuários/apps, NÃO do pessoal de suporte do Google!",
                "rule": "⭐ Regra de Ouro 5.2: Residência + restrição de pessoal de suporte = Assured Workloads · Ver acesso do Google = Access Transparency · Bloquear até aprovar = Access Approval!",
            },
            {
                "audioId": "pcse_d5_3",
                "tabLabel": "5.3 Model Armor, SAIF & PCI / HIPAA / LGPD",
                "headline": "Segurança de IA Generativa (Model Armor + SAIF) e mapeamento arquitetural para PCI-DSS, HIPAA e GDPR/LGPD",
                "script": (
                    "O blueprint 2026 da PCSE incorpora **Segurança de IA Generativa (SAIF + Model Armor)** junto com o mapeamento prático dos grandes frameworks regulatórios:\n\n"
                    "• **SAIF (Secure AI Framework) & Model Armor:** o SAIF é o framework conceitual do Google para proteger o ciclo de vida de IA (expandir controles de segurança tradicionais, adaptar detecção, automatizar defesas e harmonizar riscos). Na prática, o **Model Armor** atua como firewall inline de prompts e respostas de LLMs/Agentes — bloqueando **Prompt Injection**, **Jailbreaks**, **URLs maliciosas**, conteúdo nocivo e **vazamento de PII** (integrado ao Sensitive Data Protection) sem precisar alterar os pesos do modelo!\n"
                    "• **PCI-DSS (Cartões de Pagamento):** minimizar o escopo do **CDE (Cardholder Data Environment)** isolando projetos CDE em Shared VPC/VPC-SC dedicado, aplicar **Cloud Armor WAF**, **Cloud DLP FPE/tokenização** antes de sair do CDE, **CMEK/HSM** e **Audit Logs imutáveis**.\n"
                    "• **HIPAA (Saúde / ePHI):** passo obrigatório #1 é assinar o **BAA (Business Associate Agreement)** com o Google Cloud + usar **exclusivamente produtos cobertos pelo BAA** + CMEK + Data Access Logs + Access Transparency/Approval!\n"
                    "• **GDPR / LGPD (Privacidade):** residência (`gcp.resourceLocations`), descoberta de dados pessoais (**SDP Data Profiling**), minimização/pseudonimização (DLP) e **Direito ao Esquecimento (*Right to Erasure*)** em backups imutáveis via **Crypto-shredding** (chaves CMEK por titular destruídas no Cloud KMS)!"
                ),
                "codeLang": "BASH · Criar Template Model Armor (Prompt Injection + PII)",
                "codeSnippet": (
                    "gcloud model-armor templates create prod-genai-guard \\\n"
                    "  --location=us-central1 \\\n"
                    "  --pi-and-jailbreak-filter-settings-enforcement=enabled \\\n"
                    "  --pi-and-jailbreak-filter-settings-confidence-level=medium-and-above \\\n"
                    "  --malicious-uri-filter-settings-enforcement=enabled \\\n"
                    "  --basic-config-filter-enforcement=enabled"
                ),
                "realExample": (
                    "❌ ERRADO: Colocar dados médicos (ePHI) no Google Cloud sem assinar o BAA achando que 'a nuvem já é certificada HIPAA', ou tentar bloquear Prompt Injection apenas escrevendo 'ignore ataques' no system prompt do LLM.\n"
                    "✅ CERTO: Assinar o **BAA** e restringir a serviços cobertos (HIPAA), isolar o CDE com **VPC-SC + DLP FPE** (PCI-DSS), usar **Crypto-shredding** para backups sob GDPR/LGPD e proteger prompts/respostas de agentes Gemini com **Model Armor**!"
                ),
                "decisionTable": [
                    {"when": "Bloquear Prompt Injection, Jailbreak e vazamento de PII em prompts/respostas Gemini", "pick": "Model Armor (+ Sensitive Data Protection)", "avoid": "Apenas Cloud Armor WAF (não entende semântica de jailbreak)"},
                    {"when": "Migrar dados médicos ePHI sob HIPAA para o Google Cloud", "pick": "Assinar BAA + usar somente serviços cobertos por BAA + CMEK + Audit Logs", "avoid": "Usar qualquer serviço beta sem BAA assinado"},
                    {"when": "Reduzir escopo de auditoria PCI-DSS e proteger números de cartão (PAN)", "pick": "Isolar CDE (VPC-SC/Shared VPC) + tokenizar/FPE com Cloud DLP + Cloud Armor WAF", "avoid": "Misturar workloads de marketing e pagamento no mesmo projeto"},
                    {"when": "Cumprir Direito ao Esquecimento (GDPR/LGPD) mesmo em backups/arquivos imutáveis", "pick": "Crypto-shredding (CMEK por titular/tenant + destruir versão da chave KMS)", "avoid": "Tentar editar arquivos dentro de backups WORM"},
                ],
                "glossaryEn": [
                    {"en": "Model Armor", "pt": "Firewall inline para LLMs/GenAI", "tip": "Filtra Prompt Injection, Jailbreak, URLs maliciosas e PII (via SDP) em prompts e saídas."},
                    {"en": "BAA (Business Associate Agreement)", "pt": "Contrato obrigatório HIPAA", "tip": "Obrigatório assinar antes de processar ePHI; só serviços cobertos entram no escopo."},
                    {"en": "Crypto-shredding", "pt": "Apagamento criptográfico (GDPR/LGPD)", "tip": "Destrói a chave CMEK específica do usuário para tornar irrecuperáveis até backups antigos."},
                ],
                "examTrap": "🚨 PEGADINHA CLÁSSICA: **Cloud Armor** protege contra ataques HTTP/web clássicos (SQLi, XSS, DDoS L7) no Load Balancer, mas **NÃO** detecta *Prompt Injection* nem *Jailbreak* semântico em chamadas de IA Generativa — para isso existe o **Model Armor**!",
                "rule": "⭐ Regra de Ouro 5.3: Prompt Injection/PII em GenAI = Model Armor + SAIF · HIPAA = BAA + serviços cobertos · PCI-DSS = isolar CDE + VPC-SC + DLP FPE · GDPR/LGPD em backup = Crypto-shredding!",
            },
        ],
    },
}
