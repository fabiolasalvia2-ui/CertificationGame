import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import {
  Activity,
  AlertTriangle,
  ArrowRight,
  BookOpen,
  CheckCircle2,
  Clock,
  Flame,
  Gauge,
  Heart,
  Lightbulb,
  Map,
  Radio,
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
  BoardroomTickerEvent,
  CategoryId,
  CombatResolutionType,
  CommanderAvatarId,
  ExecutiveStance,
  GameMode,
  QuizQuestion,
  WarRoomDelta,
  WarRoomMeters,
} from '../types/quiz';
import { speakExamMnemonic, stopMasterSpeech } from '../utils/masterVoice';
import { getMonsterForQuestion } from '../utils/questionMonsters';
import {
  computeCategoryStats,
  evaluateAnswer,
  getMultiplierForStreak,
} from '../utils/scoring';
import {
  playCardSelectSound,
  playFeedbackSound,
  playOverclockToggleSound,
} from '../utils/sound';
import { reportAnswerTelemetry } from '../utils/storage';
import { getVisualMnemonicForQuestion } from '../utils/visualMnemonics';
import {
  getCrisisProfileForQuestion,
  resolveWarRoomTurn,
  WAR_ROOM_METER_LIST,
} from '../utils/warRoomEngine';
import { BossIllustration, ExplorerAvatar } from './BossIllustration';
import { CombatVfxBurst, CombatVfxOverlay } from './CombatVfxOverlay';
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
  warRoomMeters: WarRoomMeters;
  boardroomLog: BoardroomTickerEvent[];
  timeLimitSeconds?: number | null;
  startedAt?: number;
  muted: boolean;
  autoVoiceHook: boolean;
  hasOpenModal: boolean;
  playerName: string;
  avatarId: CommanderAvatarId;
  isMestreGail: boolean;
  onToggleMuted: () => void;
  onToggleAutoVoiceHook: () => void;
  onOpenGrimoire: () => void;
  onSubmitAnswer: (
    record: AnswerRecord,
    nextStreak: number,
    nextHearts: number,
    nextShields: number,
    nextRecharges: number,
    nextMeters: WarRoomMeters,
    tickerEvent: BoardroomTickerEvent
  ) => void;
  onNextQuestion: () => void;
  onFinishExamEarly: () => void;
  onPauseAndExit: () => void;
}

const OPTION_LETTERS = ['A', 'B', 'C', 'D', 'E'];
const ARENA_BG_PATH = '/src/assets/images/gail_battle_arena_stage_1796239377129.jpg';

