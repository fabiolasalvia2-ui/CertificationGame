# Referência Oficial 2026 — Google Cloud Certified: Generative AI Leader (GAIL)

> **Última verificação:** Dezembro de 2026  
> **Uso:** Este arquivo é a fonte de referência editável usada pelo auditor `scripts/audit_and_update_exam.py`. Sempre que o Google atualizar o Guia do Exame ou renomear produtos, atualize este documento (ou passe `--guide novo_guia.pdf`) e rode `python3 scripts/audit_and_update_exam.py audit`.

---

## 1. Formato Oficial da Prova (Dezembro/2026)

- **Duração:** 90 minutos
- **Questões:** 50–60 questões de múltipla escolha (algumas exigem 2 respostas)
- **Idiomas:** Português, Inglês, Espanhol e Japonês
- **Público-alvo:** Líderes de negócios, gestores, consultores, PMs e profissionais não técnicos (sem cobrança de código ou configuração de infraestrutura; foco em decisão estratégica e escolha do serviço certo do Google Cloud)
- **Validade:** 3 anos (renovação via exame ou Google Skills)

---

## 2. As 4 Seções Oficiais e Pesos

| Seção | Título Oficial | Peso | Tópicos Essenciais (2026) |
|---|---|---|---|
| **Seção 1** | **Fundamentos de IA Generativa** | **~30%** | IA vs ML vs Deep Learning vs Gen AI; Aprendizado Supervisionado, Não Supervisionado e por Reforço; Ciclo de vida de ML (ingestão/preparação → treinamento → implantação → gerenciamento); Qualidade de dados (estruturados vs não estruturados); Modelos de fundação, LLMs, multimodalidade, difusão; **As 5 camadas da IA Generativa** (Infraestrutura → Modelos → Plataformas → Agentes → Aplicativos); Família Google: **Gemini**, **Gemma** (pesos abertos), **Imagen** (texto→imagem por difusão), **Veo** (vídeo), **Gemini Nano** + **LiteRT** (IA na borda / edge). |
| **Seção 2** | **Ofertas de IA Generativa do Google Cloud** | **~35%** | **Maior peso da prova** e onde se concentram as mudanças de nomenclatura 2025–2026! Forças do Google Cloud (abordagem aberta, AI-first, segurança); **Gemini app** + **Gemini Advanced** + **Gems**; **Gemini for Google Workspace**; **Gemini Notebook** *(antigo NotebookLM)*; **Gemini Enterprise** *(antigo Agentspace)* — hub corporativo para funcionários (busca multimodal, chat fundamentado, agentes customizados, API Gemini Notebook); **Gemini Enterprise Agent Platform** ou **Agent Platform** *(antigo Vertex AI)* — plataforma unificada para times técnicos (Model Garden, **Agent Search**, **Agent Platform AutoML**, **Agent Platform Feature Store**, **Model Monitoring on Agent Platform**, **Agent Studio** vs **Google AI Studio** para prototipagem gratuita, RAG Engine); **Customer Engagement Suite** (Conversational Agents, Agent Assist, Conversational Insights sobre CCaaS); APIs pré-treinadas (Document AI, Vision, Translation, Speech-to-Text, Text-to-Speech, Natural Language); **Infraestrutura otimizada para IA** (**AI Hypercomputer**, TPUs, GPUs, **LiteRT** + **Gemini Nano** na borda); Anatomia de Agentes (Modelo + Loop de Raciocínio + Ferramentas: extensões, funções, armazenamentos de dados). |
| **Seção 3** | **Técnicas para Melhorar a Saída dos Modelos** | **~20%** | Limitações de modelos de fundação (alucinações, limite/corte de conhecimento, viés, falta de transparência); Engenharia de prompt (Zero-Shot, Few-Shot, personas/role prompting, Prompt Chaining, Chain-of-Thought, ReAct, reutilização de prompts, Informações Salvas no Gemini); **Embasamento (Grounding)** (Google Search, dados corporativos, fontes carregadas) e **RAG** (dados atualizados sem retreinar o modelo); Fine-tuning (quando ensinar estilo/formato específico ou tarefa de nicho vs RAG para conhecimento novo); Parâmetros de amostragem (**Temperatura**, **Top-K**, **Top-P**, limite de tokens); **Human-in-the-Loop (HITL)** e monitoramento contínuo. |
| **Seção 4** | **Estratégias de Negócio para uma Solução Bem-Sucedida** | **~15%** | Estratégia Top-Down (visão executiva) + Bottom-Up (experimentação das equipes); Decisão Comprar vs Configurar vs Construir (Buy / Configure / Build); Priorização de casos de uso (valor × viabilidade), matriz criativa, medição de ROI/KPIs/baselines e FinOps (custo × desempenho × latência); **IA Segura:** **SAIF (Secure AI Framework)**, **Model Armor** (proteção contra prompt injection, conteúdo tóxico e vazamento em tempo real), **IAM**, **Security Command Center**, prevenção contra envenenamento de dados e exfiltração; **Privacidade:** **Anonimização** (irreversível) vs **Pseudonimização** (reversível com chave); **IA Responsável:** Princípios de IA do Google, mitigação de vieses/equidade, **IA Explicável (XAI)**, governança e responsabilidade ao longo de todo o ciclo de vida. |

