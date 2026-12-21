import { CertificationScenarioId } from '../types/quiz';

export interface PlannedScenarioDomain {
  sectionNumber: number;
  title: string;
  weightLabel: string;
  topics: string[];
}

export interface PlannedScenarioIsland {
  islandNumber: number;
  name: string;
  bossName: string;
  focus: string;
}

export interface CertificationScenarioInfo {
  id: CertificationScenarioId;
  code: string;
  title: string;
  shortTitle: string;
  tier: 'Foundational' | 'Associate' | 'Professional';
  status: 'active' | 'under_construction';
  masterTitle: string;
  accentHex: string;
  badgeBgClass: string;
  questionCountLabel: string;
  islandsCount: number;
  tagline: string;
  description: string;
  domains: PlannedScenarioDomain[];
  plannedIslands: PlannedScenarioIsland[];
}

export const CERTIFICATION_SCENARIOS: CertificationScenarioInfo[] = [
  {
    id: 'gail',
    code: 'GAIL',
    title: 'Generative AI Leader',
    shortTitle: 'Generative AI Leader',
    tier: 'Foundational',
    status: 'active',
    masterTitle: 'Mestre GAIL',
    accentHex: '#F59E0B',
    badgeBgClass: 'from-amber-400 to-orange-500',
    questionCountLabel: '88 Questões Oficiais',
    islandsCount: 7,
    tagline: 'Campanha Principal Ativa · Pesos Oficiais (30% · 35% · 20% · 15%)',
    description:
      'Domine fundamentos de IA Generativa, modelos Gemini/Gemma/Imagen/Veo, Vertex AI, Agentes, RAG, NotebookLM e governança SAIF com aulas narradas pelo Mestre Orion.',
    domains: [
      {
        sectionNumber: 1,
        title: 'Conceitos Básicos da IA Generativa',
        weightLabel: '30% da Prova',
        topics: ['ML Supervisionado/Não Supervisionado/Reforço', 'Gemini, Gemma, Imagen e Veo'],
      },
      {
        sectionNumber: 2,
        title: 'Soluções de IA Generativa do Google Cloud',
        weightLabel: '35% da Prova',
        topics: ['Vertex AI, Model Garden, Agent Builder', 'Loop de Raciocínio, Ferramentas e CCaaS'],
      },
      {
        sectionNumber: 3,
        title: 'Técnicas para Melhorar a Resposta do Modelo',
        weightLabel: '20% da Prova',
        topics: ['RAG, Embasamento (Grounding) e NotebookLM', 'Prompts Zero/Few-Shot e Temperatura'],
      },
      {
        sectionNumber: 4,
        title: 'Estratégias de Negócios e IA Responsável',
        weightLabel: '15% da Prova',
        topics: ['SAIF, IA Explicável (XAI) e HITL', 'Estratégia Top-Down e Bottom-Up'],
      },
    ],
    plannedIslands: [],
  },
  {
    id: 'cdl',
    code: 'CDL',
    title: 'Cloud Digital Leader',
    shortTitle: 'Cloud Digital Leader',
    tier: 'Foundational',
    status: 'under_construction',
    masterTitle: 'Mestre CDL',
    accentHex: '#38BDF8',
    badgeBgClass: 'from-sky-400 to-blue-600',
    questionCountLabel: 'Em Construção',
    islandsCount: 6,
    tagline: 'Ambiente Preparado · Aguardando Alimentação do Banco de Questões',
    description:
      'Cenário dedicado à transformação digital com Google Cloud, modernização de infraestrutura, segurança em nuvem, FinOps e inovação com dados.',
    domains: [
      {
        sectionNumber: 1,
        title: 'Transformação Digital com o Google Cloud',
        weightLabel: 'Seção 1 Oficial',
        topics: ['Nuvem pública, híbrida e multicloud', 'TCO, CapEx vs. OpEx e responsabilidade compartilhada'],
      },
      {
        sectionNumber: 2,
        title: 'Inovação com Dados e Google Cloud',
        weightLabel: 'Seção 2 Oficial',
        topics: ['BigQuery, Cloud Storage, Cloud SQL e Spanner', 'Looker, Pub/Sub e pipelines analíticos'],
      },
      {
        sectionNumber: 3,
        title: 'Modernização de Infraestrutura e Aplicativos',
        weightLabel: 'Seção 3 Oficial',
        topics: ['Compute Engine, GKE, Cloud Run e App Engine', 'APIs com Apigee e microsserviços'],
      },
      {
        sectionNumber: 4,
        title: 'Segurança e Operações no Google Cloud',
        weightLabel: 'Seção 4 Oficial',
        topics: ['IAM, Zero Trust, Cloud Armor e KMS', 'Cloud Monitoring, SRE e controle de custos'],
      },
    ],
    plannedIslands: [
      {
        islandNumber: 1,
        name: 'Baía da Transformação Digital',
        bossName: 'Titã Legado On-Premises',
        focus: 'CapEx vs. OpEx, Modelo de Responsabilidade Compartilhada e Nuvem Híbrida',
      },
      {
        islandNumber: 2,
        name: 'Arquipélago dos Dados & BigQuery',
        bossName: 'Leviatã dos Silos de Dados',
        focus: 'Cloud Storage, Cloud SQL, Spanner, Bigtable e BigQuery Serverless',
      },
      {
        islandNumber: 3,
        name: 'Cidadela dos Contêineres & Cloud Run',
        bossName: 'Colosso Monolítico',
        focus: 'VMs, Kubernetes (GKE), Serverless Cloud Run e Gestão de APIs com Apigee',
      },
      {
        islandNumber: 4,
        name: 'Bastião Zero Trust & FinOps',
        bossName: 'Espectro da Sobrecarga de Custos',
        focus: 'IAM, Defesa em Profundidade, SRE e Otimização de Custos na Nuvem',
      },
    ],
  },
  {
    id: 'ace',
    code: 'ACE',
    title: 'Associate Cloud Engineer',
    shortTitle: 'Associate Cloud Engineer',
    tier: 'Associate',
    status: 'under_construction',
    masterTitle: 'Mestre ACE',
    accentHex: '#10B981',
    badgeBgClass: 'from-emerald-400 to-teal-600',
    questionCountLabel: 'Em Construção',
    islandsCount: 5,
    tagline: 'Ambiente Preparado · Aguardando Alimentação do Banco de Questões',
    description:
      'Cenário tático focado em implantação prática de soluções, linha de comando gcloud, GKE, redes VPC, políticas IAM e monitoramento no Google Cloud.',
    domains: [
      {
        sectionNumber: 1,
        title: 'Configuração de Ambiente de Solução em Nuvem',
        weightLabel: 'Domínio 1',
        topics: ['Hierarquia de recursos (Organização, Pastas, Projetos)', 'Faturamento, cotas e Cloud SDK (gcloud)'],
      },
      {
        sectionNumber: 2,
        title: 'Planejamento e Configuração de Soluções',
        weightLabel: 'Domínio 2',
        topics: ['Escolha de computação (GCE, GKE, Cloud Run)', 'Opções de armazenamento e bancos de dados'],
      },
      {
        sectionNumber: 3,
        title: 'Implantação e Implementação de Soluções',
        weightLabel: 'Domínio 3',
        topics: ['Managed Instance Groups, Load Balancers e VPCs', 'Deploy no GKE (kubectl) e Terraform/Cloud Build'],
      },
      {
        sectionNumber: 4,
        title: 'Operação e Configuração de Acesso e Segurança',
        weightLabel: 'Domínios 4 & 5',
        topics: ['Service Accounts, Roles IAM e Audit Logs', 'Cloud Logging, Cloud Monitoring e alertas'],
      },
    ],
    plannedIslands: [
      {
        islandNumber: 1,
        name: 'Forte da Hierarquia & CLI gcloud',
        bossName: 'Guardião dos Projetos e Cotas',
        focus: 'Organização, Pastas, Projetos, Billing Alerts e comandos gcloud',
      },
      {
        islandNumber: 2,
        name: 'Forja de Compute & Kubernetes (GKE)',
        bossName: 'Arconte dos Pods e Clusters',
        focus: 'Instance Templates, MIGs, Autopilot GKE e Cloud Run',
      },
      {
        islandNumber: 3,
        name: 'Labirinto de Redes VPC & Load Balancing',
        bossName: 'Sentinela das Sub-redes e Firewalls',
        focus: 'VPC Peering, Cloud NAT, Cloud DNS e Load Balancers Globais',
      },
      {
        islandNumber: 4,
        name: 'Torre de IAM & Cloud Operations',
        bossName: 'Inquisidor do Menor Privilégio',
        focus: 'Service Accounts, Custom Roles, Cloud Audit Logs e Monitoramento',
      },
    ],
  },
  {
    id: 'pca',
    code: 'PCA',
    title: 'Professional Cloud Architect',
    shortTitle: 'Cloud Architect',
    tier: 'Professional',
    status: 'under_construction',
    masterTitle: 'Mestre PCA',
    accentHex: '#A855F7',
    badgeBgClass: 'from-purple-400 to-indigo-600',
    questionCountLabel: 'Em Construção',
    islandsCount: 6,
    tagline: 'Ambiente Preparado · Aguardando Alimentação do Banco de Questões',
    description:
      'Cenário avançado para arquitetos de nuvem: design de sistemas distribuídos de alta disponibilidade, recuperação de desastres (DR), migrações corporativas e estudos de caso.',
    domains: [
      {
        sectionNumber: 1,
        title: 'Design e Planejamento de Arquitetura de Solução',
        weightLabel: 'Domínio 1',
        topics: ['Requisitos de negócios, KPIs, SLOs/SLIs/SLAs', 'Design multi-região e alta disponibilidade'],
      },
      {
        sectionNumber: 2,
        title: 'Gerenciamento e Provisionamento de Infraestrutura',
        weightLabel: 'Domínio 2',
        topics: ['Redes híbridas (Cloud Interconnect, HA VPN)', 'Infraestrutura como código (Terraform)'],
      },
      {
        sectionNumber: 3,
        title: 'Design para Segurança e Conformidade',
        weightLabel: 'Domínio 3',
        topics: ['VPC Service Controls, Organization Policies', 'Conformidade PCI-DSS, HIPAA e GDPR'],
      },
      {
        sectionNumber: 4,
        title: 'Estudos de Caso Oficiais (EHR, Helicopter Racing, TerramEarth)',
        weightLabel: 'Domínios 4–6',
        topics: ['Estratégias de migração (Lift & Shift vs. Refactor)', 'Otimização de resiliência e performance'],
      },
    ],
    plannedIslands: [
      {
        islandNumber: 1,
        name: 'Santuário da Alta Disponibilidade & DR',
        bossName: 'Soberano do Tempo de Inatividade',
        focus: 'RTO, RPO, Arquiteturas Multi-Região e Failover Automático',
      },
      {
        islandNumber: 2,
        name: 'Ponte Híbrida & Interconnect',
        bossName: 'Colosso de Latência de Rede',
        focus: 'Dedicated Interconnect, HA VPN, Shared VPC e Private Google Access',
      },
      {
        islandNumber: 3,
        name: 'Arena dos Estudos de Caso Corporativos',
        bossName: 'Estrategista dos Casos Oficiais',
        focus: 'Análise arquitetural para cenários de saúde, indústria, jogos e varejo',
      },
    ],
  },
  {
    id: 'pmle',
    code: 'PMLE',
    title: 'Professional Machine Learning Engineer',
    shortTitle: 'ML Engineer',
    tier: 'Professional',
    status: 'under_construction',
    masterTitle: 'Mestre PMLE',
    accentHex: '#EC4899',
    badgeBgClass: 'from-pink-400 to-rose-600',
    questionCountLabel: 'Em Construção',
    islandsCount: 6,
    tagline: 'Ambiente Preparado · Aguardando Alimentação do Banco de Questões',
    description:
      'Cenário de engenharia profunda de Machine Learning: Feature Engineering, treinamento distribuído em TPUs, Vertex AI Pipelines (Kubeflow), monitoramento de drift e MLOps.',
    domains: [
      {
        sectionNumber: 1,
        title: 'Arquitetura de Soluções de ML de Baixo Código a Personalizadas',
        weightLabel: 'Domínio 1',
        topics: ['BigQuery ML, AutoML vs. Custom Training', 'APIs pré-treinadas e modelos de fundação'],
      },
      {
        sectionNumber: 2,
        title: 'Engenharia de Dados e Feature Store',
        weightLabel: 'Domínio 2',
        topics: ['Vertex AI Feature Store, Dataflow e TFRecords', 'Tratamento de dados desbalanceados e data leakage'],
      },
      {
        sectionNumber: 3,
        title: 'Desenvolvimento, Treinamento e Avaliação de Modelos',
        weightLabel: 'Domínio 3',
        topics: ['Treinamento distribuído (GPUs/TPUs), Vertex AI Vizier', 'Métricas ROC-AUC, PR-AUC, F1 e overfitting'],
      },
      {
        sectionNumber: 4,
        title: 'Automação de Pipelines MLOps e Monitoramento',
        weightLabel: 'Domínios 4 & 5',
        topics: ['Vertex AI Pipelines, Model Registry e Endpoints', 'Detecção de Training-Serving Skew e Feature Drift'],
      },
    ],
    plannedIslands: [
      {
        islandNumber: 1,
        name: 'Laboratório de Feature Store & BigQuery ML',
        bossName: 'Quimera do Data Leakage',
        focus: 'Engenharia de atributos, prevenção de vazamento de dados e BigQuery ML',
      },
      {
        islandNumber: 2,
        name: 'Núcleo de Treinamento Distribuído & Vizier',
        bossName: 'Titã do Overfitting',
        focus: 'Otimização de hiperparâmetros, TPUs e estratégias de distribuição',
      },
      {
        islandNumber: 3,
        name: 'Cidadela de Vertex AI Pipelines & Drift',
        bossName: 'Espectro do Training-Serving Skew',
        focus: 'CI/CD para ML, Model Monitoring, Skew e Retreinamento Contínuo',
      },
    ],
  },
  {
    id: 'pde',
    code: 'PDE',
    title: 'Professional Data Engineer',
    shortTitle: 'Data Engineer',
    tier: 'Professional',
    status: 'under_construction',
    masterTitle: 'Mestre PDE',
    accentHex: '#06B6D4',
    badgeBgClass: 'from-cyan-400 to-blue-600',
    questionCountLabel: 'Em Construção',
    islandsCount: 5,
    tagline: 'Ambiente Preparado · Aguardando Alimentação do Banco de Questões',
    description:
      'Cenário de engenharia de dados em escala petabyte: pipelines streaming com Pub/Sub e Dataflow, otimização avançada de BigQuery, Dataproc, Bigtable e Dataplex.',
    domains: [
      {
        sectionNumber: 1,
        title: 'Design de Sistemas de Processamento de Dados',
        weightLabel: 'Domínio 1',
        topics: ['Arquiteturas Batch e Streaming (Pub/Sub + Dataflow)', 'Modelagem dimensional e particionamento no BigQuery'],
      },
      {
        sectionNumber: 2,
        title: 'Ingestão e Processamento de Dados',
        weightLabel: 'Domínio 2',
        topics: ['Apache Beam (janelas, watermarks, triggers)', 'Dataproc (Spark/Hadoop), Cloud Data Fusion e Composer'],
      },
      {
        sectionNumber: 3,
        title: 'Armazenamento e Otimização de Consultas',
        weightLabel: 'Domínio 3',
        topics: ['BigQuery Clustering/Partitioning, Bigtable row keys', 'Cloud Spanner, AlloyDB e Cloud Storage classes'],
      },
      {
        sectionNumber: 4,
        title: 'Segurança, Governança e Confiabilidade de Pipelines',
        weightLabel: 'Domínio 4',
        topics: ['Dataplex, Data Catalog, DLP (Cloud Data Loss Prevention)', 'Row/Column-level security no BigQuery'],
      },
    ],
    plannedIslands: [
      {
        islandNumber: 1,
        name: 'Torrente Streaming (Pub/Sub & Dataflow)',
        bossName: 'Hidra dos Eventos Atrasados',
        focus: 'Apache Beam, Windowing, Watermarks, Triggers e Exactly-Once Processing',
      },
      {
        islandNumber: 2,
        name: 'Templo do BigQuery & Bigtable',
        bossName: 'Colosso de Full Table Scan',
        focus: 'Particionamento, Clustering, Materialized Views e design de Row Key no Bigtable',
      },
      {
        islandNumber: 3,
        name: 'Fortaleza Dataplex & DLP',
        bossName: 'Guardião dos Dados Sensíveis (PII)',
        focus: 'Desidentificação com Cloud DLP, Governança Dataplex e Segurança por Coluna',
      },
    ],
  },
  {
    id: 'pcse',
    code: 'PCSE',
    title: 'Professional Cloud Security Engineer',
    shortTitle: 'Security Engineer',
    tier: 'Professional',
    status: 'under_construction',
    masterTitle: 'Mestre PCSE',
    accentHex: '#14B8A6',
    badgeBgClass: 'from-teal-400 to-emerald-600',
    questionCountLabel: 'Em Construção',
    islandsCount: 5,
    tagline: 'Ambiente Preparado · Aguardando Alimentação do Banco de Questões',
    description:
      'Cenário de segurança cibernética em nuvem: identidade federada, VPC Service Controls, criptografia CMEK/CSEK, Cloud Armor, Security Command Center e resposta a incidentes.',
    domains: [
      {
        sectionNumber: 1,
        title: 'Configuração de Acesso e Identidade (Cloud Identity & IAM)',
        weightLabel: 'Domínio 1',
        topics: ['Workforce/Workload Identity Federation', 'BeyondCorp Zero Trust e IAP (Identity-Aware Proxy)'],
      },
      {
        sectionNumber: 2,
        title: 'Segurança de Perímetro e Rede',
        weightLabel: 'Domínio 2',
        topics: ['VPC Service Controls (perímetros contra exfiltração)', 'Cloud Armor (WAF/DDoS), Packet Mirroring e Cloud IDS'],
      },
      {
        sectionNumber: 3,
        title: 'Proteção de Dados e Criptografia',
        weightLabel: 'Domínio 3',
        topics: ['Cloud KMS (CMEK, CSEK, Cloud EKM e HSM)', 'Secret Manager e Confidential Computing'],
      },
      {
        sectionNumber: 4,
        title: 'Monitoramento, Resposta a Incidentes e Conformidade',
        weightLabel: 'Domínios 4 & 5',
        topics: ['Security Command Center (SCC Premium), Event Threat Detection', 'Binary Authorization e segurança de supply chain'],
      },
    ],
    plannedIslands: [
      {
        islandNumber: 1,
        name: 'Muralha de Identidade & Zero Trust (IAP)',
        bossName: 'Infiltrador de Credenciais',
        focus: 'Workload Identity Federation, BeyondCorp e Identity-Aware Proxy',
      },
      {
        islandNumber: 2,
        name: 'Domo VPC Service Controls & Cloud Armor',
        bossName: 'Espectro da Exfiltração de Dados',
        focus: 'Perímetros de serviço, proteção DDoS/WAF e isolamento de rede',
      },
      {
        islandNumber: 3,
        name: 'Cofre Criptográfico KMS & SCC',
        bossName: 'Arconte das Ameaças Persistentes',
        focus: 'Chaves CMEK/EKM, Confidential VM e detecção no Security Command Center',
      },
    ],
  },
];

export const SCENARIO_BY_ID: Record<CertificationScenarioId, CertificationScenarioInfo> =
  CERTIFICATION_SCENARIOS.reduce((acc, item) => {
    acc[item.id] = item;
    return acc;
  }, {} as Record<CertificationScenarioId, CertificationScenarioInfo>);
