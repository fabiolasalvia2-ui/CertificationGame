import { QUESTIONS_PART_1 } from './questionsPart1';
import { QUESTIONS_PART_2 } from './questionsPart2';
import { CATEGORIES } from './categories';
import { CategoryId, QuizQuestion } from '../types/quiz';

export const ALL_QUESTIONS: QuizQuestion[] = [...QUESTIONS_PART_1, ...QUESTIONS_PART_2];

export const QUESTION_BY_ID: Record<string, QuizQuestion> = ALL_QUESTIONS.reduce(
  (acc, question) => {
    acc[question.id] = question;
    return acc;
  },
  {} as Record<string, QuizQuestion>
);

export function getQuestionsByCategory(categoryId: CategoryId): QuizQuestion[] {
  return ALL_QUESTIONS.filter((q) => q.category === categoryId);
}

/**
 * Returns all 88 question IDs strictly ordered by Island 01 -> Island 07
 * so Campaign Mode progresses smoothly from Boss 1 to Boss 7 without jumping islands.
 */
export function getCampaignOrderedQuestionIds(): string[] {
  return CATEGORIES.flatMap((cat) =>
    getQuestionsByCategory(cat.id).map((q) => q.id)
  );
}
