#!/usr/bin/env tsx
/**
 * Exports all 88 GAIL questions, official exam sections, 7 territories,
 * 14 Mestre Orion briefings (with scriptHash for incremental voice regen),
 * and the 10 HD Nano Banana Boss roster into a single versioned source of truth:
 *   - content/gail-pack.json
 *   - content/voice_manifest.json
 */

import crypto from 'crypto';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { OFFICIAL_EXAM_SECTIONS } from '../src/data/categories';
import { QUESTIONS_PART_1 } from '../src/data/questionsPart1';
import { QUESTIONS_PART_2 } from '../src/data/questionsPart2';
import { QuizQuestion, CategoryId } from '../src/types/quiz';
import { getVisualMnemonicForQuestion } from '../src/utils/visualMnemonics';
import { getMonsterForQuestion } from '../src/utils/questionMonsters';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');

function sha12(text: string): string {
  return crypto.createHash('sha256').update(text.trim(), 'utf8').digest('hex').slice(0, 12);
}

const TERRITORIES = [
  { id: 'fundamentos', num: 1, sectionNumber: 1, name: 'Ilha da Gênese', short: 'Dados & ML', col: '#38bdf8', mx: 0.15, my: 0.78, cx: 0.17, cy: 0.56, ex: 0.80, ey: 0.56 },
  { id: 'modelos', num: 2, sectionNumber: 1, name: 'Pico das Quimeras', short: 'Modelos', col: '#f472b6', mx: 0.22, my: 0.57, cx: 0.16, cy: 0.60, ex: 0.81, ey: 0.58 },
  { id: 'prompts_workspace', num: 3, sectionNumber: 3, name: 'Oráculo dos Prompts', short: 'Prompts', col: '#fbbf24', mx: 0.34, my: 0.45, cx: 0.17, cy: 0.56, ex: 0.81, ey: 0.57 },
  { id: 'rag_embasamento', num: 4, sectionNumber: 3, name: 'Porto das Âncoras', short: 'RAG', col: '#34d399', mx: 0.48, my: 0.44, cx: 0.18, cy: 0.57, ex: 0.81, ey: 0.60 },
  { id: 'agentes', num: 5, sectionNumber: 2, name: 'Cidadela Autônoma', short: 'Agentes', col: '#ec4899', mx: 0.64, my: 0.34, cx: 0.16, cy: 0.57, ex: 0.81, ey: 0.58 },
  { id: 'cloud_mlops', num: 6, sectionNumber: 2, name: 'Núcleo de Tensores', short: 'Vertex/TPU', col: '#60a5fa', mx: 0.78, my: 0.26, cx: 0.16, cy: 0.56, ex: 0.81, ey: 0.55 },
  { id: 'etica_seguranca', num: 7, sectionNumber: 4, name: 'Fortaleza SAIF', short: 'Ética SAIF', col: '#14b8a6', mx: 0.90, my: 0.44, cx: 0.15, cy: 0.58, ex: 0.81, ey: 0.56 },
];

const TERR_TO_SECTION: Record<string, number> = Object.fromEntries(
  TERRITORIES.map((t) => [t.id, t.sectionNumber])
);

const RAW_BRIEFINGS: Record<
  CategoryId,
  {
    sectionBadge: string;
    hintAudioId: string;
    lessons: Array<{ audioId: string; tabLabel: string; headline: string; script: string; rule: string }>;
  }
