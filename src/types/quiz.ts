export type CategoryId =
  | 'fundamentos'
  | 'modelos'
  | 'prompts_workspace'
  | 'rag_embasamento'
  | 'agentes'
  | 'cloud_mlops'
  | 'etica_seguranca';

export type CertificationScenarioId =
  | 'gail'
  | 'cdl'
  | 'ace'
  | 'pca'
  | 'pmle'
  | 'pde'
  | 'pcse';

export type ExamSectionNumber = 1 | 2 | 3 | 4;

export type MasterAnimationType =
  | 'ml_lifecycle'
  | 'model_pantheon'
  | 'prompt_temperature'
  | 'rag_pipeline'
  | 'agent_architecture'
  | 'cloud_tpu_stack'
  | 'saif_shield';

export interface MasterBriefingSlide {
  id: string;
  headline: string;
  spokenNarration: string;
  visualRule: string;
  examKeywords: string[];
}

export interface MasterBriefing {
  masterTitle: string;
  animationType: MasterAnimationType;
  introQuote: string;
  goldenRules: string[];
  slides: MasterBriefingSlide[];
}

export interface CategoryInfo {
  id: CategoryId;
  islandNumber: number;
  islandName: string;
  title: string;
  shortTitle: string;
  description: string;
  bossName: string;
  bossTitle: string;
  bossTagline: string;
  accentHex: string;
  mapCoords: { x: number; y: number };
  examSectionNumber: ExamSectionNumber;
  examSectionTitle: string;
  examSectionWeightPercent: number; // 30, 35, 20, or 15
  xpWeightMultiplier: number; // 1.30, 1.35, 1.20, or 1.15
  masterBriefing: MasterBriefing;
}

export interface QuestionOption {
  id: string;
  text: string;
  isCorrect: boolean;
  wrongReason?: string;
}

export interface QuizQuestion {
  id: string;
  category: CategoryId;
  prompt: string;
  requiredSelections: number; // 1 for single choice, 2 for multi-select
  options: QuestionOption[];
  pedagogicalExplanation: string;
  hint: string;
}

export type GameMode = 'full' | 'category' | 'review';
export type GameScreen = 'home' | 'playing' | 'summary';

export type CombatResolutionType =
  | 'boss_hit'
  | 'shield_blocked'
  | 'heart_lost'
  | 'tactical_recharge';

export interface AnswerRecord {
  questionId: string;
  selectedOptionIds: string[];
  isCorrect: boolean;
  pointsEarned: number;
  usedHint: boolean;
  combatOutcome?: CombatResolutionType;
}

export interface SavedGameState {
  mode: GameMode;
  selectedCategory: CategoryId | null;
  questionIds: string[];
  currentIndex: number;
  score: number;
  streak: number;
  bestStreak: number;
  hearts: number;
  shields: number;
  rechargesUsed: number;
  answers: AnswerRecord[];
  missedQuestionIds: string[];
  completedAt: number | null;
}

export interface OfficialCertificateAttachment {
  fileName: string;
  mimeType: string;
  fileDataUrl: string;
  credentialUrl?: string;
  examPassDate?: string;
  uploadedAt: number;
}

export type CommanderAvatarId =
  | 'paladino_neural'
  | 'arquiteta_quantica'
  | 'mago_prompts'
  | 'estrategista_vertex'
  | 'guardia_saif'
  | 'engenheiro_tensor';

export interface PlayerProfile {
  playerId: string;
  playerName: string;
  teamRole?: string;
  avatarId: CommanderAvatarId;
  isMestreGail: boolean;
  mestreGailAwardedAt?: number;
  highestWeightedScore: number;
  bestXpScore: number;
  conqueredIslandsCount: number;
  masteredQuestionsCount: number;
  officialCertificate?: OfficialCertificateAttachment | null;
  updatedAt: number;
}

export interface TeamMemberRecord {
  playerId: string;
  playerName: string;
  teamRole: string;
  avatarId?: CommanderAvatarId;
  rankTitle: string; // e.g. "Comandante Nome" or "Mestre GAIL Nome"
  isMestreGail: boolean;
  highestWeightedScore: number; // 0 - 1000
  bestXpScore: number;
  conqueredIslandsCount: number;
  masteredQuestionsCount: number;
  hasOfficialCertificate: boolean;
  officialCertificate?: OfficialCertificateAttachment | null;
  updatedAt: number;
}
