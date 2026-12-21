import { useEffect, useMemo, useState } from 'react';
import {
  ArrowRight,
  BookOpen,
  CheckCircle2,
  Flame,
  Heart,
  Lightbulb,
  Map,
  RefreshCw,
  Shield,
  Sparkles,
  Swords,
  Volume2,
  VolumeX,
  XCircle,
  Zap,
} from 'lucide-react';
import { CATEGORIES, CATEGORY_MAP } from '../data/categories';
import { QUESTION_BY_ID } from '../data/questions';
import {
  AnswerRecord,
  CategoryId,
  CombatResolutionType,
  CommanderAvatarId,
  GameMode,
  QuizQuestion,
} from '../types/quiz';
import {
  computeCategoryStats,
  evaluateAnswer,
  getMultiplierForStreak,
} from '../utils/scoring';
import { playFeedbackSound } from '../utils/sound';
import { getMonsterForQuestion } from '../utils/questionMonsters';
import { getVisualMnemonicForQuestion } from '../utils/visualMnemonics';
import { BossIllustration, ExplorerAvatar } from './BossIllustration';
import { HighlightedPrompt } from './HighlightedPrompt';
import { MasterBriefingCutscene } from './MasterBriefingCutscene';
import { QuestionMonsterEncounter } from './QuestionMonsterEncounter';
import { VisualMemoryAnchor } from './VisualMemoryAnchor';

interface GameViewProps {
  mode: GameMode;
  questionIds: string[];
  currentIndex: number;
  score: number;
  streak: number;
  hearts: number;
  shields: number;
  rechargesUsed: number;
  answers: AnswerRecord[];
  muted: boolean;
  playerName: string;
  avatarId: CommanderAvatarId;
  isMestreGail: boolean;
  onToggleMuted: () => void;
  onOpenGrimoire: () => void;
  onSubmitAnswer: (
    record: AnswerRecord,
    nextStreak: number,
    nextHearts: number,
    nextShields: number,
    nextRecharges: number
  ) => void;
  onNextQuestion: () => void;
  onPauseAndExit: () => void;
}

const OPTION_LETTERS = ['A', 'B', 'C', 'D', 'E'];
const ARENA_BG_PATH = '/src/assets/images/gail_battle_arena_stage_1796239377129.jpg';