> = {
  fundamentos: {
    sectionBadge: 'Seção 1 · 30% da Prova',
    hintAudioId: 'hint_fundamentos',
    lessons: [
      {
        audioId: 's1-ml-approaches',
        tabLabel: '1. Caminhos do ML',
        headline: 'Os 3 Caminhos do Machine Learning',
        script:
          'Comandante... escute com atenção. Na Ilha da Gênese, domine os três caminhos do Machine Learning: dados com rótulo são Supervisionado... sem rótulo, Não Supervisionado... e tentativa, erro e recompensa... é Aprendizado por Reforço.',
        rule: 'Regra de Ouro: Rótulo = Supervisionado · Sem rótulo (grupos) = Não Supervisionado · Recompensa/Erro = Reforço.',
      },
      {
        audioId: 's1-data-quality',
        tabLabel: '2. Ciclo de ML & Dados',
        headline: 'Qualidade dos Dados e Ciclo de Vida de ML',
        script:
          'Lembre-se do ciclo sagrado do Machine Learning... tudo começa na ingestão e preparação dos dados. Só depois vêm o treinamento, a implantação em produção... e o gerenciamento contínuo.',
        rule: 'Ordem da Esteira: 1. Ingestão & Preparação → 2. Treinamento → 3. Implantação → 4. Gerenciamento.',
      },
    ],
  },
  modelos: {
    sectionBadge: 'Seção 1 · 30% da Prova',
    hintAudioId: 'hint_modelos',
    lessons: [
      {
        audioId: 's2-limitations',
        tabLabel: '1. Alucinações & Limites',
        headline: 'Alucinações e Limite de Conhecimento',
        script:
          'Cuidado com a Quimera... Quando a IA inventa fatos ou citações com total convicção, isso é Alucinação. E sem fontes externas... ela fica presa ao limite de conhecimento do seu treinamento.',
        rule: 'Regra de Ouro: Fato inventado com confiança = Alucinação · Congelado na data do treino = Limite de Conhecimento.',
      },
      {
        audioId: 's2-pantheon',
        tabLabel: '2. Quarteto Google',
        headline: 'Gemini, Gemma, Imagen e Veo',
        script:
          'Conheça o quarteto de fundação do Google... Gemini é multimodal... Gemma traz pesos abertos... Imagen cria fotos fotorrealistas por difusão... e Veo gera vídeos cinematográficos.',
        rule: 'Quarteto: Gemini (Multimodal) · Gemma (Pesos Abertos) · Imagen (Fotos/Difusão) · Veo (Vídeo).',
      },
    ],
  },
  prompts_workspace: {
    sectionBadge: 'Seção 3 · 20% da Prova',
    hintAudioId: 'hint_prompts_workspace',
    lessons: [
      {
        audioId: 's3-prompting',
        tabLabel: '1. Prompts & Temperatura',
        headline: 'Zero-Shot, Personas e Temperatura',
        script:
          'No Oráculo dos Prompts, a temperatura comanda o destino... perto de zero, é gelo previsível... alta, é fogo criativo. E guarde bem: Zero-Shot significa zero exemplos no comando.',
        rule: 'Regra de Ouro: Temperatura 0 = Factual/Previsível · Alta = Criativo · Zero-Shot = 0 exemplos.',
      },
      {
        audioId: 's3-workspace-gems',
        tabLabel: '2. Gems & Workspace',
        headline: 'Gems, Informações Salvas e Google Workspace',
        script:
          'Para tarefas recorrentes, crie um especialista chamado Gem. Já as Informações Salvas guardam suas preferências fixas... enquanto o Gemini no Workspace acelera Documentos, Gmail, Planilhas e Meet.',
        rule: 'Atalho: Gems = Especialista para tarefa recorrente · Informações Salvas = Preferências fixas.',
      },
    ],
  },
  rag_embasamento: {
    sectionBadge: 'Seção 3 · 20% da Prova',
    hintAudioId: 'hint_rag_embasamento',
    lessons: [
      {
        audioId: 's4-rag-grounding',
        tabLabel: '1. RAG & Embasamento',
        headline: 'Como RAG e Embasamento Eliminam Alucinações',
        script:
          'A arma definitiva contra alucinações chegou... Quando precisar de dados novos da empresa sem gastar retreinando o modelo... lance a âncora dourada do RAG... e do embasamento.',
        rule: 'Regra de Ouro: Dados atualizados SEM retreinar o modelo = RAG (Geração Aumentada por Recuperação).',
      },
      {
        audioId: 's4-notebooklm',
        tabLabel: '2. NotebookLM',
        headline: 'NotebookLM para Síntese com Citações',
        script:
          'Diante de dezenas de relatórios e PDFs extensos... abra o NotebookLM. Ele conecta suas fontes carregadas, cria sínteses precisas com citações rastreáveis... e gera até resumos em áudio.',
        rule: 'Atalho: Cruzar vários documentos carregados com citações rastreáveis = NotebookLM.',
      },
    ],
  },
  agentes: {
    sectionBadge: 'Seção 2 · 35% da Prova',
    hintAudioId: 'hint_agentes',
    lessons: [
      {
        audioId: 's5-agent-loop',
        tabLabel: '1. Loop & Ferramentas',
        headline: 'Anatomia de um Agente Autônomo',
        script:
          'Entramos na Seção Dois... trinta e cinco por cento da prova. Um Agente de IA une três forças: modelo de fundação, loop de raciocínio... e ferramentas para agir com autonomia.',
        rule: 'Fórmula do Agente: Modelo (Cérebro) + Loop de Raciocínio + Ferramentas (Extensões, Funções, Dados).',
      },
      {
        audioId: 's5-five-layers',
        tabLabel: '2. As 5 Camadas',
        headline: 'As 5 Camadas da IA Generativa',
        script:
          'Grave a torre das cinco camadas da IA generativa, da base ao topo... Infraestrutura... Modelos... Plataformas... Agentes... e, lá no alto, os Aplicativos finais.',
        rule: 'Torre de Base ao Topo: 1. Infraestrutura → 2. Modelos → 3. Plataformas → 4. Agentes → 5. Aplicativos.',
      },
    ],
  },
  cloud_mlops: {
    sectionBadge: 'Seção 2 · 35% da Prova',
    hintAudioId: 'hint_cloud_mlops',
    lessons: [
      {
        audioId: 's6-vertex-platform',
        tabLabel: '1. Vertex AI & TPUs',
        headline: 'Vertex AI, Model Garden, AutoML e TPUs',
        script:
          'Na Cidadela Vertex AI você unifica treino, implantação e monitoramento. Dentro dela, o Model Garden reúne os modelos, o AutoML dispensa código complexo... e as TPUs aceleram tensores em paralelo.',
        rule: 'Ecossistema: Vertex AI (Plataforma MLOps) · Model Garden (Catálogo) · AutoML (Sem código) · TPUs (Hardware IA).',
      },
      {
        audioId: 's6-ccaas-strategy',
        tabLabel: '2. CCaaS & Estratégia',
        headline: 'Atendimento (CCaaS) e Estratégia Top-Down + Bottom-Up',
        script:
          'No atendimento ao cliente, combine Conversational Agents para autoatendimento, Agent Assist apoiando o humano... e Insights nas análises — unindo liderança Top-Down com experimentação Bottom-Up.',
        rule: 'CCaaS: Conversational Agents (Bot) + Agent Assist (Copiloto Humano) + Insights (Análise).',
      },
    ],
  },
  etica_seguranca: {
    sectionBadge: 'Seção 4 · 15% da Prova',
    hintAudioId: 'hint_etica_seguranca',
    lessons: [
      {
        audioId: 's7-explainable-bias',
        tabLabel: '1. IA Explicável & HITL',
        headline: 'IA Explicável (XAI), Vieses e Supervisão Humana',
        script:
          'Na Fortaleza SAIF, transparência é lei. Se a IA exclui candidatos sem explicar o porquê... aplique IA Explicável, dados diversos, auditorias contínuas... e supervisão humana, o Human-in-the-Loop.',
        rule: 'Regra de Ouro: Abrir a Caixa-Preta = IA Explicável (XAI) + Auditorias + Human-in-the-Loop (HITL).',
      },
      {
        audioId: 's7-saif-security',
        tabLabel: '2. Escudo SAIF',
        headline: 'Framework de IA Segura (SAIF)',
        script:
          'Ergam o Escudo SAIF! O Framework de IA Segura do Google protege seus pipelines contra injeção de comando, envenenamento de dados e vazamentos... do início ao fim do ciclo.',
        rule: 'Escudo SAIF: Proteção ponta a ponta contra Prompt Injection, Envenenamento de Dados e Exfiltração.',
      },
    ],
  },
};

