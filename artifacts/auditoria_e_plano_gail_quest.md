# Auditoria Técnica & Proposta de Evolução — GAIL Quest

Análise realizada sob a ótica de **Engenharia e Design de Jogos Sênior**, com base na inspeção completa do código-fonte em [`academia-ia-generativa`](file:///home/antigravity/academia-ia-generativa), dos 88 desafios oficiais e da arquitetura cliente-servidor.

> [!NOTE]
> **Ponto forte do protótipo:** o banco de **88 questões** está íntegro (zero IDs duplicados, zero categorias inválidas, todas as alternativas incorretas possuem `wrongReason` preenchido), os **23 assets visuais** e **14 briefings narrados pelo Mestre Orion** estão completos e o build TypeScript/Vite compila sem erros. A base pedagógica já é muito rica — agora o salto é transformar isso em um **jogo memorável e pronto para uso real em equipe**.

---

## 1. Bugs Reais Encontrados no Código (Prioridade Alta)

| # | Severidade | Bug encontrado | Onde está | Impacto real no jogador |
|---|---|---|---|---|
| 1 | **Crítico** | **Animações de combate e banners são apagados em <16ms** | [`GameView.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/GameView.tsx#L112-L129) e [`handleConfirm`](file:///home/antigravity/academia-ia-generativa/src/components/GameView.tsx#L224-L271) | Ao confirmar a resposta, `handleConfirm` dispara `fxPhase` (`hero_strike` / `boss_counter` / `shield_parry`) e `combatBanner`, mas chama `onSubmitAnswer` na mesma hora. Isso atualiza a prop `answers`, o que aciona o `useEffect([questionId, currentIndex, answers])` no frame seguinte e reseta `fxPhase` para `'idle'` e `combatBanner` para `null`. O jogador **nunca vê** o laser, o bloqueio do escudo, o contra-ataque, o screen-shake ou o texto flutuante `-100 HP!` / `-1 ♥`. |
| 2 | **Crítico** | **"Ordem de Campanha" está embaralhada (51 pulos entre ilhas)** | [`App.tsx`](file:///home/antigravity/academia-ia-generativa/src/App.tsx#L191-L198) e [`questions.ts`](file:///home/antigravity/academia-ia-generativa/src/data/questions.ts#L5) | `ALL_QUESTIONS` alterna categorias 51 vezes (começa na Ilha 07 *Ética*, vai para Ilha 02, depois Ilha 01, depois Ilha 05...). A Campanha Completa não segue a progressão Ilha 01 → 07 e dispara várias cutscenes do Mestre Orion em sequência logo nos primeiros turnos. |
| 3 | **Crítico** | **Chefão perde HP mesmo quando você erra + "Mestre GAIL" dado com 0 pontos** | [`GameView.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/GameView.tsx#L148-L175), [`App.tsx`](file:///home/antigravity/academia-ia-generativa/src/App.tsx#L309-L349) e [`SummaryView.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/SummaryView.tsx#L90-L94) | O HP do chefão subtrai `islandAnsweredCount` (certas **e** erradas). Além disso, concluir qualquer ilha marca como conquistada mesmo com 0% de acerto, concluir a Campanha concede **Mestre GAIL** mesmo com nota 0/1000, e acertar 70% em uma única ilha normaliza a nota para ≥700 e também libera o título final cedo demais. Na barra visual ([`GameView.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/GameView.tsx#L644-L649)), `Math.max(5, bossHpPercent)` impede o HP de zerar visualmente. |
| 4 | **Crítico** | **Persistência e segurança inviáveis para uso em equipe na nuvem** | [`server.ts`](file:///home/antigravity/academia-ia-generativa/server.ts#L97-L122), [`server.ts`](file:///home/antigravity/academia-ia-generativa/server.ts#L422-L542) e [`TeamDashboardModal.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/TeamDashboardModal.tsx#L88-L123) | (a) O ranking salva em `data/team_leaderboard.json` no disco (efêmero em nuvem e vulnerável a concorrência). (b) Certificados de até 10 MB são convertidos em Base64 (~13 MB), estourando silenciosamente o limite de ~5 MB do `localStorage` e inchando `GET /api/team` para todos os usuários. (c) Não há autenticação: `DELETE /api/team/:playerId` permite que qualquer pessoa apague colegas e trocar de dispositivo perde o progresso. (d) `credentialUrl` é inserido em `href` sem validar protocolo `https://` ([`TeamDashboardModal.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/TeamDashboardModal.tsx#L508-L518)). |
| 5 | **Alto** | **Atalhos de teclado (`1–5` e `Enter`) vazam por baixo de modais e da cutscene** | [`GameView.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/GameView.tsx#L280-L304) | O listener de `keydown` não possui array de dependências (re-registra em todo render) e não bloqueia eventos quando `showMasterCutscene` ou modais estão abertos, nem quando o usuário digita em um `<input>`. |
| 6 | **Alto** | **Grimório entrega spoiler das respostas certas durante o combate** | [`GrimoireModal.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/GrimoireModal.tsx#L183-L193) | Mesmo criaturas marcadas como bloqueadas (`Aguardando Duelo`) exibem a resposta correta completa, permitindo "colar" durante qualquer partida. |
| 7 | **Médio** | **Arena de Revanche (`missedIds`) nunca limpa acertos fora do modo Review + closure antiga** | [`App.tsx`](file:///home/antigravity/academia-ia-generativa/src/App.tsx#L266-L305) | Acertar novamente uma questão errada no modo Ilha ou Campanha não a remove de `missedIds`; além disso, `persistRun` grava o valor anterior de `missedIds` antes da atualização do estado. |
| 8 | **Médio** | **Mestre Orion não reseta o slide ao trocar de ilha e ignora "Mudo" na Home** | [`MasterBriefingCutscene.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/MasterBriefingCutscene.tsx#L795) e [`HomeView.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/HomeView.tsx#L614-L630) | Trocar de ilha com a Parte 2 aberta mantém `slideIndex = 1` na nova ilha. Na Home, o preview passa `muted={false}` fixo e não oferece botão de fechar sem entrar em batalha. |
| 9 | **Médio** | **Erros silenciosos e requisições duplicadas no Painel da Equipe / Resumo** | [`SummaryView.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/SummaryView.tsx#L134-L139) e [`TeamDashboardModal.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/TeamDashboardModal.tsx#L73-L78) | `SummaryView` exibe mensagem de sucesso mesmo se o upload falhar no servidor; `TeamDashboardModal` dispara `POST /api/team/sync` toda vez que `playerProfile` muda enquanto o modal está aberto. |
| 10 | **Baixo** | **Estados de fallback de imagem presos + pequenos typos** | [`BossIllustration.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/BossIllustration.tsx#L103), [`QuestionMonsterEncounter.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/QuestionMonsterEncounter.tsx#L23), [`certificationScenarios.ts`](file:///home/antigravity/academia-ia-generativa/src/data/certificationScenarios.ts#L141) | `imgError` não reseta quando `categoryId`/`avatarId`/`monster` muda; typos em `" Bastião Zero Trust & FinOps"` e `"Arconte dos Pods eClusters"`. |

---

## 2. Diagnóstico de Interface (UI/UX) & *Game Feel*

### Principais pontos de atrito hoje
1. **Excesso de altura na tela de batalha (>950px antes das opções):** em notebooks e celulares, o jogador precisa rolar a tela para baixo e para cima em **todas as 88 questões** entre o Palco do Chefão, a Criatura da Questão, o Enunciado e as 4 Cartas — quebrando o ritmo do combate.
2. **Home sobrecarregada em uma única rolagem longa:** [`HomeView.tsx`](file:///home/antigravity/academia-ia-generativa/src/components/HomeView.tsx) empilha 7 grandes blocos (seletor de 7 certificações, hero, cartão de comandante, 4 seções oficiais, mapa + card do chefão, 8 âncoras, arena de revanche e regras). Para um colega entrando pela primeira vez, falta hierarquia clara de **"o que clicar agora"**.
3. **Biblioteca `motion` instalada e não utilizada:** [`package.json`](file:///home/antigravity/academia-ia-generativa/package.json) já inclui `motion`, mas as transições ainda são secas e o combate carece de *juice* (impacto tátil, partículas/estilhaços reais, barra de HP drenando com rastro de dano e subida de tom nos efeitos sonoros conforme o combo cresce).
4. **Experiência mobile no Mapa do Arquipélago:** o SVG `1120×630` fica difícil de tocar em telas estreitas; falta uma visão de **trilha vertical interativa** no mobile.
5. **Acessibilidade de modais e áudio:** modais não fecham com `Esc` nem clique fora, e não há controle separado de volume/mute entre **Voz do Mestre Orion** e **Efeitos Sonoros (FX)**.

### Direção visual recomendada
- **Arena "Zero-Scroll" (Viewport-First):** fundir o HUD do Herói + Chefão + Criatura da Questão em um **Palco Tático Compacto** no topo (140–170px), deixando **Palco + Enunciado + 4 Cartas + Ação** visíveis de uma vez em telas `1366×768` e `1440×900`.
- **Hub de Comando com Abas Limpas na Home:** separar em **Campanha & Mapa**, **Modos de Jogo**, **Prontidão p/ Prova (4 Seções)** e **Equipe & Hall da Fama** — reduzindo ruído visual em ~60% e deixando o CTA principal imediato.
- **Game Feel de estúdio:** restaurar + aprimorar animações de impacto com `motion`, som harmônico progressivo para combos (pitch ascendente a cada acerto consecutivo), celebração ao derrubar cada Chefão da ilha e feedback instantâneo de dano real vs. escudo.

---

## 3. Novas Formas de Jogabilidade (Proposta de Game Design)

> [!TIP]
> O segredo de jogos educativos que times realmente usam por semanas (estilo Duolingo + Slay the Spire) é combinar **sessões curtas de 3 minutos**, **fidelidade real ao exame** e **objetivos sociais da equipe**.

### A. Novos Modos de Jogo
1. **Simulado Oficial Cronometrado (Exam Mode)**
   - **45 questões** sorteadas respeitando a proporção oficial do guia (30% Seção 1 · 35% Seção 2 · 20% Seção 3 · 15% Seção 4), relógio regressivo (ex.: 60 ou 90 min, ou *Sprint* de 20 min com 15 questões), opção de **marcar questão para revisão**, **sem dicas e sem Grimório**, revelando a nota `0–1000` e o laudo completo só no final.
   - Faz o título **Mestre GAIL** ter valor real (ex.: conquistado ao atingir **≥ 700/1000** no Simulado Oficial ou Campanha completa com ≥ 70%).
2. **Desafio Diário da Equipe (*Daily Raid* — 5 Questões/Dia)**
   - Todo dia, todos os membros do time enfrentam exatamente as **mesmas 5 questões** (sorteadas por data), com placar diário da equipe + **ofensiva de dias seguidos** (*Daily Streak* 🔥).
   - Baixa fricção: 3 minutos tomando café já geram conversa e engajamento diário no time!
3. **Boss Rush / Sobrevivência (Torre Infinita)**
   - 1 coração, sem Fênix GAIL, tempo por pergunta e multiplicador crescente. Quem aguenta mais turnos seguidos sem errar entra no pódio semanal da equipe.
4. **Duelo Assíncrono 1v1 (Desafiar Colega por Link)**
   - Um jogador faz uma bateria rápida de 10 questões e gera um **link de desafio**. O colega joga exatamente as mesmas 10 questões (mesma ordem) tentando superar a precisão e o tempo!
5. **Revisão Inteligente (SRS + Flashcards Rápidos)**
   - Transformar o Grimório em um modo **Flashcards Swipe** (frente: cenário/gatilho; verso: Âncora Visual + resposta) com **repetição espaçada** — priorizando automaticamente as questões que o usuário errou ou demorou mais para responder.

### B. Profundidade RPG (Sem Atrapalhar o Estudo)
- **Habilidades Reais para as 6 Classes de Avatar** *(ativas na Campanha e desativadas no Simulado Oficial)*:
  - **Paladino Neural:** a cada 2 acertos (em vez de 3) carrega 1 carga da Forja Aegis.
  - **Arquiteta Quântica:** 1 uso por ilha de **"Filtro 50/50"** (elimina 2 alternativas erradas).
  - **Arcanista de Prompts:** 1 **Visão do Oráculo** grátis por ilha (sem penalidade de -30% XP).
  - **Estrategista Vertex:** **+15% de XP** em questões da Seção 2 (peso 35%).
  - **Guardiã Aegis SAIF:** inicia cada missão com **2 Escudos Aegis** completos.
  - **Guardião Tensor TPU:** **Sobrecarga de Tempo** (bônus extra de XP por respostas rápidas certeiras).
- **Progressão Real de Chefões:** o Chefão só perde HP em **acertos**; ao errar, ele contra-ataca e o jogador precisa derrotá-lo de fato (≥ 70% de precisão na ilha) para conquistar o selo da ilha (com medalhas **Bronze / Prata / Ouro / Perfeito** por ilha!).

---

## 4. Capacidades para Compartilhar com a Equipe

```mermaid
flowchart LR
  User["Colega da Equipe (Web / Mobile)"] --> Auth["Login Google (Firebase Auth)"]
  User --> App["GAIL Quest UI (React + Motion)"]
  App --> API["API Express / Cloud Run"]
  API --> DB["Firestore (Perfis, Progresso, Daily Raid, Simulados, Ranking)"]
  API --> Certs["Storage / Metadados de Certificados"]
  API --> TTS["Mestre Orion (MP3 Pré-gerados + Gemini TTS)"]
  DB --> Heat["Mapa de Calor de Lacunas da Equipe"]
```

1. **Conta Única e Progresso na Nuvem:** cada colega faz login com sua conta (sem depender de `localStorage`), joga do notebook ou do celular sem perder histórico e não há risco de duplicar ou apagar perfis de terceiros.
2. **Meta Cooperativa / Raid da Equipe:** barra de progresso coletiva no topo do Painel da Equipe (ex.: *"Meta do Time: 100% com nota ≥ 700 até o fim do mês"* ou *"Raid Mensal: 1.000 criaturas derrotadas juntos"*).
3. **Mapa de Calor das Dificuldades da Equipe (Visão de Líder/Time):** gráfico agregado (anônimo ou por área) mostrando **quais das 4 Seções e quais tópicos a equipe mais erra**, ajudando a organizar sessões de estudo focadas no que realmente trava o time.
4. **Histórico de Evolução Pessoal:** gráfico da evolução da nota ponderada simulado a simulado (ex.: 520 → 640 → 780 → 860) para o jogador enxergar o próprio progresso antes de agendar a prova oficial.
5. **Cartão de Conquista Compartilhável:** botão *"Gerar Card para Compartilhar"* (PNG pronto para Slack, Teams ou LinkedIn) com avatar, patente **Mestre GAIL**, nota ponderada e selo de certificação.
6. **Upload Seguro de Certificados:** salvar metadados + link validado (`https://`) e armazenar o PDF/imagem fora do JSON do ranking (evitando lentidão e estouro de `localStorage`).

---

## 5. Plano Sugerido em Fases

| Fase | Foco | Entregas principais |
|---|---|---|
| **Fase 1 — Fundação, Correção de Bugs & Nova UI** | Estabilidade + Experiência impecável | Corrigir todos os 10 bugs críticos/médios (VFX restaurados, Ordem de Campanha 01→07, HP real do Chefão, critérios reais de Mestre GAIL, bloqueio de spoilers no Grimório, atalhos seguros); redesenhar a **Arena Zero-Scroll** e a **Home em Abas** com animações `motion`, mapa responsivo no mobile e áudio aprimorado. |
| **Fase 2 — Novos Modos de Jogo & RPG** | Retenção & Preparo real p/ prova | **Simulado Oficial Cronometrado (45 questões com pesos reais)**, **Habilidades das 6 Classes RPG**, medalhas por ilha, **Flashcards / Revisão Inteligente (SRS)** e **Card Compartilhável de Conquista**. |
| **Fase 3 — Recursos de Equipe & Publicação Live** | Compartilhamento multiusuário | **Firebase Auth + Firestore** (substituindo `localStorage`/`team_leaderboard.json`), **Daily Raid da Equipe (5 questões/dia)**, **Meta Cooperativa**, **Mapa de Calor da Equipe**, upload seguro de certificados e **publicação em URL ao vivo no Google Cloud**. |
