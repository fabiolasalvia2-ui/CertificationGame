import { QUESTIONS_PART_1 } from './questionsPart1';
import { QUESTIONS_PART_2 } from './questionsPart2';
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