const BRIEFINGS = Object.fromEntries(
  Object.entries(RAW_BRIEFINGS).map(([terrId, b]) => [
    terrId,
    {
      ...b,
      lessons: b.lessons.map((ls) => ({
        ...ls,
        scriptHash: sha12(ls.script),
      })),
    },
  ])
);

// The 10 iconic Nano Banana HD Bosses (featured in Bestiary Collector Cards & reused across all 88 waves!)
const BOSS_ROSTER = [
  { bossKey: 'boss_q3', anchorQId: 'q3', terr: 'fundamentos', name: 'Aríete de Rotas Cegas', role: 'Cerco de Dados Brutos', kind: 'ram', col: '#38bdf8', sig: 'horn', audioId: 's1-ml-approaches', audioTitle: 'Os 3 Caminhos do Machine Learning', move: 'Choque de Recompensa por Reforço', relic: 'Robô + Recompensa/Penalidade no ambiente = Aprendizado por Reforço!' },
  { bossKey: 'boss_q39', anchorQId: 'q39', terr: 'fundamentos', name: 'Colosso de Dados Brutos', role: 'Sabotador do Pipeline', kind: 'golem', col: '#0ea5e9', sig: 'anvil', audioId: 's1-data-quality', audioTitle: 'Qualidade dos Dados e Ciclo de ML', move: 'Barragem da Esteira de ML', relic: 'Esteira de ML: 1. Preparar Dados → 2. Treinar → 3. Implantar → 4. Gerenciar.' },
  { bossKey: 'boss_q11', anchorQId: 'q11', terr: 'modelos', name: 'Quimera das Alucinações', role: 'Falsificadora de Relatórios', kind: 'chimera', col: '#f472b6', sig: 'monk', audioId: 's2-limitations', audioTitle: 'Alucinações e Limitações de LLMs', move: 'Saraivada Dissipadora de Miragens', relic: 'IA inventou fato ou citação com cara de verdade? ALUCINAÇÃO! (Combata com RAG).' },
  { bossKey: 'boss_q5', anchorQId: 'q5', terr: 'modelos', name: 'Barão do Estúdio Lento', role: 'Mercenário das Fotos Caras', kind: 'catapult', col: '#ec4899', sig: 'horn', audioId: 's2-pantheon', audioTitle: 'Gemini, Gemma, Imagen e Veo', move: 'Salva Fotorrealista do Imagen', relic: 'Texto → Foto fotorrealista = Imagen (Difusão) | Vídeo = Veo | Aberto = Gemma.' },
  { bossKey: 'boss_q78', anchorQId: 'q78', terr: 'prompts_workspace', name: 'Catapulta do Oráculo Instável', role: 'Caos de Criatividade', kind: 'catapult', col: '#f59e0b', sig: 'anvil', audioId: 's3-prompting', audioTitle: 'Zero-Shot, Personas e Temperatura', move: 'Disparo Térmico Calibrado', relic: 'Temperatura 0 = Gelo previsível | Temperatura alta = Fogo criativo!' },
  { bossKey: 'boss_q10', anchorQId: 'q10', terr: 'rag_embasamento', name: 'Golem do Manual Velho', role: 'Congelado no Treino Antigo', kind: 'golem', col: '#10b981', sig: 'monk', audioId: 's4-rag-grounding', audioTitle: 'Como RAG e Embasamento Funcionam', move: 'Conversão Dourada da RAG', relic: 'Dados novos SEM retreinar o modelo? Puxe a Âncora Dourada da RAG!' },
  { bossKey: 'boss_q7', anchorQId: 'q7', terr: 'rag_embasamento', name: 'Espectro dos 100 PDFs', role: 'Soterrador de Consultores', kind: 'chimera', col: '#34d399', sig: 'monk', audioId: 's4-notebooklm', audioTitle: 'NotebookLM e Busca Corporativa', move: 'Selo Sintetizador do NotebookLM', relic: 'Cruzar vários PDFs longos e gerar sínteses com citações = NotebookLM!' },
  { bossKey: 'boss_q4', anchorQId: 'q4', terr: 'agentes', name: 'Arconte da Inércia', role: 'Guardião da Cidadela Autônoma', kind: 'archon', col: '#ec4899', sig: 'horn', audioId: 's5-agent-loop', audioTitle: 'Loop de Raciocínio e Agentes', move: 'Investida do Loop Autônomo', relic: 'Agente = Cérebro (Modelo) + Loop de Raciocínio + Ferramentas nas mãos!' },
  { bossKey: 'boss_q9', anchorQId: 'q9', terr: 'cloud_mlops', name: 'Colosso dos Silos de ML', role: 'Torre de Retrabalho', kind: 'colossus', col: '#3b82f6', sig: 'lightning', audioId: 's6-vertex-platform', audioTitle: 'Vertex AI, Model Garden e TPUs', move: 'Tempestade Unificada Vertex AI', relic: 'Plataforma unificada de ML no Google Cloud = Vertex AI!' },
  { bossKey: 'boss_q1', anchorQId: 'q1', terr: 'etica_seguranca', name: 'Sentinela da Caixa-Preta', role: 'Inquisidora Opaca de RH', kind: 'archon', col: '#14b8a6', sig: 'shield', audioId: 's7-explainable-bias', audioTitle: 'IA Explicável, Viés e HITL', move: 'Julgamento Cristalino SAIF', relic: 'Falta de transparência nas decisões da IA? Aplique IA Explicável!' },
];

