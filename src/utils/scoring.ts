import {
  AnswerRecord,
  CategoryId,
  ExamSectionNumber,
  ExecutiveStance,
  IslandMedal,
  QuizQuestion,
} from '../types/quiz';
import { CATEGORIES, CATEGORY_MAP, OFFICIAL_EXAM_SECTIONS } from '../data/categories';
import { ALL_QUESTIONS, QUESTION_BY_ID } from '../data/questions';

export function getMultiplierForStreak(streak: number): number {
  if (streak >= 10) return 3.0;
  if (streak >= 7) return 2.5;
  if (streak >= 4) return 2.0;
  if (streak >= 2) return 1.5;
  return 1.0;
}

export function computeIslandMedal(
  accuracyPercent: number,
  answered: number,
  total: number
): IslandMedal {
  if (total === 0 || answered < total) return 'none';
  if (accuracyPercent >= 100) return 'perfect';
  if (accuracyPercent >= 85) return 'gold';
  if (accuracyPercent >= 70) return 'silver';
  if (accuracyPercent >= 50) return 'bronze';
  return 'none';
}

export function evaluateAnswer(
  question: QuizQuestion,
  selectedOptionIds: string[],
  currentStreak: number,
  usedHint: boolean,
  stance: ExecutiveStance = 'standard'
): {
  isCorrect: boolean;
  pointsEarned: number;
  nextStreak: number;
  multiplierApplied: number;
  examSectionWeightPercent: number;
  xpWeightMultiplier: number;
} {
  const categoryInfo = CATEGORY_MAP[question.category];
  const examSectionWeightPercent = categoryInfo?.examSectionWeightPercent ?? 25;
  const xpWeightMultiplier = categoryInfo?.xpWeightMultiplier ?? 1.0;

  const correctIds = question.options
    .filter((opt) => opt.isCorrect)
    .map((opt) => opt.id)
    .sort();

  const chosenSorted = [...selectedOptionIds].sort();

  const isCorrect =
    chosenSorted.length === correctIds.length &&
    chosenSorted.every((id, index) => id === correctIds[index]);

  if (!isCorrect) {
    return {
      isCorrect: false,
      pointsEarned: 0,
      nextStreak: 0,
      multiplierApplied: 1.0,
      examSectionWeightPercent,
      xpWeightMultiplier,
    };
  }

  const nextStreak = currentStreak + 1;
  const multiplier = getMultiplierForStreak(currentStreak);
  const basePoints = question.requiredSelections > 1 ? 150 : 100;
  const hintFactor = usedHint ? 0.7 : 1.0;
  const stanceFactor = stance === 'overclock' ? 1.8 : 1.0;
  const pointsEarned = Math.round(
    basePoints * multiplier * xpWeightMultiplier * hintFactor * stanceFactor
  );

  return {
    isCorrect: true,
    pointsEarned,
    nextStreak,
    multiplierApplied: multiplier,
    examSectionWeightPercent,
    xpWeightMultiplier,
  };
}

export interface MasteryRank {
  title: string;
  subtitle: string;
}

export function getMasteryRank(accuracyPercent: number, totalAnswered: number): MasteryRank {
  if (totalAnswered === 0) {
    return {
      title: 'Explorador Iniciante',
      subtitle: 'Responda às questões para construir sua trilha de domínio.',
    };
  }
  if (accuracyPercent >= 95) {
    return {
      title: 'Mestre em IA Generativa',
      subtitle: 'Domínio excepcional de modelos, agentes, RAG e IA responsável.',
    };
  }
  if (accuracyPercent >= 85) {
    return {
      title: 'Arquiteto de Soluções IA',
      subtitle: 'Excelente compreensão estratégica e técnica do ecossistema.',
    };
  }
  if (accuracyPercent >= 70) {
    return {
      title: 'Especialista em IA Aplicada',
      subtitle: 'Base sólida; revise os pontos de erro para atingir o domínio máximo.',
    };
  }
  if (accuracyPercent >= 50) {
    return {
      title: 'Praticante em Evolução',
      subtitle: 'Bom progresso! Use o modo Revisão de Erros para consolidar os conceitos.',
    };
  }
  return {
    title: 'Aprendiz de IA',
    subtitle: 'Cada erro explicado é um passo de aprendizado. Continue praticando!',
  };
}

export interface CategoryStats {
  categoryId: CategoryId;
  title: string;
  shortTitle: string;
  total: number;
  answered: number;
  correct: number;
  accuracy: number;
  examSectionNumber: ExamSectionNumber;
  examSectionWeightPercent: number;
}

