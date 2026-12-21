import { OFFICIAL_EXAM_SECTIONS } from '../data/categories';
import { ALL_QUESTIONS, QUESTION_BY_ID } from '../data/questions';
import {
  BoardroomTickerEvent,
  CategoryId,
  ExecutiveStance,
  QuizQuestion,
  WarRoomDelta,
  WarRoomMeterKey,
  WarRoomMeters,
} from '../types/quiz';

export const INITIAL_WAR_ROOM_METERS: WarRoomMeters = {
  ethics: 68,
  finops: 68,
  velocity: 68,
  accuracy: 68,
};

export interface WarRoomMeterMeta {
  key: WarRoomMeterKey;
  label: string;
  shortLabel: string;
  subtitle: string;
  accentHex: string;
}

export const WAR_ROOM_METER_LIST: WarRoomMeterMeta[] = [
  {
    key: 'ethics',
    label: 'Ética & SAIF',
    shortLabel: 'SAIF',
    subtitle: 'Governança, segurança e mitigação de viés',
    accentHex: '#2DD4BF',
  },
  {
    key: 'finops',
    label: 'FinOps & Escala',
    shortLabel: 'FinOps',
    subtitle: 'Eficiência de custos, infra e ROI Cloud',
    accentHex: '#F59E0B',
  },
  {
    key: 'velocity',
    label: 'Velocidade & Agentes',
    shortLabel: 'Entrega',
    subtitle: 'Produtividade, prompts e automação',
    accentHex: '#38BDF8',
  },
  {
    key: 'accuracy',
    label: 'Precisão & Verdade',
    shortLabel: 'Precisão',
    subtitle: 'RAG, grounding e zero alucinação',
    accentHex: '#34D399',
  },
];

export interface CrisisProfile {
  primaryMeter: WarRoomMeterKey;
  secondaryMeter: WarRoomMeterKey;
  departmentTag: string;
  urgencyLevel: 'ALTA' | 'CRÍTICA' | 'ESTRATÉGICA';
  incidentCode: string;
}

const CATEGORY_CRISIS_DEFAULTS: Record<
  CategoryId,
  { primary: WarRoomMeterKey; secondary: WarRoomMeterKey; department: string }
> = {
  fundamentos: { primary: 'accuracy', secondary: 'finops', department: 'ENGENHARIA DE DADOS' },
  modelos: { primary: 'accuracy', secondary: 'velocity', department: 'ARQUITETURA DE MODELOS' },
  prompts_workspace: { primary: 'velocity', secondary: 'accuracy', department: 'PRODUTIVIDADE & UX' },
  rag_embasamento: { primary: 'accuracy', secondary: 'finops', department: 'CONHECIMENTO CORPORATIVO' },
  agentes: { primary: 'velocity', secondary: 'finops', department: 'OPERAÇÕES AUTÔNOMAS' },
  cloud_mlops: { primary: 'finops', secondary: 'velocity', department: 'CLOUD & MLOPS' },
  etica_seguranca: { primary: 'ethics', secondary: 'accuracy', department: 'CISO & COMPLIANCE SAIF' },
};

export function getCrisisProfileForQuestion(
  question: QuizQuestion,
  turnIndex: number
): CrisisProfile {
  const defaults = CATEGORY_CRISIS_DEFAULTS[question.category];
  const lower = question.prompt.toLowerCase();

  let primaryMeter = defaults.primary;
  let secondaryMeter = defaults.secondary;
  let departmentTag = defaults.department;

  if (
    lower.includes('custo') ||
    lower.includes('orçamento') ||
    lower.includes('retreinar') ||
    lower.includes('infraestrutura') ||
    lower.includes('tpu')
  ) {
    primaryMeter = 'finops';
    departmentTag = 'FINOPS & INFRAESTRUTURA';
  } else if (
    lower.includes('viés') ||
    lower.includes('privacidade') ||
    lower.includes('segurança') ||
    lower.includes('explicá') ||
    lower.includes('saif') ||
    lower.includes('humano')
  ) {
    primaryMeter = 'ethics';
    departmentTag = 'CISO & IA RESPONSÁVEL';
  } else if (
    lower.includes('alucina') ||
    lower.includes('atualizad') ||
    lower.includes('fontes') ||
    lower.includes('precis')
  ) {
    primaryMeter = 'accuracy';
    departmentTag = 'CONFIABILIDADE & GROUNDING';
  }

  if (secondaryMeter === primaryMeter) {
    secondaryMeter = primaryMeter === 'accuracy' ? 'ethics' : 'accuracy';
  }

  const urgencyLevel: CrisisProfile['urgencyLevel'] =
    question.requiredSelections > 1
      ? 'CRÍTICA'
      : question.category === 'etica_seguranca' || question.category === 'rag_embasamento'
      ? 'CRÍTICA'
      : turnIndex % 3 === 0
      ? 'ESTRATÉGICA'
      : 'ALTA';

  return {
    primaryMeter,
    secondaryMeter,
    departmentTag,
    urgencyLevel,
    incidentCode: `INC-${String(turnIndex + 1).padStart(2, '0')}`,
  };
}