const SIGNATURE_MAP: Record<string, string> = {
  shield_bell: 'shield',
  prism_chime: 'monk',
  anchor_lock: 'monk',
  thunder_strike: 'lightning',
  thermal_pulse: 'anvil',
  horn_rally: 'horn',
  crystal_ping: 'monk',
  anvil_clang: 'anvil',
};

const TERR_METERS: Record<CategoryId, { primary: string; secondary: string; weapon: string; deptPrefix: string }> = {
  fundamentos: { primary: 'accuracy', secondary: 'velocity', weapon: 'lightning', deptPrefix: 'SEÇÃO 1 · FUNDAMENTOS ML' },
  modelos: { primary: 'accuracy', secondary: 'velocity', weapon: 'arrows', deptPrefix: 'SEÇÃO 1 · MODELOS & MÍDIA' },
  prompts_workspace: { primary: 'velocity', secondary: 'accuracy', weapon: 'trebuchet', deptPrefix: 'SEÇÃO 3 · PROMPTS & WORKSPACE' },
  rag_embasamento: { primary: 'accuracy', secondary: 'finops', weapon: 'monk', deptPrefix: 'SEÇÃO 3 · RAG & EMBASAMENTO' },
  agentes: { primary: 'velocity', secondary: 'finops', weapon: 'arrows', deptPrefix: 'SEÇÃO 2 · AGENTES AUTÔNOMOS' },
  cloud_mlops: { primary: 'finops', secondary: 'velocity', weapon: 'lightning', deptPrefix: 'SEÇÃO 2 · VERTEX AI & CLOUD' },
  etica_seguranca: { primary: 'ethics', secondary: 'accuracy', weapon: 'trebuchet', deptPrefix: 'SEÇÃO 4 · IA RESPONSÁVEL & SAIF' },
};