export function computeCategoryStats(
  questionIds: string[],
  answers: AnswerRecord[]
): CategoryStats[] {
  const answerMap = new Map<string, AnswerRecord>();
  for (const ans of answers) {
    answerMap.set(ans.questionId, ans);
  }

  return CATEGORIES.map((cat) => {
    const catQuestions = questionIds.filter((id) => QUESTION_BY_ID[id]?.category === cat.id);
    let answered = 0;
    let correct = 0;

    for (const qId of catQuestions) {
      const ans = answerMap.get(qId);
      if (ans) {
        answered += 1;
        if (ans.isCorrect) correct += 1;
      }
    }

    return {
      categoryId: cat.id,
      title: cat.title,
      shortTitle: cat.shortTitle,
      total: catQuestions.length,
      answered,
      correct,
      accuracy: answered > 0 ? Math.round((correct / answered) * 100) : 0,
      examSectionNumber: cat.examSectionNumber,
      examSectionWeightPercent: cat.examSectionWeightPercent,
    };
  }).filter((stat) => stat.total > 0);
}

export interface ExamSectionScoreBreakdown {
  sectionNumber: ExamSectionNumber;
  title: string;
  weightPercent: number;
  accentHex: string;
  totalQuestions: number;
  answeredQuestions: number;
  correctQuestions: number;
  accuracyPercent: number;
  weightedPointsEarned: number; // out of weightPercent * 10 (e.g., 350 for 35%)
  maxWeightedPoints: number;
}

export interface WeightedExamSimulation {
  totalScaledScore: number; // 0 to 1000
  passingScore: number; // 700
  isPassingReady: boolean;
  sections: ExamSectionScoreBreakdown[];
}

/**
 * Computes the official GAIL exam weighted simulation (0-1000 scale)
 * using the 4 exam guide weights: Section 1 (30%), Section 2 (35%), Section 3 (20%), Section 4 (15%).
 */
export function computeWeightedExamSimulationFromMastered(
  masteredIds: string[]
): WeightedExamSimulation {
  const masteredSet = new Set(masteredIds);

  const sections: ExamSectionScoreBreakdown[] = OFFICIAL_EXAM_SECTIONS.map((sec) => {
    const secQuestions = ALL_QUESTIONS.filter((q) =>
      sec.categoryIds.includes(q.category)
    );
    const totalQuestions = secQuestions.length;
    const correctQuestions = secQuestions.filter((q) => masteredSet.has(q.id)).length;
    const accuracyRatio = totalQuestions > 0 ? correctQuestions / totalQuestions : 0;
    const maxWeightedPoints = sec.weightPercent * 10; // e.g., 30% -> 300 pts
    const weightedPointsEarned = Math.round(accuracyRatio * maxWeightedPoints);

    return {
      sectionNumber: sec.sectionNumber,
      title: sec.title,
      weightPercent: sec.weightPercent,
      accentHex: sec.accentHex,
      totalQuestions,
      answeredQuestions: correctQuestions,
      correctQuestions,
      accuracyPercent: Math.round(accuracyRatio * 100),
      weightedPointsEarned,
      maxWeightedPoints,
    };
  });

  const totalScaledScore = sections.reduce(
    (sum, s) => sum + s.weightedPointsEarned,
    0
  );

  return {
    totalScaledScore,
    passingScore: 700,
    isPassingReady: totalScaledScore >= 700,
    sections,
  };
}

export function computeSessionWeightedExamScore(
  questionIds: string[],
  answers: AnswerRecord[]
): WeightedExamSimulation {
  const answerMap = new Map<string, AnswerRecord>();
  for (const ans of answers) {
    answerMap.set(ans.questionId, ans);
  }

  let activeWeightsSum = 0;

  const rawSections: ExamSectionScoreBreakdown[] = OFFICIAL_EXAM_SECTIONS.map((sec) => {
    const secQuestionIds = questionIds.filter((id) => {
      const q = QUESTION_BY_ID[id];
      return q && sec.categoryIds.includes(q.category);
    });

    const totalQuestions = secQuestionIds.length;
    let answeredQuestions = 0;
    let correctQuestions = 0;

    for (const qId of secQuestionIds) {
      const ans = answerMap.get(qId);
      if (ans) {
        answeredQuestions += 1;
        if (ans.isCorrect) correctQuestions += 1;
      }
    }

    if (answeredQuestions > 0) {
      activeWeightsSum += sec.weightPercent;
    }

    const accuracyRatio = answeredQuestions > 0 ? correctQuestions / answeredQuestions : 0;
    const maxWeightedPoints = sec.weightPercent * 10;
    const weightedPointsEarned = Math.round(accuracyRatio * maxWeightedPoints);

    return {
      sectionNumber: sec.sectionNumber,
      title: sec.title,
      weightPercent: sec.weightPercent,
      accentHex: sec.accentHex,
      totalQuestions,
      answeredQuestions,
      correctQuestions,
      accuracyPercent: Math.round(accuracyRatio * 100),
      weightedPointsEarned,
      maxWeightedPoints,
    };
  });

  const rawEarnedSum = rawSections.reduce((sum, s) => sum + s.weightedPointsEarned, 0);
  const totalScaledScore =
    activeWeightsSum > 0
      ? Math.round((rawEarnedSum / (activeWeightsSum * 10)) * 1000)
      : 0;

  return {
    totalScaledScore,
    passingScore: 700,
    isPassingReady: totalScaledScore >= 700,
    sections: rawSections,
  };
}