function formatClock(totalSeconds: number): string {
  const clamped = Math.max(0, Math.floor(totalSeconds));
  const mins = Math.floor(clamped / 60);
  const secs = clamped % 60;
  return `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
}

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
  warRoomMeters,
  boardroomLog,
  timeLimitSeconds,
  startedAt,
  muted,
  autoVoiceHook,
  hasOpenModal,
  playerName,
  avatarId,
  isMestreGail,
  onToggleMuted,
  onToggleAutoVoiceHook,
  onOpenGrimoire,
  onSubmitAnswer,
  onNextQuestion,
  onFinishExamEarly,
  onPauseAndExit,
}: GameViewProps) {
  const questionId = questionIds[currentIndex];
  const question: QuizQuestion | undefined = QUESTION_BY_ID[questionId];
  const isExamMode = mode === 'exam';

  const [selectedIds, setSelectedIds] = useState<string[]>([]);
  const [usedHint, setUsedHint] = useState(false);
  const [stance, setStance] = useState<ExecutiveStance>('standard');
  const [submittedRecord, setSubmittedRecord] = useState<AnswerRecord | null>(null);
  const [pointsAwardedDelta, setPointsAwardedDelta] = useState<number>(0);
  const [lastMeterDelta, setLastMeterDelta] = useState<WarRoomDelta | null>(null);
  const [fxPhase, setFxPhase] = useState<
    'idle' | 'hero_strike' | 'overclock_crit' | 'boss_counter' | 'shield_parry'
  >('idle');
  const [vfxBurst, setVfxBurst] = useState<CombatVfxBurst | null>(null);
  const [combatBanner, setCombatBanner] = useState<{
    type: CombatResolutionType;
    text: string;
  } | null>(null);

  const questionStartTimeRef = useRef<number>(Date.now());
  const [remainingSeconds, setRemainingSeconds] = useState<number | null>(() => {
    if (!timeLimitSeconds || !startedAt) return null;
    const elapsed = Math.floor((Date.now() - startedAt) / 1000);
    return Math.max(0, timeLimitSeconds - elapsed);
  });

  // Track which Island Master Briefings have been presented in this run (skipped in Exam & Daily modes)
  const [briefedCategories, setBriefedCategories] = useState<CategoryId[]>([]);
  const [showMasterCutscene, setShowMasterCutscene] = useState<boolean>(
    () => mode === 'full' || mode === 'category'
  );

  // Sync Exam countdown clock
  useEffect(() => {
    if (!isExamMode || !timeLimitSeconds || !startedAt) {
      setRemainingSeconds(null);
      return;
    }
    const tick = () => {
      const elapsed = Math.floor((Date.now() - startedAt) / 1000);
      const rem = Math.max(0, timeLimitSeconds - elapsed);
      setRemainingSeconds(rem);
      if (rem === 0) {
        onFinishExamEarly();
      }
    };
    tick();
    const id = window.setInterval(tick, 1000);
    return () => window.clearInterval(id);
  }, [isExamMode, timeLimitSeconds, startedAt, onFinishExamEarly]);

  // BUG #1 FIX: Only reset turn UI & VFX when questionId changes — NEVER when `answers` updates on submit!
  const answersRef = useRef(answers);
  answersRef.current = answers;

  useEffect(() => {
    stopMasterSpeech();
    questionStartTimeRef.current = Date.now();
    const existing = answersRef.current.find((a) => a.questionId === questionId);
    if (existing) {
      setSelectedIds(existing.selectedOptionIds);
      setUsedHint(existing.usedHint);
      setStance(existing.stance ?? 'standard');
      setSubmittedRecord(existing);
      setPointsAwardedDelta(existing.pointsEarned);
      setLastMeterDelta(existing.meterDelta ?? null);
      setCombatBanner(null);
      setFxPhase('idle');
    } else {
      setSelectedIds([]);
      setUsedHint(false);
      setStance('standard');
      setSubmittedRecord(null);
      setPointsAwardedDelta(0);
      setLastMeterDelta(null);
      setCombatBanner(null);
      setFxPhase('idle');
    }
  }, [questionId, currentIndex]);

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
    () => questionIds.filter((id) => QUESTION_BY_ID[id]?.category === currentCategory),
    [questionIds, currentCategory]
  );

  const islandAnsweredCount = useMemo(
    () =>
      answers.filter((a) => QUESTION_BY_ID[a.questionId]?.category === currentCategory).length,
    [answers, currentCategory]
  );

  // BUG #3 FIX: Boss HP only decreases on CORRECT hits!
  const islandCorrectCount = useMemo(
    () =>
      answers.filter(
        (a) => a.isCorrect && QUESTION_BY_ID[a.questionId]?.category === currentCategory
      ).length,
    [answers, currentCategory]
  );

  // Trigger Mestre Orion cutscene ONLY at the start of a new island in Campaign or Category mode
  useEffect(() => {
    if (mode !== 'full' && mode !== 'category') {
      setShowMasterCutscene(false);
      return;
    }
    if (!briefedCategories.includes(currentCategory) && islandAnsweredCount === 0) {
      setShowMasterCutscene(true);
    }
  }, [currentCategory, briefedCategories, islandAnsweredCount, mode]);

  const handleCloseMasterCutscene = () => {
    if (!briefedCategories.includes(currentCategory)) {
      setBriefedCategories((prev) => [...prev, currentCategory]);
    }
    setShowMasterCutscene(false);
  };

  const bossMaxHp = Math.max(100, islandQuestionIds.length * 100);
  const bossRemainingHp = Math.max(0, (islandQuestionIds.length - islandCorrectCount) * 100);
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

  const crisisProfile = useMemo(
    () => (question ? getCrisisProfileForQuestion(question, currentIndex) : null),
    [question, currentIndex]
  );

  const anyDangerMeter =
    warRoomMeters.ethics <= 38 ||
    warRoomMeters.finops <= 38 ||
    warRoomMeters.velocity <= 38 ||
    warRoomMeters.accuracy <= 38;

  const latestTicker = boardroomLog[0] ?? null;

  const handleSelectOption = useCallback(
    (optionId: string) => {
      if (!question || submittedRecord) return;
      playCardSelectSound(muted);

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
    },
    [question, submittedRecord, muted]
  );

  const handleToggleOverclock = useCallback(() => {
    if (isExamMode || submittedRecord) return;
    setStance((prev) => {
      const next = prev === 'overclock' ? 'standard' : 'overclock';
      playOverclockToggleSound(next === 'overclock', muted);
      return next;
    });
  }, [isExamMode, submittedRecord, muted]);

  const handleAdvance = useCallback(() => {
    stopMasterSpeech();
    if (currentIndex + 1 >= totalQuestions) {
      playFeedbackSound('complete', muted);
    }
    onNextQuestion();
  }, [currentIndex, totalQuestions, muted, onNextQuestion]);

  const handleConfirm = useCallback(() => {
    if (!question || !canSubmit || !questionMonster) return;

    const activeStance: ExecutiveStance = isExamMode ? 'standard' : stance;
    const responseTimeMs = Math.max(200, Date.now() - questionStartTimeRef.current);
    const result = evaluateAnswer(question, selectedIds, streak, usedHint, activeStance);

    let nextHearts = hearts;
    let nextShields = shields;
    let nextStreak = result.nextStreak;
    let nextRecharges = rechargesUsed;
    let outcome: CombatResolutionType =
      activeStance === 'overclock' ? 'overclock_crit' : 'boss_hit';
    let shieldBlocked = false;
    let bannerText =
      activeStance === 'overclock'
        ? `GOLPE EXECUTIVO CRÍTICO (2x)! ${questionMonster.name} neutralizado com ${questionMonster.finisherMoveName}!`
        : `AMEAÇA CONTIDA! ${questionMonster.name} destruído com ${questionMonster.finisherMoveName}!`;

    if (result.isCorrect) {
      const hitKind = activeStance === 'overclock' ? 'overclock_crit' : 'hero_strike';
      setFxPhase(hitKind);
      if (nextStreak > 0 && nextStreak % 3 === 0 && shields < 2) {
        nextShields = shields + 1;
        bannerText = `${questionMonster.name} NEUTRALIZADO + Novo Escudo Aegis Forjado!`;
      }
      if (!isExamMode) {
        setVfxBurst({
          id: Date.now(),
          kind: hitKind,
          accentColor: questionMonster.accentHex,
          finisherType: questionMonster.finisherType,
        });
        playFeedbackSound(hitKind === 'overclock_crit' ? 'overclock_crit' : 'correct', muted, nextStreak);
      } else {
        playCardSelectSound(muted);
      }
    } else {
      if (!isExamMode && shields > 0 && activeStance !== 'overclock') {
        shieldBlocked = true;
        setFxPhase('shield_parry');
        nextShields = shields - 1;
        nextStreak = streak;
        outcome = 'shield_blocked';
        bannerText = `ESCUDO AEGIS! Contra-ataque de ${questionMonster.name} refletido — combo e KPIs protegidos!`;
        setVfxBurst({
          id: Date.now(),
          kind: 'shield_parry',
          accentColor: '#38BDF8',
        });
        playFeedbackSound('shield', muted);
      } else {
        const heartLoss = activeStance === 'overclock' ? 2 : 1;
        if (hearts > heartLoss) {
          setFxPhase('boss_counter');
          nextHearts = hearts - heartLoss;
          nextStreak = 0;
          outcome = 'heart_lost';
          bannerText =
            activeStance === 'overclock'
              ? `OVERCLOCK FALHOU (-2 ♥)! ${questionMonster.name} atingiu os KPIs da empresa!`
              : `${questionMonster.name} contra-atacou! Veja a Pílula de Memória abaixo para nunca mais errar!`;
        } else {
          setFxPhase('boss_counter');
          nextHearts = 3;
          nextShields = 1;
          nextStreak = 0;
          nextRecharges = rechargesUsed + 1;
          outcome = 'tactical_recharge';
          bannerText = `FÊNIX GAIL ATIVADA! Energia restaurada — revise o diagnóstico e recupere seus KPIs!`;
        }
        if (!isExamMode) {
          setVfxBurst({
            id: Date.now(),
            kind: 'boss_counter',
            accentColor: '#F43F5E',
          });
        }
      }
    }

    const warRoomResolution = resolveWarRoomTurn({
      question,
      turnIndex: currentIndex,
      monsterName: questionMonster.name,
      isCorrect: result.isCorrect,
      shieldBlocked,
      stance: activeStance,
      currentMeters: warRoomMeters,
    });

    if (!result.isCorrect && !shieldBlocked && !isExamMode) {
      playFeedbackSound(
        warRoomResolution.crisisWarningMeter ? 'crisis_alert' : 'wrong',
        muted
      );
    }

    const record: AnswerRecord = {
      questionId: question.id,
      selectedOptionIds: selectedIds,
      isCorrect: result.isCorrect,
      pointsEarned: result.pointsEarned,
      usedHint,
      stance: activeStance,
      responseTimeMs,
      combatOutcome: outcome,
      meterDelta: warRoomResolution.delta,
    };

    // Send lightweight anonymous playtest telemetry
    reportAnswerTelemetry({
      questionId: question.id,
      category: question.category,
      isCorrect: result.isCorrect,
      responseTimeMs,
      stance: activeStance,
    });

    setSubmittedRecord(record);
    setPointsAwardedDelta(result.pointsEarned);
    setLastMeterDelta(warRoomResolution.delta);
    setCombatBanner({ type: outcome, text: bannerText });

    onSubmitAnswer(
      record,
      nextStreak,
      nextHearts,
      nextShields,
      nextRecharges,
      warRoomResolution.nextMeters,
      warRoomResolution.tickerEvent
    );

    // Auto-play Exam Memory Audio Pill after a brief beat (if enabled and not in Exam Mode)
    if (!isExamMode && autoVoiceHook && visualMnemonic) {
      window.setTimeout(() => {
        speakExamMnemonic({
          mnemonicId: visualMnemonic.id,
          audioHook: visualMnemonic.audioHook,
          soundSignature: visualMnemonic.soundSignature,
          mutedFx: muted,
        });
      }, 420);
    }

    // In Official Exam Mode, advance immediately without revealing answer mid-exam
    if (isExamMode) {
      window.setTimeout(() => {
        onNextQuestion();
      }, 220);
    }
  }, [
    question,
    canSubmit,
    questionMonster,
    isExamMode,
    stance,
    selectedIds,
    streak,
    usedHint,
    hearts,
    shields,
    rechargesUsed,
    currentIndex,
    warRoomMeters,
    muted,
    autoVoiceHook,
    visualMnemonic,
    onSubmitAnswer,
    onNextQuestion,
  ]);

  // BUG #5 FIX: Keyboard shortcuts with proper deps & guarded against cutscene, modals, and inputs!
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (!question || showMasterCutscene || hasOpenModal || e.metaKey || e.ctrlKey || e.altKey) {
        return;
      }
      const target = e.target as HTMLElement | null;
      if (
        target &&
        (target.tagName === 'INPUT' ||
          target.tagName === 'TEXTAREA' ||
          target.isContentEditable)
      ) {
        return;
      }

      if (e.key >= '1' && e.key <= '5') {
        const idx = Number(e.key) - 1;
        const opt = question.options[idx];
        if (opt && !submittedRecord) {
          e.preventDefault();
          handleSelectOption(opt.id);
        }
      } else if ((e.key === 'o' || e.key === 'O') && !submittedRecord && !isExamMode) {
        e.preventDefault();
        handleToggleOverclock();
      } else if (e.key === 'Enter') {
        if (!submittedRecord && canSubmit) {
          e.preventDefault();
          handleConfirm();
        } else if (submittedRecord && !isExamMode) {
          e.preventDefault();
          handleAdvance();
        }
      }
    };

    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [
    question,
    showMasterCutscene,
    hasOpenModal,
    submittedRecord,
    canSubmit,
    isExamMode,
    handleSelectOption,
    handleToggleOverclock,
    handleConfirm,
    handleAdvance,
  ]);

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

  const modeBadgeLabel =
    mode === 'exam'
      ? 'SIMULADO OFICIAL (SEM DICAS)'
      : mode === 'daily'
      ? 'CRISE DO DIA · DAILY RAID'
      : mode === 'review'
      ? 'ARENA DE REVANCHE'
      : 'WAR ROOM · CAMPANHA';

  return (
    <main
      className={`mx-auto max-w-[1200px] px-3 sm:px-6 py-3.5 space-y-3.5 ${
        fxPhase === 'boss_counter' ? 'animate-screen-shake' : ''
      }`}
    >
      {/* COMPACT TACTICAL TOP HUD */}
      <div className="flex flex-wrap items-center justify-between gap-2.5 rounded-2xl border border-slate-800 bg-slate-900/95 px-3.5 py-2 text-slate-200 shadow-lg">
        <div className="flex flex-wrap items-center gap-2">
          <span
            className={`rounded-lg px-2 py-0.5 font-mono text-[10px] font-black uppercase tracking-wider ${
              isExamMode
                ? 'bg-rose-500 text-white'
                : mode === 'daily'
                ? 'bg-sky-400 text-slate-950'
                : 'bg-amber-400 text-slate-950'
            }`}
          >
            {modeBadgeLabel}
          </span>

          {(mode === 'full' || mode === 'category') && (
            <div className="hidden md:flex items-center gap-1">
              {CATEGORIES.map((cat) => {
                const stat = categoryStats.find((s) => s.categoryId === cat.id);
                const isCurrent = cat.id === currentCategory;
                const isDone = stat && stat.answered === stat.total && stat.total > 0;
                return (
                  <div
                    key={cat.id}
                    title={`Ilha 0${cat.islandNumber}: ${cat.islandName}`}
                    className={`flex h-6 w-6 items-center justify-center rounded-md font-mono text-[10px] font-extrabold transition-all ${
                      isCurrent
                        ? 'bg-amber-400 text-slate-950 ring-2 ring-amber-300/70'
                        : isDone
                        ? 'bg-emerald-500/25 border border-emerald-400/60 text-emerald-300'
                        : 'bg-slate-800 text-slate-400'
                    }`}
                  >
                    {isDone ? '★' : `0${cat.islandNumber}`}
                  </div>
                );
              })}
            </div>
          )}

          <div className="flex items-center gap-2 text-xs">
            <span className="font-bold text-amber-300">{categoryInfo.islandName}</span>
            <span className="font-mono font-bold text-sky-300 tabular-nums">
              {currentIndex + 1}/{totalQuestions}
            </span>
            {!isExamMode && (
              <span className="font-mono text-emerald-400 tabular-nums">
                · {correctCount} contidas
              </span>
            )}
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-1.5 shrink-0">
          {isExamMode && remainingSeconds !== null && (
            <span
              className={`inline-flex items-center gap-1.5 rounded-xl border px-3 py-1 font-mono text-xs font-black tabular-nums ${
                remainingSeconds <= 300
                  ? 'border-rose-500 bg-rose-500/20 text-rose-300 animate-pulse'
                  : 'border-amber-400/50 bg-amber-400/15 text-amber-300'
              }`}
            >
              <Clock className="h-3.5 w-3.5" />
              {formatClock(remainingSeconds)}
            </span>
          )}

          {!isExamMode && (
            <>
              <button
                type="button"
                onClick={() => setShowMasterCutscene((prev) => !prev)}
                className={`inline-flex items-center gap-1 rounded-xl border px-2.5 py-1.5 text-[11px] font-extrabold transition-colors cursor-pointer ${
                  showMasterCutscene
                    ? 'border-sky-400 bg-sky-400 text-slate-950'
                    : 'border-sky-400/45 bg-sky-500/15 text-sky-300 hover:bg-sky-500/25'
                }`}
              >
                <Sparkles className="h-3.5 w-3.5" />
                {showMasterCutscene ? 'Fechar Mestre' : 'Mestre Orion'}
              </button>

              <button
                type="button"
                onClick={onToggleAutoVoiceHook}
                title="Ativa ou desativa a narração automática da Pílula de Memória após cada resposta"
                className={`inline-flex items-center gap-1 rounded-xl border px-2.5 py-1.5 text-[11px] font-bold transition-colors cursor-pointer ${
                  autoVoiceHook
                    ? 'border-emerald-400/50 bg-emerald-500/15 text-emerald-300'
                    : 'border-slate-700 bg-slate-800 text-slate-400'
                }`}
              >
                <Radio className="h-3.5 w-3.5" />
                {autoVoiceHook ? 'Pílula Voz: ON' : 'Pílula Voz: OFF'}
              </button>

              <button
                type="button"
                onClick={onOpenGrimoire}
                className="inline-flex items-center gap-1 rounded-xl border border-amber-400/45 bg-amber-400/15 px-2.5 py-1.5 text-[11px] font-bold text-amber-300 hover:bg-amber-400/25 cursor-pointer"
              >
                <BookOpen className="h-3.5 w-3.5" />
                Grimório
              </button>
            </>
          )}

          <button
            type="button"
            onClick={onToggleMuted}
            aria-label={muted ? 'Ativar sons' : 'Silenciar sons'}
            className="inline-flex items-center gap-1 rounded-xl border border-slate-700 bg-slate-800 px-2.5 py-1.5 text-[11px] font-semibold text-slate-200 hover:bg-slate-700 cursor-pointer"
          >
            {muted ? <VolumeX className="h-3.5 w-3.5" /> : <Volume2 className="h-3.5 w-3.5 text-sky-400" />}
            {muted ? 'Mudo' : 'FX'}
          </button>

          <button
            type="button"
            onClick={onPauseAndExit}
            className="inline-flex items-center gap-1 rounded-xl border border-slate-700 bg-slate-800 px-2.5 py-1.5 text-[11px] font-semibold text-slate-200 hover:bg-slate-700 cursor-pointer"
          >
            <Map className="h-3.5 w-3.5 text-amber-400" />
            Hub
          </button>
        </div>
      </div>

      {/* MESTRE ORION BRIEFING CUTSCENE */}
      <AnimatePresence>
        {showMasterCutscene && !isExamMode && (
          <motion.div
            initial={{ opacity: 0, y: -12 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -12 }}
            transition={{ duration: 0.25 }}
          >
            <MasterBriefingCutscene
              category={categoryInfo}
              questionCountInPhase={islandQuestionIds.length}
              muted={muted}
              commanderName={playerName}
              onStartCombat={handleCloseMasterCutscene}
            />
          </motion.div>
        )}
      </AnimatePresence>

      {/* UNIFIED ZERO-SCROLL WAR ROOM BATTLE STAGE + 60FPS CANVAS VFX */}
      <section
        aria-label="Sala de Crise War Room GAIL"
        className={`relative overflow-hidden rounded-2xl border transition-all duration-300 shadow-2xl ${
          fxPhase === 'overclock_crit'
            ? 'border-amber-400 ring-4 ring-amber-400/35 animate-hit-pop'
            : fxPhase === 'hero_strike'
            ? 'border-emerald-400 ring-4 ring-emerald-500/25 animate-hit-pop'
            : fxPhase === 'boss_counter'
            ? 'border-rose-500 ring-4 ring-rose-500/35'
            : fxPhase === 'shield_parry'
            ? 'border-sky-400 ring-4 ring-sky-400/30'
            : anyDangerMeter
            ? 'border-rose-500/60'
            : 'border-slate-700/90'
        }`}
      >
        {/* Backdrop */}
        <div className="absolute inset-0 bg-slate-950">
          <img
            src={ARENA_BG_PATH}
            alt="Sala de Crise GAIL"
            referrerPolicy="no-referrer"
            className="h-full w-full object-cover opacity-35"
          />
          <div className="absolute inset-0 bg-gradient-to-r from-slate-950/95 via-slate-950/75 to-slate-950/95" />
        </div>

        {/* 60FPS Canvas VFX Layer (Beams, Shockwaves, Shards, Crimson Alert) */}
        <CombatVfxOverlay
          burst={vfxBurst}
          crisisDangerActive={!isExamMode && anyDangerMeter}
        />

        {/* Compact 3-Zone War Room Stage */}
        <div className="relative z-20 px-3.5 sm:px-4 pt-5 pb-3.5 space-y-3">
          <div className="grid gap-3 lg:grid-cols-12 items-center">
            {/* LEFT: Leader Avatar + Hearts + Shields + Combo */}
            <div className="lg:col-span-4 flex items-center gap-3">
              <div className="relative shrink-0">
                <ExplorerAvatar
                  avatarId={avatarId}
                  className="w-16 h-16 sm:w-[70px] sm:h-[70px]"
                  isAttacking={fxPhase === 'hero_strike' || fxPhase === 'overclock_crit'}
                  isHit={fxPhase === 'boss_counter'}
                />
                {pointsAwardedDelta > 0 && (
                  <span
                    key={`xp-${question.id}-${pointsAwardedDelta}`}
                    className={`animate-damage-float absolute top-1 -right-2 z-30 rounded-lg px-2 py-0.5 font-mono text-xs font-black shadow-xl ${
                      fxPhase === 'overclock_crit'
                        ? 'bg-amber-400 text-slate-950 ring-2 ring-white'
                        : 'bg-emerald-400 text-slate-950'
                    }`}
                  >
                    {fxPhase === 'overclock_crit' ? 'CRIT ' : ''}+{pointsAwardedDelta} XP
                  </span>
                )}
                {fxPhase === 'boss_counter' && (
                  <span className="animate-damage-float absolute top-1 -right-2 z-30 rounded-lg bg-rose-600 px-2 py-0.5 font-mono text-xs font-black text-white shadow-xl">
                    {stance === 'overclock' ? '-2 ♥' : '-1 ♥'}
                  </span>
                )}
                {fxPhase === 'shield_parry' && (
                  <span className="animate-damage-float absolute top-1 -right-2 z-30 rounded-lg bg-sky-400 px-2 py-0.5 font-mono text-[11px] font-black text-slate-950 shadow-xl">
                    AEGIS!
                  </span>
                )}
              </div>

              <div className="flex-1 min-w-0 space-y-1.5">
                <div className="flex items-center justify-between gap-2">
                  <span className="font-display text-sm font-extrabold text-white truncate">
                    {playerName.trim()
                      ? isMestreGail
                        ? `Mestre ${playerName.trim()}`
                        : `Comandante ${playerName.trim()}`
                      : 'Head de IA'}
                  </span>
                  {!isExamMode && (
                    <span className="font-mono text-xs font-extrabold text-amber-400 tabular-nums shrink-0">
                      {score.toLocaleString('pt-BR')} XP
                    </span>
                  )}
                </div>

                {!isExamMode ? (
                  <div className="flex flex-wrap items-center gap-2">
                    <div className="flex items-center gap-1 rounded-lg bg-slate-950/90 border border-slate-800 px-2 py-1">
                      {[1, 2, 3].map((idx) => (
                        <Heart
                          key={idx}
                          className={`h-4 w-4 transition-transform ${
                            idx <= hearts
                              ? 'text-rose-500 fill-rose-500'
                              : 'text-slate-700 fill-slate-800 scale-90'
                          }`}
                        />
                      ))}
                    </div>

                    <div className="flex items-center gap-1 rounded-lg bg-slate-950/90 border border-slate-800 px-2 py-1">
                      {[1, 2].map((idx) => (
                        <Shield
                          key={idx}
                          className={`h-4 w-4 ${
                            idx <= shields
                              ? 'text-sky-400 fill-sky-400/35'
                              : 'text-slate-700 fill-slate-800/40 scale-90'
                          }`}
                        />
                      ))}
                    </div>

                    <motion.div
                      key={streak}
                      initial={{ scale: 1.2 }}
                      animate={{ scale: 1 }}
                      className="inline-flex items-center gap-1 rounded-lg border border-amber-400/50 bg-amber-400/15 px-2 py-1 font-mono text-[11px] font-black text-amber-300 tabular-nums"
                    >
                      <Flame className="h-3.5 w-3.5 fill-amber-400 text-amber-400" />
                      {currentMultiplier.toFixed(1)}x ({streak})
                    </motion.div>
                  </div>
                ) : (
                  <p className="text-[11px] text-slate-400">
                    Modo Simulado Oficial · Respostas e nota reveladas ao concluir.
                  </p>
                )}
              </div>
            </div>

            {/* CENTER: 4 LIVE CORPORATE WAR ROOM KPI METERS */}
            <div className="lg:col-span-4 rounded-xl border border-slate-800/90 bg-slate-950/90 p-2.5 space-y-2">
              <div className="flex items-center justify-between text-[10px] font-mono uppercase tracking-wider">
                <span className="inline-flex items-center gap-1 font-extrabold text-sky-300">
                  <Gauge className="h-3.5 w-3.5" />
                  SAÚDE DA EMPRESA (WAR ROOM)
                </span>
                {anyDangerMeter && !isExamMode && (
                  <span className="inline-flex items-center gap-1 font-black text-rose-400 animate-pulse">
                    <AlertTriangle className="h-3 w-3" />
                    CRISE ATIVA
                  </span>
                )}
              </div>

              <div className="grid grid-cols-2 gap-x-3 gap-y-1.5">
                {WAR_ROOM_METER_LIST.map((m) => {
                  const val = warRoomMeters[m.key];
                  const delta = lastMeterDelta?.[m.key] ?? 0;
                  const isDanger = val <= 38;
                  const isPrimaryForTurn =
                    crisisProfile?.primaryMeter === m.key ||
                    crisisProfile?.secondaryMeter === m.key;

                  return (
                    <div key={m.key} className="space-y-0.5">
                      <div className="flex items-center justify-between text-[10px] font-mono">
                        <span
                          className={`font-bold truncate ${
                            isDanger
                              ? 'text-rose-400'
                              : isPrimaryForTurn
                              ? 'text-white'
                              : 'text-slate-400'
                          }`}
                        >
                          {m.shortLabel}
                          {isPrimaryForTurn && !submittedRecord ? ' •' : ''}
                        </span>
                        <span className="flex items-center gap-1 tabular-nums">
                          {delta !== 0 && !isExamMode && (
                            <motion.span
                              initial={{ opacity: 0, y: 4 }}
                              animate={{ opacity: 1, y: 0 }}
                              className={`font-black ${
                                delta > 0 ? 'text-emerald-400' : 'text-rose-400'
                              }`}
                            >
                              {delta > 0 ? `+${delta}` : delta}
                            </motion.span>
                          )}
                          <span
                            className={`font-extrabold ${
                              isDanger ? 'text-rose-400' : 'text-slate-200'
                            }`}
                          >
                            {val}%
                          </span>
                        </span>
                      </div>

                      <div className="h-2 w-full overflow-hidden rounded-full bg-slate-800/90">
                        <motion.div
                          initial={false}
                          animate={{ width: `${val}%` }}
                          transition={{ type: 'spring', stiffness: 120, damping: 18 }}
                          className="h-full rounded-full"
                          style={{
                            backgroundColor: isDanger ? '#F43F5E' : m.accentHex,
                          }}
                        />
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>

            {/* RIGHT: Island Guardian Boss + True HP Bar */}
            <div className="lg:col-span-4 flex items-center justify-end gap-3">
              <div className="flex-1 min-w-0 text-right space-y-1.5">
                <div className="truncate">
                  <p className="text-[10px] font-mono font-bold uppercase tracking-wider text-amber-400 truncate">
                    {categoryInfo.bossTitle} · S{categoryInfo.examSectionNumber} (
                    {categoryInfo.examSectionWeightPercent}%)
                  </p>
                  <h2 className="font-display text-sm font-extrabold text-white truncate">
                    {categoryInfo.bossName}
                  </h2>
                </div>

                <div className="space-y-1 rounded-lg bg-slate-950/90 border border-slate-800 px-2.5 py-1.5">
                  <div className="h-2.5 w-full overflow-hidden rounded-full bg-slate-800">
                    <motion.div
                      initial={false}
                      animate={{ width: `${bossHpPercent}%` }}
                      transition={{ type: 'spring', stiffness: 120, damping: 16 }}
                      className="h-full rounded-full bg-gradient-to-r from-rose-600 via-orange-500 to-amber-400"
                    />
                  </div>
                  <div className="flex items-center justify-between text-[10px] font-mono tabular-nums">
                    <span className="text-slate-400">HP REAL DO CHEFÃO</span>
                    <span className="text-rose-400 font-bold">
                      {bossRemainingHp} / {bossMaxHp}
                    </span>
                  </div>
                </div>
              </div>

              <div className="relative shrink-0">
                <BossIllustration
                  categoryId={currentCategory}
                  className="w-16 h-16 sm:w-[70px] sm:h-[70px]"
                  isHit={fxPhase === 'hero_strike' || fxPhase === 'overclock_crit'}
                  isAttacking={fxPhase === 'boss_counter'}
                />
                {(fxPhase === 'hero_strike' || fxPhase === 'overclock_crit') && (
                  <span className="animate-damage-float absolute -top-3 -left-3 rounded-lg bg-rose-600 px-2 py-0.5 font-mono text-xs font-black text-white shadow-xl">
                    {fxPhase === 'overclock_crit' ? '-100 CRIT!' : '-100 HP'}
                  </span>
                )}
              </div>
            </div>
          </div>

          {/* LIVE BOARDROOM EXECUTIVE TICKER / COMBAT BANNER */}
          {!isExamMode && (combatBanner || latestTicker) && (
            <motion.div
              key={combatBanner ? combatBanner.text : latestTicker?.id}
              initial={{ opacity: 0, y: 6 }}
              animate={{ opacity: 1, y: 0 }}
              className={`rounded-xl px-3.5 py-2 text-xs font-bold flex flex-wrap items-center justify-between gap-2 ${
                combatBanner
                  ? combatBanner.type === 'overclock_crit'
                    ? 'bg-amber-400/20 text-amber-200 border border-amber-400/60'
                    : combatBanner.type === 'boss_hit'
                    ? 'bg-emerald-500/20 text-emerald-200 border border-emerald-400/45'
                    : combatBanner.type === 'shield_blocked'
                    ? 'bg-sky-500/20 text-sky-200 border border-sky-400/45'
                    : combatBanner.type === 'tactical_recharge'
                    ? 'bg-amber-500/20 text-amber-200 border border-amber-400/45'
                    : 'bg-rose-500/25 text-rose-200 border border-rose-500/55'
                  : 'bg-slate-950/85 text-slate-300 border border-slate-800'
              }`}
            >
              <div className="flex items-center gap-2 min-w-0">
                {combatBanner ? (
                  <>
                    {(combatBanner.type === 'boss_hit' ||
                      combatBanner.type === 'overclock_crit') && (
                      <Swords className="h-4 w-4 shrink-0" />
                    )}
                    {combatBanner.type === 'shield_blocked' && (
                      <Shield className="h-4 w-4 shrink-0" />
                    )}
                    {combatBanner.type === 'tactical_recharge' && (
                      <RefreshCw className="h-4 w-4 shrink-0" />
                    )}
                    {combatBanner.type === 'heart_lost' && <Zap className="h-4 w-4 shrink-0" />}
                    <span className="truncate">{combatBanner.text}</span>
                  </>
                ) : (
                  <>
                    <Activity className="h-3.5 w-3.5 text-sky-400 shrink-0" />
                    <span className="truncate">{latestTicker?.headline}</span>
                  </>
                )}
              </div>
              {latestTicker && (
                <span className="font-mono text-[11px] font-extrabold text-amber-300 shrink-0">
                  {latestTicker.impactSummary}
                </span>
              )}
            </motion.div>
          )}
        </div>
      </section>

      {/* ZERO-SCROLL INCIDENT DECK (Compact Threat + Prompt + Staggered 2x2 Cards + Overclock Control) */}
      <AnimatePresence mode="wait">
        <motion.section
          key={question.id}
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -10 }}
          transition={{ duration: 0.22 }}
          className="war-surface rounded-2xl border border-slate-800 p-4 sm:p-5 text-white space-y-4"
        >
          {/* Compact Monster Threat Strip (hidden in strict Official Exam Mode) */}
          {!isExamMode && questionMonster && crisisProfile && (
            <QuestionMonsterEncounter
              monster={questionMonster}
              compact
              departmentTag={crisisProfile.departmentTag}
              urgencyLevel={crisisProfile.urgencyLevel}
              incidentCode={crisisProfile.incidentCode}
              state={
                fxPhase === 'hero_strike' ||
                fxPhase === 'overclock_crit' ||
                submittedRecord?.isCorrect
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

          {/* Crisis Prompt Scroll */}
          <div className="space-y-2">
            <div className="flex flex-wrap items-center justify-between gap-2 text-[11px] font-bold">
              <span className="text-sky-400">
                {isMultiSelect
                  ? `DECISÃO COMBINADA · Selecione exatamente ${question.requiredSelections} opções`
                  : isExamMode
                  ? `QUESTÃO ${currentIndex + 1} DE ${totalQuestions} · SEÇÃO ${categoryInfo.examSectionNumber}`
                  : `CENÁRIO DE DECISÃO EXECUTIVA · Pistas-chave destacadas em dourado`}
              </span>
              <span className="hidden sm:inline font-mono text-slate-400">
                [1–{question.options.length}] escolher {!isExamMode && '· [O] Overclock 2x '}· [Enter] confirmar
              </span>
            </div>

            <div className="rounded-xl border border-slate-700/80 bg-slate-950/90 p-4 sm:p-5">
              <h1 className="font-display text-base sm:text-lg font-semibold text-white leading-relaxed">
                {isExamMode ? question.prompt : <HighlightedPrompt text={question.prompt} />}
              </h1>
            </div>
          </div>

          {/* Oracle Hint */}
          {!isExamMode && usedHint && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: 'auto' }}
              className="rounded-xl border border-amber-400/45 bg-amber-500/10 p-3.5 flex items-start gap-2.5"
            >
              <Lightbulb className="h-4 w-4 text-amber-400 shrink-0 mt-0.5" />
              <div className="text-xs sm:text-sm text-amber-100 leading-relaxed">
                <span className="font-bold text-amber-300">Briefing do Oráculo: </span>
                {question.hint}
              </div>
            </motion.div>
          )}

          {/* 2x2 Staggered Decision Cards */}
          <div
            className="grid gap-3 md:grid-cols-2"
            role="group"
            aria-label="Cartas de decisão"
          >
            {question.options.map((option, idx) => {
              const isSelected = selectedIds.includes(option.id);
              const letter = OPTION_LETTERS[idx] ?? String(idx + 1);

              let cardClasses =
                'border-slate-700/85 war-card hover:border-sky-400/80 hover:-translate-y-0.5';
              let runeClasses = 'border-slate-600 bg-slate-950 text-sky-300';
              let statusLabel: string | null = null;

              if (!submittedRecord && isSelected) {
                cardClasses =
                  stance === 'overclock'
                    ? 'border-amber-400 bg-gradient-to-b from-amber-950/60 to-slate-950 ring-2 ring-amber-400/70 -translate-y-0.5 shadow-xl'
                    : 'border-sky-400 bg-gradient-to-b from-sky-950/80 to-slate-950 ring-2 ring-sky-400/60 -translate-y-0.5 shadow-xl';
                runeClasses =
                  stance === 'overclock'
                    ? 'border-amber-300 bg-amber-400 text-slate-950'
                    : 'border-sky-300 bg-sky-400 text-slate-950';
              } else if (submittedRecord && !isExamMode) {
                if (option.isCorrect && isSelected) {
                  cardClasses =
                    'border-emerald-400 bg-gradient-to-b from-emerald-950/85 to-slate-950 ring-2 ring-emerald-400/60';
                  runeClasses = 'border-emerald-200 bg-emerald-400 text-slate-950';
                  statusLabel = 'DECISÃO CERTEIRA · Ameaça Contida';
                } else if (option.isCorrect && !isSelected) {
                  cardClasses =
                    'border-emerald-400/80 bg-gradient-to-b from-emerald-950/55 to-slate-950';
                  runeClasses = 'border-emerald-300 bg-emerald-500 text-slate-950';
                  statusLabel = 'DECISÃO CORRETA · Ponto Fraco';
                } else if (!option.isCorrect && isSelected) {
                  cardClasses =
                    'border-rose-500 bg-gradient-to-b from-rose-950/80 to-slate-950 ring-2 ring-rose-500/50';
                  runeClasses = 'border-rose-300 bg-rose-500 text-white';
                  statusLabel = 'DECISÃO ARRISCADA · Veja o diagnóstico';
                } else {
                  cardClasses = 'border-slate-800/75 bg-slate-950/40 opacity-45';
                  runeClasses = 'border-slate-800 bg-slate-950 text-slate-600';
                }
              }

              return (
                <motion.button
                  key={option.id}
                  type="button"
                  initial={{ opacity: 0, y: 8 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ delay: idx * 0.04, duration: 0.2 }}
                  whileTap={!submittedRecord ? { scale: 0.985 } : undefined}
                  disabled={Boolean(submittedRecord)}
                  onClick={() => handleSelectOption(option.id)}
                  className={`group relative flex flex-col justify-between text-left rounded-xl border-2 p-3.5 sm:p-4 transition-all duration-150 ${cardClasses} ${
                    submittedRecord ? 'cursor-default' : 'cursor-pointer'
                  }`}
                >
                  <div className="flex items-start gap-3">
                    <span
                      className={`inline-flex h-8 w-8 shrink-0 items-center justify-center rounded-lg border font-mono text-xs font-black transition-colors ${runeClasses}`}
                    >
                      {letter}
                    </span>
                    <p className="text-sm text-slate-100 leading-snug font-medium">
                      {option.text}
                    </p>
                  </div>

                  {statusLabel && (
                    <div className="mt-2.5 pt-2 border-t border-slate-700/60 flex items-center gap-1.5">
                      {option.isCorrect ? (
                        <CheckCircle2 className="h-3.5 w-3.5 text-emerald-400 shrink-0" />
                      ) : (
                        <XCircle className="h-3.5 w-3.5 text-rose-400 shrink-0" />
                      )}
                      <span
                        className={`text-[11px] font-extrabold ${
                          option.isCorrect ? 'text-emerald-300' : 'text-rose-300'
                        }`}
                      >
                        {statusLabel}
                      </span>
                    </div>
                  )}
                </motion.button>
              );
            })}
          </div>

          {/* Action Bar + Executive Overclock Toggle */}
          <div className="pt-3 flex flex-wrap items-center justify-between gap-3 border-t border-slate-800">
            {!submittedRecord ? (
              <>
                <div className="flex flex-wrap items-center gap-2">
                  {!isExamMode && (
                    <>
                      <button
                        type="button"
                        disabled={usedHint}
                        onClick={() => setUsedHint(true)}
                        className={`inline-flex items-center gap-1.5 rounded-xl border px-3.5 py-2 text-xs font-bold transition-colors ${
                          usedHint
                            ? 'border-slate-800 bg-slate-950 text-slate-600 cursor-not-allowed'
                            : 'border-amber-500/40 bg-amber-500/10 text-amber-300 hover:bg-amber-500/20 cursor-pointer'
                        }`}
                      >
                        <Lightbulb className="h-3.5 w-3.5" />
                        {usedHint ? 'Oráculo Usado (-30% XP)' : 'Dica do Oráculo'}
                      </button>

                      <button
                        type="button"
                        onClick={handleToggleOverclock}
                        title="Aposta de Confiança: se acertar ganha +80% XP e quase o dobro de ganho nos KPIs; se errar sofre dano dobrado!"
                        className={`inline-flex items-center gap-1.5 rounded-xl border px-3.5 py-2 text-xs font-extrabold transition-all cursor-pointer ${
                          stance === 'overclock'
                            ? 'border-amber-400 bg-amber-400 text-slate-950 shadow-lg'
                            : 'border-slate-700 bg-slate-800/90 text-slate-200 hover:border-amber-400/60'
                        }`}
                      >
                        <Zap className="h-3.5 w-3.5" />
                        {stance === 'overclock'
                          ? 'Assinatura Executiva 2x: ARMADA!'
                          : 'Assinatura Executiva (2x Risco)'}
                      </button>
                    </>
                  )}
                </div>

                <button
                  type="button"
                  disabled={!canSubmit}
                  onClick={handleConfirm}
                  className={`inline-flex items-center gap-2 rounded-xl px-7 py-3 text-sm font-extrabold transition-all whitespace-nowrap shrink-0 ${
                    canSubmit
                      ? stance === 'overclock'
                        ? 'bg-gradient-to-r from-amber-400 via-orange-400 to-rose-500 text-slate-950 hover:brightness-110 shadow-xl cursor-pointer'
                        : 'bg-gradient-to-r from-amber-400 to-orange-500 text-slate-950 hover:brightness-110 shadow-lg cursor-pointer'
                      : 'bg-slate-800 text-slate-500 cursor-not-allowed'
                  }`}
                >
                  <Swords className="h-4 w-4" />
                  {isExamMode
                    ? currentIndex + 1 >= totalQuestions
                      ? 'Confirmar e Finalizar Simulado'
                      : 'Confirmar Resposta'
                    : stance === 'overclock'
                    ? 'Assinar Decisão Crítica (2x)!'
                    : 'Executar Decisão!'}
                </button>
              </>
            ) : !isExamMode ? (
              <div className="w-full flex flex-wrap items-center justify-between gap-3">
                <span className="text-xs text-slate-400">
                  Pressione <kbd className="font-mono font-bold text-amber-400">Enter</kbd> para o próximo incidente
                </span>
                <button
                  type="button"
                  onClick={handleAdvance}
                  className="inline-flex items-center gap-2 rounded-xl bg-amber-400 px-7 py-3 text-sm font-extrabold text-slate-950 hover:bg-amber-300 transition-colors cursor-pointer shadow-lg"
                >
                  {currentIndex + 1 >= totalQuestions
                    ? 'Ver Veredito da Diretoria & Troféus'
                    : 'Próximo Incidente'}
                  <ArrowRight className="h-4 w-4" />
                </button>
              </div>
            ) : null}
          </div>
        </motion.section>
      </AnimatePresence>

      {/* POST-TURN VISUAL & AUDIO MEMORY ANCHOR + PEDAGOGICAL DIAGNOSIS */}
      {submittedRecord && !isExamMode && (
        <section role="region" aria-live="polite" className="space-y-4">
          {visualMnemonic && (
            <VisualMemoryAnchor
              mnemonic={visualMnemonic}
              isSuccess={submittedRecord.isCorrect}
              mutedFx={muted}
            />
          )}

          <div
            className={`rounded-2xl border p-5 sm:p-6 space-y-4 ${
              submittedRecord.isCorrect
                ? 'border-emerald-500/45 bg-slate-900 text-white'
                : 'border-rose-500/55 bg-slate-900 text-white'
            }`}
          >
            {submittedRecord.isCorrect ? (
              <>
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div className="flex items-center gap-2 text-emerald-400">
                    <Sparkles className="h-5 w-5 shrink-0" />
                    <h2 className="font-display text-base sm:text-lg font-bold">
                      Decisão Validada! Explicação Pedagógica GAIL:
                    </h2>
                  </div>
                  <span className="font-mono text-sm font-bold tabular-nums text-emerald-400">
                    +{pointsAwardedDelta} XP
                  </span>
                </div>
                <p className="text-sm text-slate-200 leading-relaxed">
                  {question.pedagogicalExplanation}
                </p>
              </>
            ) : (
              <>
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div className="flex items-center gap-2 text-rose-400">
                    <XCircle className="h-5 w-5 shrink-0" />
                    <h2 className="font-display text-base sm:text-lg font-bold">
                      Diagnóstico da Crise — Por que falhou e qual decisão resolve:
                    </h2>
                  </div>
                  <span className="text-xs font-semibold text-amber-300">
                    Salva na Arena de Revanche
                  </span>
                </div>

                {wrongChosenOptions.length > 0 && (
                  <div className="space-y-2.5 rounded-xl border border-rose-500/35 bg-rose-950/30 p-4">
                    <p className="text-[11px] font-bold uppercase tracking-wider text-rose-300">
                      Por que sua escolha não resolve:
                    </p>
                    {wrongChosenOptions.map((wrongOpt) => (
                      <div key={wrongOpt.id} className="space-y-0.5">
                        <p className="text-sm font-bold text-white">“{wrongOpt.text}”</p>
                        <p className="text-xs sm:text-sm text-rose-100/90 leading-relaxed">
                          {wrongOpt.wrongReason ??
                            'Esta alternativa não resolve o requisito central do cenário.'}
                        </p>
                      </div>
                    ))}
                  </div>
                )}

                {isMultiSelect &&
                  missedCorrectOptions.length > 0 &&
                  wrongChosenOptions.length === 0 && (
                    <div className="rounded-xl border border-rose-500/35 bg-rose-950/30 p-3.5 text-sm text-rose-100">
                      Nesta decisão combinada, faltou selecionar todas as opções corretas exigidas.
                    </div>
                  )}

                <div className="space-y-2.5 rounded-xl border border-emerald-500/35 bg-emerald-950/25 p-4">
                  <p className="inline-flex items-center gap-1.5 text-[11px] font-bold uppercase tracking-wider text-emerald-300">
                    <CheckCircle2 className="h-4 w-4" />
                    {correctOptions.length > 1 ? 'Decisões Corretas' : 'Decisão Correta'}
                  </p>
                  <ul className="space-y-1">
                    {correctOptions.map((cOpt) => (
                      <li key={cOpt.id} className="text-sm font-bold text-white">
                        • {cOpt.text}
                      </li>
                    ))}
                  </ul>
                  <p className="pt-2 border-t border-emerald-500/20 text-xs sm:text-sm text-slate-200 leading-relaxed">
                    {question.pedagogicalExplanation}
                  </p>
                </div>
              </>
            )}
          </div>
        </section>
      )}
    </main>
  );
}