function pickAudioLesson(q: QuizQuestion): { audioId: string; audioTitle: string } {
  const txt = `${q.prompt} ${q.pedagogicalExplanation} ${q.options.map((o) => o.text).join(' ')}`.toLowerCase();
  const brief = RAW_BRIEFINGS[q.category];
  const [l0, l1] = brief.lessons;

  if (q.category === 'fundamentos') {
    if (/ciclo|ingest|prepara|qualidade|estruturad|rotulad|implant|gerencia|pipeline/.test(txt) && !/reforço|recompensa/.test(txt)) {
      return { audioId: l1.audioId, audioTitle: l1.headline };
    }
    return { audioId: l0.audioId, audioTitle: l0.headline };
  }
  if (q.category === 'modelos') {
    if (/imagen|veo|gemma|gemini|difus|vídeo|video|multimodal|pesos abertos|fundação/.test(txt) && !/alucina|limite de conhecimento|viés/.test(txt)) {
      return { audioId: l1.audioId, audioTitle: l1.headline };
    }
    return { audioId: l0.audioId, audioTitle: l0.headline };
  }
  if (q.category === 'prompts_workspace') {
    if (/workspace|gmail|docs|sheets|planilha|gem\b|gems|apresenta|slides|meet/.test(txt)) {
      return { audioId: l1.audioId, audioTitle: l1.headline };
    }
    return { audioId: l0.audioId, audioTitle: l0.headline };
  }
  if (q.category === 'rag_embasamento') {
    if (/notebooklm|notebook|síntese|pdf|vários documentos|pesquisa corporativa/.test(txt)) {
      return { audioId: l1.audioId, audioTitle: l1.headline };
    }
    return { audioId: l0.audioId, audioTitle: l0.headline };
  }
  if (q.category === 'agentes') {
    if (/camada|infraestrutura|pilha|stack|5 camadas|cinco camadas/.test(txt)) {
      return { audioId: l1.audioId, audioTitle: l1.headline };
    }
    return { audioId: l0.audioId, audioTitle: l0.headline };
  }
  if (q.category === 'cloud_mlops') {
    if (/atendimento|cliente|ccaas|agent assist|contact center|top-down|bottom-up|estratégia|cultura|adoção/.test(txt)) {
      return { audioId: l1.audioId, audioTitle: l1.headline };
    }
    return { audioId: l0.audioId, audioTitle: l0.headline };
  }
  if (q.category === 'etica_seguranca') {
    if (/saif|injeção|injection|envenenamento|vazamento|segurança|ataque|privacidade|cripto/.test(txt)) {
      return { audioId: l1.audioId, audioTitle: l1.headline };
    }
    return { audioId: l0.audioId, audioTitle: l0.headline };
  }
  return { audioId: l0.audioId, audioTitle: l0.headline };
}