export function GameView({
  mode,
  questionIds,
  currentIndex,
  score,
  streak,
  hearts,
  shields,
  rechargesUsed,
  answers,
  muted,
  playerName,
  avatarId,
  isMestreGail,
  onToggleMuted,
  onOpenGrimoire,
  onSubmitAnswer,
  onNextQuestion,
  onPauseAndExit,
}: GameViewProps) {
  const questionId = questionIds[currentIndex];
  const question: QuizQuestion | undefined = QUESTION_BY_ID[questionId];

  const [selectedIds, setSelectedIds] = useState<string[]>([]);
  const [usedHint, setUsedHint] = useState(false);
  const [submittedRecord, setSubmittedRecord] = useState<AnswerRecord | null>(null);
  const [pointsAwardedDelta, setPointsAwardedDelta] = useState<number>(0);
  const [fxPhase, setFxPhase] = useState<
    'idle' | 'hero_strike' | 'boss_counter' | 'shield_parry'
  >('idle');
  const [combatBanner, setCombatBanner] = useState<{
    type: CombatResolutionType;
    text: string;
  } | null>(null);

  // Track which Island Master Briefings have been presented in this run
  const [briefedCategories, setBriefedCategories] = useState<CategoryId[]>([]);
  const [showMasterCutscene, setShowMasterCutscene] = useState<boolean>(true);

  useEffect(() => {
    const existing = answers.find((a) => a.questionId === questionId);
    if (existing) {
      setSelectedIds(existing.selectedOptionIds);
      setUsedHint(existing.usedHint);
      setSubmittedRecord(existing);
      setPointsAwardedDelta(existing.pointsEarned);
      setCombatBanner(null);
      setFxPhase('idle');
    } else {
      setSelectedIds([]);
      setUsedHint(false);
      setSubmittedRecord(null);
      setPointsAwardedDelta(0);
      setCombatBanner(null);
      setFxPhase('idle');
    }
  }, [questionId, currentIndex, answers]);

  const totalQuestions = questionIds.length;
  const correctCount = answers.filter((a) => a.isCorrect).length;
  const currentMultiplier = getMultiplierForStreak(streak);
  const categoryStats = useMemo(
    () => computeCategoryStats(questionIds, answers),
    [questionIds, answers]
  );

  const currentCategory = question?.category ?? 'fundamentos';
  const categoryInfo = CATEGORY_MAP[currentCategory];

  const islandQuestionIds = useMemo(
    () =>
      questionIds.filter((id) => QUESTION_BY_ID[id]?.category === currentCategory),
    [questionIds, currentCategory]
  );

  const islandAnsweredCount = useMemo(
    () =>
      answers.filter(
        (a) => QUESTION_BY_ID[a.questionId]?.category === currentCategory
      ).length,
    [answers, currentCategory]
  );

  // Automatically trigger Mestre Orion cutscene at the start of any new island phase
  useEffect(() => {
    if (!briefedCategories.includes(currentCategory) && islandAnsweredCount === 0) {
      setShowMasterCutscene(true);
    }
  }, [currentCategory, briefedCategories, islandAnsweredCount]);

  const handleCloseMasterCutscene = () => {
    if (!briefedCategories.includes(currentCategory)) {
      setBriefedCategories((prev) => [...prev, currentCategory]);
    }
    setShowMasterCutscene(false);
  };

  const bossMaxHp = Math.max(100, islandQuestionIds.length * 100);
  const bossRemainingHp = Math.max(
    0,
    (islandQuestionIds.length - islandAnsweredCount) * 100
  );
  const bossHpPercent = Math.round((bossRemainingHp / bossMaxHp) * 100);

  const isMultiSelect = (question?.requiredSelections ?? 1) > 1;
  const canSubmit =
    Boolean(question) &&
    !submittedRecord &&
    selectedIds.length === (question?.requiredSelections ?? 1);

  const visualMnemonic = useMemo(
    () => (question ? getVisualMnemonicForQuestion(question) : null),
    [question]
  );

  const questionMonster = useMemo(
    () => (question ? getMonsterForQuestion(question, currentIndex) : null),
    [question, currentIndex]
  );

  const handleSelectOption = (optionId: string) => {
    if (!question || submittedRecord) return;

    if (question.requiredSelections === 1) {
      setSelectedIds([optionId]);
      return;
    }

    setSelectedIds((prev) => {
      if (prev.includes(optionId)) {
        return prev.filter((id) => id !== optionId);
      }
      if (prev.length >= question.requiredSelections) {
        return [...prev.slice(1), optionId];
      }
      return [...prev, optionId];
    });
  };

  const handleConfirm = () => {
    if (!question || !canSubmit || !questionMonster) return;

    const result = evaluateAnswer(question, selectedIds, streak, usedHint);

    let nextHearts = hearts;
    let nextShields = shields;
    let nextStreak = result.nextStreak;
    let nextRecharges = rechargesUsed;
    let outcome: CombatResolutionType = 'boss_hit';
    let bannerText = `CRIATURA DESTRUÍDA! ${questionMonster.name} foi estilhaçado com ${questionMonster.finisherMoveName}!`;

    if (result.isCorrect) {
      setFxPhase('hero_strike');
      if (nextStreak > 0 && nextStreak % 3 === 0 && shields < 2) {
        nextShields = shields + 1;
        bannerText = `${questionMonster.name} ANIQUILADO + Novo Escudo Aegis Forjado!`;
      }
      playFeedbackSound('correct', muted);
    } else {
      if (shields > 0) {
        setFxPhase('shield_parry');
        nextShields = shields - 1;
        nextStreak = streak;
        outcome = 'shield_blocked';
        bannerText = `ESCUDO AÉGIS! O ataque de ${questionMonster.name} foi refletido e seu combo foi salvo!`;
        playFeedbackSound('shield', muted);
      } else if (hearts > 1) {
        setFxPhase('boss_counter');
        nextHearts = hearts - 1;
        nextStreak = 0;
        outcome = 'heart_lost';
        bannerText = `${questionMonster.name} contra-atacou! Você perdeu 1 Coração — veja o ponto fraco dele abaixo!`;
        playFeedbackSound('wrong', muted);
      } else {
        setFxPhase('boss_counter');
        nextHearts = 3;
        nextShields = 1;
        nextStreak = 0;
        nextRecharges = rechargesUsed + 1;
        outcome = 'tactical_recharge';
        bannerText = `FÊNIX GAIL ATIVADA! Seus 3 Corações e 1 Escudo renasceram para você concluir a missão!`;
        playFeedbackSound('wrong', muted);
      }
    }

    const record: AnswerRecord = {
      questionId: question.id,
      selectedOptionIds: selectedIds,
      isCorrect: result.isCorrect,
      pointsEarned: result.pointsEarned,
      usedHint,
      combatOutcome: outcome,
    };

    setSubmittedRecord(record);
    setPointsAwardedDelta(result.pointsEarned);
    setCombatBanner({ type: outcome, text: bannerText });
    onSubmitAnswer(record, nextStreak, nextHearts, nextShields, nextRecharges);
  };

  const handleAdvance = () => {
    if (currentIndex + 1 >= totalQuestions) {
      playFeedbackSound('complete', muted);
    }
    onNextQuestion();
  };

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (!question || e.metaKey || e.ctrlKey || e.altKey) return;

      if (e.key >= '1' && e.key <= '5') {
        const idx = Number(e.key) - 1;
        const opt = question.options[idx];
        if (opt && !submittedRecord) {
          e.preventDefault();
          handleSelectOption(opt.id);
        }
      } else if (e.key === 'Enter') {
        if (!submittedRecord && canSubmit) {
          e.preventDefault();
          handleConfirm();
        } else if (submittedRecord) {
          e.preventDefault();
          handleAdvance();
        }
      }
    };

    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  });

  if (!question) {
    return null;
  }

  const correctOptions = question.options.filter((o) => o.isCorrect);
  const wrongChosenOptions = question.options.filter(
    (o) => submittedRecord?.selectedOptionIds.includes(o.id) && !o.isCorrect
  );
  const missedCorrectOptions = question.options.filter(
    (o) => o.isCorrect && !submittedRecord?.selectedOptionIds.includes(o.id)
  );

  const streakProgressToShield = streak % 3;

  return (
    <main
      className={`mx-auto max-w-[1140px] px-4 sm:px-6 py-5 space-y-5 ${
        fxPhase === 'boss_counter' ? 'animate-screen-shake' : ''
      }`}
    >
      {/* Compact Game Stage Arcade HUD Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-slate-800 bg-slate-900/95 px-4 py-2.5 text-slate-200 shadow-lg">
        {/* Left: Mini Island Progression Nodes */}
        <div className="flex items-center gap-2">
          <div className="hidden sm:flex items-center gap-1.5 mr-2">
            {CATEGORIES.map((cat) => {
              const stat = categoryStats.find((s) => s.categoryId === cat.id);
              const isCurrent = cat.id === currentCategory;
              const isDone = stat && stat.answered === stat.total && stat.total > 0;
              return (
                <div
                  key={cat.id}
                  title={`Ilha 0${cat.islandNumber}: ${cat.islandName}`}
                  className={`flex h-7 w-7 items-center justify-center rounded-lg font-mono text-xs font-extrabold transition-all ${
                    isCurrent
                      ? 'bg-amber-400 text-slate-950 ring-2 ring-amber-300 scale-110'
                      : isDone
                      ? 'bg-emerald-500/30 border border-emerald-400 text-emerald-300'
                      : 'bg-slate-800 text-slate-400'
                  }`}
                >
                  {isDone ? '★' : `0${cat.islandNumber}`}
                </div>
              );
            })}
          </div>

          <div className="flex flex-wrap items-center gap-2 text-xs sm:text-sm">
            <span className="font-bold text-amber-400">{categoryInfo.islandName}</span>
            <span className="rounded-lg bg-sky-500/20 border border-sky-400/40 px-2 py-0.5 font-mono text-[11px] font-bold text-sky-300">
              Seção {categoryInfo.examSectionNumber} · {categoryInfo.examSectionWeightPercent}% da Prova ({categoryInfo.xpWeightMultiplier.toFixed(2)}x XP)
            </span>
            <span aria-hidden="true">·</span>
            <span className="font-mono font-bold text-sky-300 tabular-nums">
              Turno {currentIndex + 1}/{totalQuestions}
            </span>
            <span aria-hidden="true">·</span>
            <span className="font-mono text-emerald-400 tabular-nums">
              {correctCount} vitórias
            </span>
          </div>
        </div>

        {/* Right: Utility Buttons */}
        <div className="flex items-center gap-2 shrink-0">
          <button
            type="button"
            onClick={() => setShowMasterCutscene((prev) => !prev)}
            className={`inline-flex items-center gap-1.5 rounded-xl border px-3 py-1.5 text-xs font-extrabold transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              showMasterCutscene
                ? 'border-sky-400 bg-sky-400 text-slate-950'
                : 'border-sky-400/60 bg-sky-500/20 text-sky-300 hover:bg-sky-500/30'
            }`}
          >
            <Sparkles className="h-3.5 w-3.5" />
            {showMasterCutscene ? 'Fechar Mestre' : 'Mestre da IA (Áudio)'}
          </button>

          <button
            type="button"
            onClick={onOpenGrimoire}
            className="inline-flex items-center gap-1.5 rounded-xl border border-amber-400/50 bg-amber-400/15 px-3 py-1.5 text-xs font-bold text-amber-300 hover:bg-amber-400/25 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
          >
            <BookOpen className="h-3.5 w-3.5" />
            Grimório
          </button>

          <button
            type="button"
            onClick={onToggleMuted}
            aria-label={muted ? 'Ativar sons' : 'Silenciar sons'}
            className="inline-flex items-center gap-1.5 rounded-xl border border-slate-700 bg-slate-800 px-3 py-1.5 text-xs font-semibold text-slate-200 hover:bg-slate-700 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
          >
            {muted ? (
              <VolumeX className="h-3.5 w-3.5" />
            ) : (
              <Volume2 className="h-3.5 w-3.5 text-sky-400" />
            )}
            {muted ? 'Mudo' : 'Som FX'}
          </button>

          <button
            type="button"
            onClick={onPauseAndExit}
            className="inline-flex items-center gap-1.5 rounded-xl border border-slate-700 bg-slate-800 px-3 py-1.5 text-xs font-semibold text-slate-200 hover:bg-slate-700 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
          >
            <Map className="h-3.5 w-3.5 text-amber-400" />
            Mapa
          </button>
        </div>
      </div>

      {/* MESTRE DA IA (MESTRE ORION) AUDIO & ANIMATED HOLOGRAM CUTSCENE AT START OF EACH STAGE */}
      {showMasterCutscene && (
        <MasterBriefingCutscene
          category={categoryInfo}
          questionCountInPhase={islandQuestionIds.length}
          muted={muted}
          commanderName={playerName}
          onStartCombat={handleCloseMasterCutscene}
        />
      )}

      {/* FULL-WIDTH CINEMATIC RPG BATTLE ARENA STAGE */}
      <section
        aria-label="Palco de Duelo GAIL"
        className={`relative overflow-hidden rounded-2xl border-2 shadow-2xl transition-all duration-300 ${
          fxPhase === 'hero_strike'
            ? 'border-emerald-400 ring-4 ring-emerald-500/30'
            : fxPhase === 'boss_counter'
            ? 'border-rose-500 ring-4 ring-rose-500/30'
            : fxPhase === 'shield_parry'
            ? 'border-sky-400 ring-4 ring-sky-400/30'
            : 'border-amber-400/40'
        }`}
      >
        {/* Illustrated Arena Backdrop */}
        <div className="absolute inset-0 bg-slate-950">
          <img
            src={ARENA_BG_PATH}
            alt="Templo de Duelo GAIL"
            referrerPolicy="no-referrer"
            className="h-full w-full object-cover opacity-55"
          />
          <div className="absolute inset-0 bg-gradient-to-r from-slate-950/90 via-slate-950/55 to-slate-950/90" />
          <div className="absolute inset-0 bg-gradient-to-t from-slate-950 via-transparent to-slate-950/60" />
        </div>

        {/* Visual Combat Beam SVG Effect on Answer Submission */}
        {fxPhase === 'hero_strike' && (
          <svg
            viewBox="0 0 800 180"
            className="pointer-events-none absolute inset-0 h-full w-full z-10"
          >
            <defs>
              <linearGradient id="heroBeam" x1="0%" y1="50%" x2="100%" y2="50%">
                <stop offset="0%" stopColor="#38BDF8" stopOpacity="0" />
                <stop offset="40%" stopColor="#38BDF8" stopOpacity="0.9" />
                <stop offset="80%" stopColor="#FBBF24" stopOpacity="1" />
                <stop offset="100%" stopColor="#10B981" stopOpacity="0" />
              </linearGradient>
            </defs>
            <path
              d="M 160 90 Q 400 35 650 90"
              fill="none"
              stroke="url(#heroBeam)"
              strokeWidth="12"
              strokeLinecap="round"
            />
            <circle cx="640" cy="90" r="38" fill="#FBBF24" fillOpacity="0.4" />
            <circle cx="640" cy="90" r="18" fill="#FFFFFF" fillOpacity="0.9" />
          </svg>
        )}

        {fxPhase === 'boss_counter' && (
          <svg
            viewBox="0 0 800 180"
            className="pointer-events-none absolute inset-0 h-full w-full z-10"
          >
            <path
              d="M 640 90 L 480 60 L 510 110 L 340 70 L 370 115 L 170 90"
              fill="none"
              stroke="#F43F5E"
              strokeWidth="9"
              strokeLinecap="round"
            />
            <circle cx="170" cy="90" r="34" fill="#F43F5E" fillOpacity="0.45" />
          </svg>
        )}

        {fxPhase === 'shield_parry' && (
          <svg
            viewBox="0 0 800 180"
            className="pointer-events-none absolute inset-0 h-full w-full z-10"
          >
            <path
              d="M 250 35 Q 295 90 250 145"
              fill="none"
              stroke="#38BDF8"
              strokeWidth="12"
              strokeLinecap="round"
            />
            <circle cx="265" cy="90" r="40" fill="#38BDF8" fillOpacity="0.3" />
          </svg>
        )}

        {/* Fighter Platforms Content */}
        <div className="relative z-20 p-5 sm:p-7 space-y-4">
          <div className="grid gap-6 md:grid-cols-12 items-center">
            {/* Left Platform: Commander GAIL Hero */}
            <div className="md:col-span-5 flex items-center gap-4">
              <div className="relative shrink-0">
                <ExplorerAvatar
                  avatarId={avatarId}
                  className="w-20 h-20 sm:w-24 sm:h-24"
                  isAttacking={fxPhase === 'hero_strike'}
                />
                {pointsAwardedDelta > 0 && (
                  <span className="animate-damage-float absolute -top-3 -right-3 rounded-xl bg-emerald-400 px-2.5 py-1 font-mono text-xs sm:text-sm font-black text-slate-950 shadow-xl">
                    +{pointsAwardedDelta} XP
                  </span>
                )}
                {fxPhase === 'boss_counter' && (
                  <span className="animate-damage-float absolute -top-3 -right-3 rounded-xl bg-rose-600 px-2.5 py-1 font-mono text-xs font-black text-white shadow-xl">
                    -1 ♥
                  </span>
                )}
                {fxPhase === 'shield_parry' && (
                  <span className="animate-damage-float absolute -top-3 -right-3 rounded-xl bg-sky-400 px-2.5 py-1 font-mono text-xs font-black text-slate-950 shadow-xl">
                    BLOQUEADO!
                  </span>
                )}
              </div>

              <div className="space-y-2.5 flex-1 min-w-0">
                <div className="flex items-center justify-between gap-2">
                  <span className="font-display text-base sm:text-lg font-extrabold text-white truncate">
                    {playerName.trim()
                      ? isMestreGail
                        ? `Mestre GAIL ${playerName.trim()}`
                        : `Comandante ${playerName.trim()}`
                      : 'Comandante'}
                  </span>
                  <span className="font-mono text-sm font-extrabold text-amber-400 tabular-nums shrink-0">
                    {score.toLocaleString('pt-BR')} XP
                  </span>
                </div>

                {/* Hearts & Shields Visual Bars */}
                <div className="flex flex-wrap items-center gap-3">
                  <div
                    className="flex items-center gap-1.5 rounded-xl bg-slate-950/85 border border-slate-800 px-3 py-1.5"
                    aria-label={`Vida: ${hearts} de 3 corações`}
                  >
                    {[1, 2, 3].map((idx) => {
                      const active = idx <= hearts;
                      return (
                        <Heart
                          key={idx}
                          className={`h-5 w-5 transition-transform duration-200 ${
                            active
                              ? 'text-rose-500 fill-rose-500 scale-100'
                              : 'text-slate-700 fill-slate-800 scale-90'
                          }`}
                        />
                      );
                    })}
                  </div>

                  <div
                    className="flex items-center gap-1.5 rounded-xl bg-slate-950/85 border border-slate-800 px-3 py-1.5"
                    aria-label={`Escudos: ${shields} de 2 ativos`}
                  >
                    {[1, 2].map((idx) => {
                      const active = idx <= shields;
                      return (
                        <Shield
                          key={idx}
                          className={`h-5 w-5 transition-transform duration-200 ${
                            active
                              ? 'text-sky-400 fill-sky-400/35 scale-100'
                              : 'text-slate-700 fill-slate-800/40 scale-90'
                          }`}
                        />
                      );
                    })}
                    <span className="font-mono text-xs font-bold tabular-nums text-sky-300">
                      {shields}
                    </span>
                  </div>
                </div>

                {/* Shield Charge Orbs */}
                <div className="flex items-center gap-2 text-xs text-slate-300">
                  <span>Forja Aegis:</span>
                  <div className="flex items-center gap-1">
                    {[1, 2, 3].map((step) => (
                      <span
                        key={step}
                        className={`h-2 w-5 rounded-full transition-colors ${
                          shields >= 2 || step <= streakProgressToShield
                            ? 'bg-sky-400'
                            : 'bg-slate-800'
                        }`}
                      />
                    ))}
                  </div>
                </div>
              </div>
            </div>

            {/* Center Duel Emblem: Combo Surge */}
            <div className="md:col-span-2 flex flex-col items-center justify-center">
              <div className="rounded-2xl border-2 border-amber-400/70 bg-slate-950/90 px-5 py-2.5 text-center shadow-xl">
                <div className="inline-flex items-center gap-1 text-amber-400 font-mono text-xl font-black tabular-nums">
                  <Flame className="h-5 w-5 fill-amber-400" />
                  <span>{currentMultiplier.toFixed(1)}x</span>
                </div>
                <p className="text-[11px] font-bold text-slate-300 tabular-nums">
                  COMBO {streak}
                </p>
              </div>
            </div>

            {/* Right Platform: Guardian Boss & Animated HP Bar */}
            <div className="md:col-span-5 flex items-center justify-end gap-4">
              <div className="space-y-2.5 flex-1 min-w-0 text-right">
                <div className="space-y-0.5">
                  <p className="text-xs font-bold text-amber-400 truncate">
                    {categoryInfo.bossTitle}
                  </p>
                  <h2 className="font-display text-base sm:text-lg font-extrabold text-white truncate">
                    {categoryInfo.bossName}
                  </h2>
                </div>

                {/* Boss HP Gauge */}
                <div className="space-y-1.5 rounded-xl bg-slate-950/85 border border-slate-800 p-2.5">
                  <div className="h-3.5 w-full overflow-hidden rounded-full bg-slate-800 p-0.5">
                    <div
                      className="h-full rounded-full bg-gradient-to-r from-rose-600 via-orange-500 to-amber-400 transition-all duration-300"
                      style={{ width: `${Math.max(5, bossHpPercent)}%` }}
                    />
                  </div>
                  <div className="flex items-center justify-between text-xs font-mono tabular-nums">
                    <span className="text-slate-400">HP DO GUARDIÃO</span>
                    <span className="text-rose-400 font-bold">
                      {bossRemainingHp} / {bossMaxHp} HP
                    </span>
                  </div>
                </div>
              </div>

              <div className="relative shrink-0">
                <BossIllustration
                  categoryId={currentCategory}
                  className="w-20 h-20 sm:w-24 sm:h-24"
                  isHit={fxPhase === 'hero_strike'}
                  isAttacking={fxPhase === 'boss_counter'}
                />
                {fxPhase === 'hero_strike' && (
                  <span className="animate-damage-float absolute -top-3 -left-3 rounded-xl bg-rose-600 px-2.5 py-1 font-mono text-xs sm:text-sm font-black text-white shadow-xl">
                    -100 HP!
                  </span>
                )}
              </div>
            </div>
          </div>

          {/* Combat Action Telemetry Banner */}
          {combatBanner && (
            <div
              className={`rounded-xl px-4 py-2.5 text-xs sm:text-sm font-bold flex items-center justify-between gap-3 shadow ${
                combatBanner.type === 'boss_hit'
                  ? 'bg-emerald-500/25 text-emerald-200 border border-emerald-400/50'
                  : combatBanner.type === 'shield_blocked'
                  ? 'bg-sky-500/25 text-sky-200 border border-sky-400/50'
                  : combatBanner.type === 'tactical_recharge'
                  ? 'bg-amber-500/25 text-amber-200 border border-amber-400/50'
                  : 'bg-rose-500/25 text-rose-200 border border-rose-400/50'
              }`}
            >
              <div className="flex items-center gap-2">
                {combatBanner.type === 'boss_hit' && <Swords className="h-4 w-4 shrink-0" />}
                {combatBanner.type === 'shield_blocked' && <Shield className="h-4 w-4 shrink-0" />}
                {combatBanner.type === 'tactical_recharge' && (
                  <RefreshCw className="h-4 w-4 shrink-0" />
                )}
                {combatBanner.type === 'heart_lost' && <Zap className="h-4 w-4 shrink-0" />}
                <span>{combatBanner.text}</span>
              </div>
              {pointsAwardedDelta > 0 && (
                <span className="font-mono tabular-nums shrink-0 text-amber-300">
                  +{pointsAwardedDelta} XP
                </span>
              )}
            </div>
          )}
        </div>
      </section>

      {/* CENTERED TCG BATTLE DECK: Monster Encounter + Scenario Scroll + 2x2 Collectible Spell Cards */}
      <section
        key={question.id}
        className="animate-card-deal rounded-2xl border-2 border-slate-800 bg-slate-900/95 p-5 sm:p-7 text-white shadow-2xl space-y-6"
      >
        {/* Unique Question Monster Encounter & Shattering Destruction Stage */}
        {questionMonster && (
          <QuestionMonsterEncounter
            monster={questionMonster}
            state={
              fxPhase === 'hero_strike' || submittedRecord?.isCorrect
                ? 'destroying'
                : fxPhase === 'boss_counter'
                ? 'countering'
                : fxPhase === 'shield_parry'
                ? 'parried'
                : 'alive'
            }
            pointsEarned={pointsAwardedDelta}
          />
        )}

        {/* Boss Challenge Scroll */}
        <div className="space-y-3">
          <div className="flex flex-wrap items-center justify-between gap-2 text-xs font-bold">
            <span className="text-sky-400">
              {isMultiSelect
                ? `FEITIÇO COMBINADO · Escolha exatamente ${question.requiredSelections} cartas para destruir ${questionMonster?.name}`
                : `ESCOLHA SUA CARTA DE ATAQUE · Pistas para destruir ${questionMonster?.name} destacadas em dourado`}
            </span>
            <span className="font-mono tabular-nums text-amber-400">
              Teclas [1–{question.options.length}] selecionam · [Enter] destrói
            </span>
          </div>

          <div className="rounded-2xl border-2 border-slate-700/80 bg-slate-950 p-5 sm:p-6 shadow-inner">
            <h1 className="font-display text-lg sm:text-xl font-semibold text-white leading-relaxed">
              <HighlightedPrompt text={question.prompt} />
            </h1>
          </div>
        </div>

        {/* Tactical Oracle Hint Box */}
        {usedHint && (
          <div className="rounded-xl border border-amber-400/50 bg-amber-500/15 p-4 flex items-start gap-3">
            <Lightbulb className="h-5 w-5 text-amber-400 shrink-0 mt-0.5" />
            <div className="text-sm text-amber-100 leading-relaxed">
              <span className="font-bold text-amber-300">Visão do Oráculo (Dica): </span>
              {question.hint}
            </div>
          </div>
        )}

        {/* 2x2 RPG Spell Cards Grid */}
        <div
          className="grid gap-3.5 md:grid-cols-2"
          role="group"
          aria-label="Cartas de resposta"
        >
          {question.options.map((option, idx) => {
            const isSelected = selectedIds.includes(option.id);
            const letter = OPTION_LETTERS[idx] ?? String(idx + 1);

            let cardClasses =
              'border-slate-700/90 bg-gradient-to-b from-slate-800/95 to-slate-900 hover:border-sky-400 hover:-translate-y-1 hover:shadow-lg';
            let runeClasses = 'border-slate-600 bg-slate-950 text-sky-300';
            let statusLabel: string | null = null;

            if (!submittedRecord && isSelected) {
              cardClasses =
                'border-amber-400 bg-gradient-to-b from-sky-950 to-slate-900 ring-2 ring-amber-400/60 -translate-y-1 shadow-xl';
              runeClasses = 'border-amber-300 bg-amber-400 text-slate-950';
            } else if (submittedRecord) {
              if (option.isCorrect && isSelected) {
                cardClasses =
                  'border-emerald-400 bg-gradient-to-b from-emerald-950/90 to-slate-900 ring-2 ring-emerald-400/60 shadow-xl';
                runeClasses = 'border-emerald-200 bg-emerald-400 text-slate-950';
                statusLabel = 'GOLPE CERTEIRO · Ponto Fraco Atingido!';
              } else if (option.isCorrect && !isSelected) {
                cardClasses =
                  'border-emerald-400/85 bg-gradient-to-b from-emerald-950/60 to-slate-900';
                runeClasses = 'border-emerald-300 bg-emerald-500 text-slate-950';
                statusLabel = 'CARTA VENCEDORA · Este era o Ponto Fraco';
              } else if (!option.isCorrect && isSelected) {
                cardClasses =
                  'border-rose-500 bg-gradient-to-b from-rose-950/85 to-slate-900 ring-2 ring-rose-500/50';
                runeClasses = 'border-rose-300 bg-rose-500 text-white';
                statusLabel = 'GOLPE BLOQUEADO · Veja o motivo abaixo';
              } else {
                cardClasses = 'border-slate-800/80 bg-slate-950/40 opacity-45';
                runeClasses = 'border-slate-800 bg-slate-950 text-slate-600';
              }
            }

            return (
              <button
                key={option.id}
                type="button"
                disabled={Boolean(submittedRecord)}
                onClick={() => handleSelectOption(option.id)}
                className={`group relative flex flex-col justify-between text-left rounded-2xl border-2 p-4 sm:p-5 transition-all duration-150 ${cardClasses} ${
                  submittedRecord ? 'cursor-default' : 'cursor-pointer'
                } focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-400`}
              >
                <div className="flex items-start gap-3.5">
                  <span
                    className={`inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-xl border font-mono text-sm font-black transition-colors ${runeClasses}`}
                  >
                    {letter}
                  </span>

                  <p className="text-sm sm:text-[15px] text-slate-100 leading-relaxed font-medium">
                    {option.text}
                  </p>
                </div>

                {statusLabel && (
                  <div className="mt-3 pt-2.5 border-t border-slate-700/60 flex items-center gap-1.5">
                    {option.isCorrect ? (
                      <CheckCircle2 className="h-4 w-4 text-emerald-400 shrink-0" />
                    ) : (
                      <XCircle className="h-4 w-4 text-rose-400 shrink-0" />
                    )}
                    <span
                      className={`text-xs font-extrabold ${
                        option.isCorrect ? 'text-emerald-300' : 'text-rose-300'
                      }`}
                    >
                      {statusLabel}
                    </span>
                  </div>
                )}
              </button>
            );
          })}
        </div>

        {/* Action Deck Bar */}
        <div className="pt-3 flex flex-wrap items-center justify-between gap-4 border-t border-slate-800">
          {!submittedRecord ? (
            <>
              <button
                type="button"
                disabled={usedHint}
                onClick={() => setUsedHint(true)}
                className={`inline-flex items-center gap-2 rounded-xl border px-4 py-2.5 text-xs sm:text-sm font-bold transition-colors whitespace-nowrap shrink-0 ${
                  usedHint
                    ? 'border-slate-800 bg-slate-950 text-slate-600 cursor-not-allowed'
                    : 'border-amber-500/40 bg-amber-500/10 text-amber-300 hover:bg-amber-500/20 cursor-pointer'
                }`}
              >
                <Lightbulb className="h-4 w-4" />
                {usedHint ? 'Oráculo Consultado (-30% XP)' : 'Consultar Oráculo (Dica)'}
              </button>

              <button
                type="button"
                disabled={!canSubmit}
                onClick={handleConfirm}
                className={`inline-flex items-center gap-2 rounded-xl px-8 py-3.5 text-sm font-extrabold transition-all whitespace-nowrap shrink-0 ${
                  canSubmit
                    ? 'bg-gradient-to-r from-amber-400 to-orange-500 text-slate-950 hover:brightness-110 shadow-lg cursor-pointer'
                    : 'bg-slate-800 text-slate-500 cursor-not-allowed'
                }`}
              >
                <Swords className="h-4 w-4" />
                Lançar Carta de Ataque!
              </button>
            </>
          ) : (
            <div className="w-full flex items-center justify-between gap-4">
              <span className="text-xs text-slate-400">
                Pressione <kbd className="font-mono font-bold text-amber-400">Enter</kbd> para o
                próximo turno
              </span>
              <button
                type="button"
                onClick={handleAdvance}
                className="inline-flex items-center gap-2 rounded-xl bg-amber-400 px-8 py-3.5 text-sm font-extrabold text-slate-950 hover:bg-amber-300 transition-colors whitespace-nowrap shrink-0 cursor-pointer shadow-lg"
              >
                {currentIndex + 1 >= totalQuestions
                  ? 'Concluir Campanha e Ver Troféus'
                  : 'Próximo Desafio'}
                <ArrowRight className="h-4 w-4" />
              </button>
            </div>
          )}
        </div>
      </section>

      {/* VISUAL MEMORY ANCHOR + PEDAGOGICAL DIAGNOSIS */}
      {submittedRecord && (
        <section role="region" aria-live="polite" className="space-y-5">
          {visualMnemonic && (
            <VisualMemoryAnchor
              mnemonic={visualMnemonic}
              isSuccess={submittedRecord.isCorrect}
            />
          )}

          <div
            className={`rounded-2xl border-2 p-6 sm:p-7 space-y-5 ${
              submittedRecord.isCorrect
                ? 'border-emerald-500/50 bg-slate-900 text-white'
                : 'border-rose-500/60 bg-slate-900 text-white'
            }`}
          >
            {submittedRecord.isCorrect ? (
              <>
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div className="flex items-center gap-2.5 text-emerald-400">
                    <Sparkles className="h-5 w-5 shrink-0" />
                    <h2 className="font-display text-lg font-bold">
                      Carta Selada no Grimório! Explicação Pedagógica GAIL:
                    </h2>
                  </div>
                  <span className="font-mono text-sm font-bold tabular-nums text-emerald-400">
                    +{pointsAwardedDelta} XP
                  </span>
                </div>

                <p className="text-sm sm:text-base text-slate-200 leading-relaxed">
                  {question.pedagogicalExplanation}
                </p>
              </>
            ) : (
              <>
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div className="flex items-center gap-2.5 text-rose-400">
                    <XCircle className="h-5 w-5 shrink-0" />
                    <h2 className="font-display text-lg font-bold">
                      Diagnóstico do Golpe — Por que sua carta falhou e qual é a resposta certa:
                    </h2>
                  </div>
                  <span className="text-xs font-semibold text-amber-300">
                    Salva na Arena de Revanche
                  </span>
                </div>

                {wrongChosenOptions.length > 0 && (
                  <div className="space-y-3 rounded-xl border border-rose-500/40 bg-rose-950/35 p-4">
                    <p className="text-xs font-bold uppercase tracking-wider text-rose-300">
                      Por que a opção escolhida está errada:
                    </p>
                    <div className="space-y-3">
                      {wrongChosenOptions.map((wrongOpt) => (
                        <div key={wrongOpt.id} className="space-y-1">
                          <p className="text-sm font-bold text-white">“{wrongOpt.text}”</p>
                          <p className="text-sm text-rose-100/90 leading-relaxed">
                            {wrongOpt.wrongReason ??
                              'Esta alternativa não resolve o requisito central descrito no cenário.'}
                          </p>
                        </div>
                      ))}
                    </div>
                  </div>
                )}

                {isMultiSelect &&
                  missedCorrectOptions.length > 0 &&
                  wrongChosenOptions.length === 0 && (
                    <div className="rounded-xl border border-rose-500/40 bg-rose-950/35 p-4">
                      <p className="text-sm text-rose-100 leading-relaxed">
                        Neste feitiço combinado, faltou selecionar todas as cartas corretas
                        exigidas.
                      </p>
                    </div>
                  )}

                <div className="space-y-3 rounded-xl border border-emerald-500/40 bg-emerald-950/30 p-4">
                  <div className="space-y-1.5">
                    <p className="inline-flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-emerald-300">
                      <CheckCircle2 className="h-4 w-4" />
                      <span>
                        {correctOptions.length > 1
                          ? 'Cartas Corretas (Ponto Fraco do Guardião)'
                          : 'Carta Correta (Ponto Fraco do Guardião)'}
                      </span>
                    </p>
                    <ul className="space-y-1">
                      {correctOptions.map((cOpt) => (
                        <li key={cOpt.id} className="text-sm sm:text-base font-bold text-white">
                          {cOpt.text}
                        </li>
                      ))}
                    </ul>
                  </div>

                  <div className="pt-2 border-t border-emerald-500/20 space-y-1">
                    <p className="text-xs font-bold text-emerald-300">
                      Explicação Pedagógica para a Prova GAIL:
                    </p>
                    <p className="text-sm text-slate-200 leading-relaxed">
                      {question.pedagogicalExplanation}
                    </p>
                  </div>
                </div>
              </>
            )}
          </div>
        </section>
      )}
    </main>
  );
}