---

## 3. Tabela Oficial de Renomeações de Produtos Google Cloud (2025–2026)

> **Regra de ouro para questões da prova em 2026:** Como o Google renomeou quase toda a pilha corporativa entre outubro/2025 e julho/2026, o guia oficial atual usa os **nomes novos**, mas bancos antigos ainda citam os nomes legados. Para máxima preparação do aluno, as questões e explicações devem adotar o **nome oficial 2026** e, sempre que útil na explicação ou entre parênteses, citar o nome anterior para que o candidato reconheça ambos na prova!

| Nome Antigo / Legado | Nome Oficial 2026 | Data da Mudança | Papel na Prova |
|---|---|---|---|
| **Agentspace** | **Gemini Enterprise** | Out/2025 | Hub corporativo voltado a funcionários (busca multimodal em dados internos, chat, agentes no-code, API Gemini Notebook). |
| **Vertex AI** | **Gemini Enterprise Agent Platform** *(ou **Agent Platform**)* | Abr/2026 (Next '26) | Plataforma unificada de ML e agentes para equipes técnicas (treino, ajuste, deploy, MLOps, governança de agentes). |
| **Vertex AI Studio** | **Agent Studio** | Abr/2026 | Ambiente de produção para construir e implantar apps/agentes de IA em escala (contraste: **Google AI Studio** = prototipagem rápida gratuita). |
| **Vertex AI Search** | **Agent Search** | Abr/2026 | Busca corporativa e RAG gerenciado sobre dados da empresa. |
| **Vertex AI AutoML** | **Agent Platform AutoML** | Abr/2026 | Treinamento automatizado de modelos customizados sem exigir engenharia de ML profunda. |
| **Vertex AI Feature Store** | **Agent Platform Feature Store** | Abr/2026 | Repositório centralizado de features de ML para modelos. |
| **Vertex AI Model Monitoring** | **Model Monitoring on Agent Platform** | Abr/2026 | Monitoramento contínuo de drift/desvio de precisão de modelos em produção. |
| **NotebookLM** | **Gemini Notebook** | Jul/2026 | Assistente de pesquisa e síntese fundamentado estritamente nos documentos/PDFs carregados pelo usuário, com citações rastreáveis e resumos em áudio. |
| **Dialogflow CX / Contact Center AI** | **Customer Engagement Suite** *(Conversational Agents, Agent Assist, Conversational Insights)* | 2025–2026 | Suíte completa de atendimento ao cliente construída sobre Google Cloud CCaaS. |
| **PaLM / PaLM 2 / Bard / Duet AI** | **Gemini** / **Gemini for Google Workspace** / **Gemini for Google Cloud** | 2024–2025 | Nomes legados obsoletos; não devem aparecer como resposta atual ou recomendação ativa (exceto se usados explicitamente como distrator histórico bem sinalizado). |
| **Gemini Code Assist** *(vendido separado)* | **Google Antigravity** *(integrado ao Gemini Enterprise)* | Ago–Out/2026 | Ferramenta agent-first de engenharia de software; Code Assist deixou de ser vendido a novos clientes em Out/2026. |

---

## 4. Critérios de Auditoria

1. **Severidade `high` (Obrigatório revisar antes da prova):**
   - Questão cujo gabarito, enunciado ou explicação depende de nome obsoleto (`Vertex AI`, `NotebookLM`, `Agentspace`, `PaLM`, `Duet AI`, `Dialogflow`) sem mencionar o nome oficial 2026 (`Gemini Enterprise Agent Platform`, `Gemini Notebook`, `Gemini Enterprise`, `Customer Engagement Suite`).
   - Imprecisão técnica, gabarito duvidoso ou contradição com o Guia Oficial 2026.
2. **Severidade `medium` (Recomendado atualizar):**
   - Questão correta conceitualmente, mas que menciona `Vertex AI` ou `NotebookLM` apenas em distratores ou na explicação pedagógica — vale atualizar para incluir o nome 2026 + referência ao nome antigo entre parênteses.
   - Falta de menção a um conceito complementar importante (ex.: `Model Armor` em questões de prompt injection, `Agent Search` em RAG corporativo).
3. **Severidade `low` (Polimento opcional):**
   - Pequenas melhorias de clareza, tradução PT-BR mais natural ou distrator (`why`) que pode ficar ainda mais didático.
4. **Regra de Preservação:**
   - **NUNCA** altere o `id` de uma questão existente nem mude o conceito principal sem necessidade.
   - Mantenha sempre o idioma **Português do Brasil (PT-BR)** claro, executivo e didático.
   - Nas aulas do **Mestre Orion** (`briefings`), só proponha edição de `script` quando houver termo realmente desatualizado no roteiro falado (ex.: `Vertex AI` ou `NotebookLM`), pois cada `script` alterado exige regravação incremental daquele MP3 específico!