function pickBossForQuestion(q: QuizQuestion, audioId: string): { bossKey: string; kind: string; col: string } {
  const byExact = BOSS_ROSTER.find((b) => b.anchorQId === q.id);
  if (byExact) return { bossKey: byExact.bossKey, kind: byExact.kind, col: byExact.col };

  switch (q.category) {
    case 'fundamentos':
      return audioId === 's1-data-quality'
        ? { bossKey: 'boss_q39', kind: 'golem', col: '#0ea5e9' }
        : { bossKey: 'boss_q3', kind: 'ram', col: '#38bdf8' };
    case 'modelos':
      return audioId === 's2-pantheon'
        ? { bossKey: 'boss_q5', kind: 'catapult', col: '#ec4899' }
        : { bossKey: 'boss_q11', kind: 'chimera', col: '#f472b6' };
    case 'prompts_workspace':
      return { bossKey: 'boss_q78', kind: 'catapult', col: '#f59e0b' };
    case 'rag_embasamento':
      return audioId === 's4-notebooklm'
        ? { bossKey: 'boss_q7', kind: 'chimera', col: '#34d399' }
        : { bossKey: 'boss_q10', kind: 'golem', col: '#10b981' };
    case 'agentes':
      return { bossKey: 'boss_q4', kind: 'archon', col: '#ec4899' };
    case 'cloud_mlops':
      return { bossKey: 'boss_q9', kind: 'colossus', col: '#3b82f6' };
    case 'etica_seguranca':
    default:
      return { bossKey: 'boss_q1', kind: 'archon', col: '#14b8a6' };
  }
}

function pickWeapon(q: QuizQuestion, bossKind: string): string {
  if (q.category === 'rag_embasamento') return 'monk';
  if (q.category === 'cloud_mlops' || bossKind === 'ram') return 'lightning';
  if (q.category === 'prompts_workspace' || q.category === 'etica_seguranca' || bossKind === 'golem') return 'trebuchet';
  return 'arrows';
}

const ICONIC_OVERRIDES: Record<string, { enemyName: string; enemyRole: string; move: string; relic: string }> =
  Object.fromEntries(
    BOSS_ROSTER.map((b) => [
      b.anchorQId,
      { enemyName: b.name, enemyRole: b.role, move: b.move, relic: b.relic },
    ])
  );

const allSourceQuestions: QuizQuestion[] = [...QUESTIONS_PART_1, ...QUESTIONS_PART_2];