function clampMeter(val: number): number {
  return Math.max(0, Math.min(100, Math.round(val)));
}

export function resolveWarRoomTurn(params: {
  question: QuizQuestion;
  turnIndex: number;
  monsterName: string;
  isCorrect: boolean;
  shieldBlocked: boolean;
  stance: ExecutiveStance;
  currentMeters: WarRoomMeters;
}): {
  nextMeters: WarRoomMeters;
  delta: WarRoomDelta;
  tickerEvent: BoardroomTickerEvent;
  crisisWarningMeter: WarRoomMeterKey | null;
} {
  const { question, turnIndex, monsterName, isCorrect, shieldBlocked, stance, currentMeters } =
    params;
  const profile = getCrisisProfileForQuestion(question, turnIndex);
  const delta: WarRoomDelta = { ethics: 0, finops: 0, velocity: 0, accuracy: 0 };

  const primaryLabel =
    WAR_ROOM_METER_LIST.find((m) => m.key === profile.primaryMeter)?.shortLabel ?? 'Operação';
  const secondaryLabel =
    WAR_ROOM_METER_LIST.find((m) => m.key === profile.secondaryMeter)?.shortLabel ?? 'Cloud';

  let severity: BoardroomTickerEvent['severity'] = 'positive';
  let headline = '';
  let impactSummary = '';

  if (isCorrect) {
    const primaryGain = stance === 'overclock' ? 11 : 6;
    const secondaryGain = stance === 'overclock' ? 5 : 3;
    delta[profile.primaryMeter] = primaryGain;
    delta[profile.secondaryMeter] = secondaryGain;

    severity = 'positive';
    headline =
      stance === 'overclock'
        ? `DIRETORIA APLAUDE: Assinatura Executiva neutralizou ${monsterName} com impacto máximo!`
        : `INCIDENTE RESOLVIDO: ${monsterName} contido pelo departamento de ${profile.departmentTag}.`;
    impactSummary = `+${primaryGain}% ${primaryLabel} · +${secondaryGain}% ${secondaryLabel}`;
  } else if (shieldBlocked) {
    severity = 'shield';
    headline = `CONTENÇÃO AEGIS: Escudo corporativo absorveu o impacto de ${monsterName} sem perdas nos KPIs.`;
    impactSummary = `KPIs protegidos (0% queda)`;
  } else {
    const primaryLoss = stance === 'overclock' ? -18 : -11;
    const secondaryLoss = stance === 'overclock' ? -7 : -4;
    delta[profile.primaryMeter] = primaryLoss;
    delta[profile.secondaryMeter] = secondaryLoss;

    severity = stance === 'overclock' ? 'critical' : 'warning';
    headline =
      stance === 'overclock'
        ? `ALERTA C-LEVEL: Assinatura Executiva falhou contra ${monsterName} — auditoria acionada!`
        : `IMPACTO NA OPERAÇÃO: ${monsterName} comprometeu ${profile.departmentTag}.`;
    impactSummary = `${primaryLoss}% ${primaryLabel} · ${secondaryLoss}% ${secondaryLabel}`;
  }

  const nextMeters: WarRoomMeters = {
    ethics: clampMeter(currentMeters.ethics + delta.ethics),
    finops: clampMeter(currentMeters.finops + delta.finops),
    velocity: clampMeter(currentMeters.velocity + delta.velocity),
    accuracy: clampMeter(currentMeters.accuracy + delta.accuracy),
  };

  let crisisWarningMeter: WarRoomMeterKey | null = null;
  for (const key of ['ethics', 'finops', 'velocity', 'accuracy'] as WarRoomMeterKey[]) {
    if (nextMeters[key] <= 38) {
      crisisWarningMeter = key;
      break;
    }
  }

  const tickerEvent: BoardroomTickerEvent = {
    id: `${question.id}_${Date.now()}`,
    timestamp: Date.now(),
    severity: crisisWarningMeter && !isCorrect ? 'critical' : severity,
    headline,
    impactSummary,
    questionId: question.id,
  };

  return {
    nextMeters,
    delta,
    tickerEvent,
    crisisWarningMeter,
  };
}

export function computeWarRoomAverage(meters: WarRoomMeters): number {
  return Math.round((meters.ethics + meters.finops + meters.velocity + meters.accuracy) / 4);
}

export interface BoardroomVerdict {
  tier: 'diamond' | 'gold' | 'silver' | 'critical';
  badge: string;
  title: string;
  executiveSummary: string;
  accentHex: string;
}