const exportedQuestions = allSourceQuestions.map((q, idx) => {
  const mnem = getVisualMnemonicForQuestion(q);
  const mon = getMonsterForQuestion(q, idx);
  const audio = pickAudioLesson(q);
  const boss = pickBossForQuestion(q, audio.audioId);
  const meta = TERR_METERS[q.category];
  const iconic = ICONIC_OVERRIDES[q.id];
  const sectionNumber = TERR_TO_SECTION[q.category] || 1;
  const sig = SIGNATURE_MAP[mnem.soundSignature] || 'horn';

  return {
    id: q.id,
    terr: q.category,
    sectionNumber,
    dept: meta.deptPrefix,
    primary: meta.primary,
    secondary: meta.secondary,
    weapon: pickWeapon(q, boss.kind),
    sig,
    move: iconic ? iconic.move : mon.finisherMoveName,
    audioId: audio.audioId,
    audioTitle: audio.audioTitle,
    bossKey: boss.bossKey,
    enemy: {
      name: iconic ? iconic.enemyName : mon.name,
      role: iconic ? iconic.enemyRole : mon.epithet,
      kind: boss.kind,
      col: boss.col,
    },
    requiredSelections: q.requiredSelections || 1,
    prompt: q.prompt,
    hint: q.hint,
    exp: q.pedagogicalExplanation,
    relic: iconic ? iconic.relic : mnem.examTrigger,
    relicTitle: mnem.title,
    opts: q.options.map((o) => ({
      id: o.id,
      t: o.text,
      ok: o.isCorrect,
      ...(o.wrongReason ? { why: o.wrongReason } : {}),
    })),
    tags: [mnem.id, q.category, `section_${sectionNumber}`],
    status: 'verified',
    lastReviewed: '2026-12-21',
  };
});

const pack = {
  packId: 'gail-pt-br',
  certCode: 'GAIL',
  certName: 'Google Cloud Generative AI Leader',
  examVersion: '2026.1',
  updatedAt: '2026-12-21',
  examGuideSource: 'public/assets/aistudio/generative_ai_leader_exam_guide_portuguese_38a5cb00.pdf',
  officialExamSections: OFFICIAL_EXAM_SECTIONS,
  territories: TERRITORIES,
  briefings: BRIEFINGS,
  bossRoster: BOSS_ROSTER,
  questions: exportedQuestions,
};

const contentDir = path.join(ROOT, 'content');
fs.mkdirSync(contentDir, { recursive: true });

const packPath = path.join(contentDir, 'gail-pack.json');
fs.writeFileSync(packPath, JSON.stringify(pack, null, 2) + '\n', 'utf8');

// Voice manifest tracks script hashes so only modified lessons need re-recording
const voiceManifest: Record<string, { audioFile: string; terr: string; headline: string; scriptHash: string; updatedAt: string }> = {};
for (const [terrId, b] of Object.entries(BRIEFINGS)) {
  for (const ls of b.lessons) {
    voiceManifest[ls.audioId] = {
      audioFile: `public/audio/schedar/${ls.audioId}.mp3`,
      terr: terrId,
      headline: ls.headline,
      scriptHash: ls.scriptHash,
      updatedAt: pack.updatedAt,
    };
  }
}
const manifestPath = path.join(contentDir, 'voice_manifest.json');
fs.writeFileSync(manifestPath, JSON.stringify(voiceManifest, null, 2) + '\n', 'utf8');

// Summary counts
const bySec: Record<number, number> = {};
const byTerr: Record<string, number> = {};
for (const q of exportedQuestions) {
  bySec[q.sectionNumber] = (bySec[q.sectionNumber] || 0) + 1;
  byTerr[q.terr] = (byTerr[q.terr] || 0) + 1;
}
console.log(`Exported ${exportedQuestions.length} questions -> ${packPath}`);
console.log('By Official Exam Section:', bySec);
console.log('By Territory:', byTerr);
console.log(`Multi-select questions: ${exportedQuestions.filter((q) => q.requiredSelections > 1).map((q) => q.id).join(', ')}`);
console.log(`Voice manifest written -> ${manifestPath} (${Object.keys(voiceManifest).length} briefing lessons tracked)`);