export function computeBoardroomVerdict(
  meters: WarRoomMeters,
  weightedScore: number
): BoardroomVerdict {
  const avg = computeWarRoomAverage(meters);
  const lowest = Math.min(meters.ethics, meters.finops, meters.velocity, meters.accuracy);

  if (weightedScore >= 850 && avg >= 80 && lowest >= 55) {
    return {
      tier: 'diamond',
      badge: 'SELO DIAMANTE · C-LEVEL READY',
      title: 'Aprovado com Distinção em Auditoria Global',
      executiveSummary:
        'Conselho e CISO aprovaram sua estratégia de IA Generativa: equilíbrio exemplar entre governança SAIF, FinOps, agilidade e precisão técnica.',
      accentHex: '#34D399',
    };
  }
  if (weightedScore >= 700 && avg >= 65 && lowest >= 40) {
    return {
      tier: 'gold',
      badge: 'SELO OURO · OPERAÇÃO RESILIENTE',
      title: 'Liderança Aprovada para Escala em Produção',
      executiveSummary:
        'Sua tomada de decisão superou a meta oficial de 700 pontos e manteve os 4 pilares corporativos saudáveis durante as crises.',
      accentHex: '#F59E0B',
    };
  }
  if (weightedScore >= 550 && lowest >= 30) {
    return {
      tier: 'silver',
      badge: 'SELO PRATA · APROVADO COM RESSALVAS',
      title: 'Operação Estável — Reforce os Pilares Críticos',
      executiveSummary:
        'A empresa manteve continuidade operacional, mas alguns incidentes drenaram seus indicadores. Revise os erros e as pílulas de áudio antes da prova!',
      accentHex: '#38BDF8',
    };
  }
  return {
    tier: 'critical',
    badge: 'ALERTA VERMELHO · AUDITORIA REQUERIDA',
    title: 'Crise de Governança Detectada no War Room',
    executiveSummary:
      'Decisões incorretas expuseram a empresa a riscos críticos de alucinação, custo ou compliance. Use a Arena de Revanche e as Âncoras Sonoras para virar o jogo!',
    accentHex: '#F43F5E',
  };
}

// Deterministic PRNG for Daily Raid (same 5 questions for all 5 testers on the same date)
function hashDateSeed(dateKey: string): number {
  let h = 2166136261;
  for (let i = 0; i < dateKey.length; i += 1) {
    h ^= dateKey.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

export function getTodayDateKey(): string {
  const now = new Date();
  const y = now.getFullYear();
  const m = String(now.getMonth() + 1).padStart(2, '0');
  const d = String(now.getDate()).padStart(2, '0');
  return `${y}-${m}-${d}`;
}

export function getDailyRaidQuestionIds(dateKey = getTodayDateKey()): string[] {
  let seed = hashDateSeed(`gail_war_room_daily_${dateKey}`);
  const nextRand = () => {
    seed = (Math.imul(1664525, seed) + 1013904223) >>> 0;
    return seed / 4294967296;
  };

  // Pick 1 from each of the 4 official exam sections + 1 extra from Section 2 (highest weight 35%)
  const sectionTargets = [1, 2, 2, 3, 4] as const;
  const chosen = new Set<string>();
  const result: string[] = [];

  for (const secNum of sectionTargets) {
    const sec = OFFICIAL_EXAM_SECTIONS.find((s) => s.sectionNumber === secNum);
    if (!sec) continue;
    const pool = ALL_QUESTIONS.filter(
      (q) => sec.categoryIds.includes(q.category) && !chosen.has(q.id)
    );
    if (pool.length === 0) continue;
    const pick = pool[Math.floor(nextRand() * pool.length)];
    chosen.add(pick.id);
    result.push(pick.id);
  }

  return result;
}

/**
 * Builds an official-proportion 45-question GAIL Exam simulation:
 * Section 1 (30% -> 14), Section 2 (35% -> 16), Section 3 (20% -> 9), Section 4 (15% -> 6) = 45.
 */
export function buildOfficialExamQuestionIds(): string[] {
  const quotas: Record<number, number> = { 1: 14, 2: 16, 3: 9, 4: 6 };
  const selected: string[] = [];

  const shuffle = <T,>(arr: T[]): T[] => {
    const copy = [...arr];
    for (let i = copy.length - 1; i > 0; i -= 1) {
      const j = Math.floor(Math.random() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
  };

  for (const sec of OFFICIAL_EXAM_SECTIONS) {
    const count = quotas[sec.sectionNumber] ?? 10;
    const pool = shuffle(
      ALL_QUESTIONS.filter((q) => sec.categoryIds.includes(q.category)).map((q) => q.id)
    );
    selected.push(...pool.slice(0, count));
  }

  return shuffle(selected.filter((id) => Boolean(QUESTION_BY_ID[id])));
}
