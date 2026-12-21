import { useCallback, useEffect, useState } from 'react';
import { BetaFeedbackModal } from './components/BetaFeedbackModal';
import { CommanderProfileModal } from './components/CommanderProfileModal';
import { GameView } from './components/GameView';
import { GrimoireModal } from './components/GrimoireModal';
import { Header } from './components/Header';
import { HomeView } from './components/HomeView';
import { SummaryView } from './components/SummaryView';
import { TeamDashboardModal } from './components/TeamDashboardModal';
import { CATEGORIES } from './data/categories';
import {
  ALL_QUESTIONS,
  getCampaignOrderedQuestionIds,
  getQuestionsByCategory,
} from './data/questions';
import {
  AnswerRecord,
  BoardroomTickerEvent,
  CategoryId,
  CertificationScenarioId,
  CommanderAvatarId,
  GameMode,
  GameScreen,
  IslandMedal,
  OfficialCertificateAttachment,
  PlayerProfile,
  SavedGameState,
  WarRoomMeters,
} from './types/quiz';
import {
  computeCategoryStats,
  computeIslandMedal,
  computeSessionWeightedExamScore,
  computeWeightedExamSimulationFromMastered,
} from './utils/scoring';
import {
  loadActiveRun,
  loadAutoVoiceHook,
  loadBestScore,
  loadConqueredIslands,
  loadMasteredIds,
  loadMissedIds,
  loadMuted,
  loadPlayerProfile,
  resetAllPlayerStorage,
  saveActiveRun,
  saveAutoVoiceHook,
  saveBestScore,
  saveConqueredIslands,
  saveMasteredIds,
  saveMissedIds,
  saveMuted,
  savePlayerProfile,
  submitDailyRaidResult,
  syncProfileToTeamServer,
} from './utils/storage';
import {
  buildOfficialExamQuestionIds,
  computeWarRoomAverage,
  getDailyRaidQuestionIds,
  getTodayDateKey,
  INITIAL_WAR_ROOM_METERS,
} from './utils/warRoomEngine';

function shuffleArray<T>(items: T[]): T[] {
  const copy = [...items];
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

const MEDAL_RANK: Record<IslandMedal, number> = {
  none: 0,
  bronze: 1,
  silver: 2,
  gold: 3,
  perfect: 4,
};

function isYesterday(dateStr: string, todayStr: string): boolean {
  const d1 = new Date(`${dateStr}T00:00:00`);
  const d2 = new Date(`${todayStr}T00:00:00`);
  const diffDays = Math.round((d2.getTime() - d1.getTime()) / (1000 * 60 * 60 * 24));
  return diffDays === 1;
}

export default function App() {
  const [screen, setScreen] = useState<GameScreen>('home');
  const [activeScenarioId, setActiveScenarioId] =
    useState<CertificationScenarioId>('gail');
  const [savedRun, setSavedRun] = useState<SavedGameState | null>(() => loadActiveRun());
  const [missedIds, setMissedIds] = useState<string[]>(() => loadMissedIds());
  const [masteredIds, setMasteredIds] = useState<string[]>(() => loadMasteredIds());
  const [conqueredIslands, setConqueredIslands] = useState<CategoryId[]>(() =>
    loadConqueredIslands()
  );
  const [bestScore, setBestScore] = useState<number>(() => loadBestScore());
  const [muted, setMuted] = useState<boolean>(() => loadMuted());
  const [autoVoiceHook, setAutoVoiceHook] = useState<boolean>(() => loadAutoVoiceHook());
  const [shuffleQuestions, setShuffleQuestions] = useState<boolean>(false);

  // Modals
  const [isGrimoireOpen, setIsGrimoireOpen] = useState<boolean>(false);
  const [playerProfile, setPlayerProfile] = useState<PlayerProfile>(() =>
    loadPlayerProfile()
  );
  const [isProfileModalOpen, setIsProfileModalOpen] = useState<boolean>(
    () => !loadPlayerProfile().playerName.trim()
  );
  const [isTeamDashboardOpen, setIsTeamDashboardOpen] = useState<boolean>(false);
  const [isBetaFeedbackOpen, setIsBetaFeedbackOpen] = useState<boolean>(false);

  // Active battle / War Room state
  const [mode, setMode] = useState<GameMode>('full');
  const [selectedCategory, setSelectedCategory] = useState<CategoryId | null>(null);
  const [questionIds, setQuestionIds] = useState<string[]>([]);
  const [currentIndex, setCurrentIndex] = useState<number>(0);
  const [score, setScore] = useState<number>(0);
  const [streak, setStreak] = useState<number>(0);
  const [bestStreak, setBestStreak] = useState<number>(0);
  const [hearts, setHearts] = useState<number>(3);
  const [shields, setShields] = useState<number>(1);
  const [rechargesUsed, setRechargesUsed] = useState<number>(0);
  const [answers, setAnswers] = useState<AnswerRecord[]>([]);
  const [warRoomMeters, setWarRoomMeters] = useState<WarRoomMeters>({
    ...INITIAL_WAR_ROOM_METERS,
  });
  const [boardroomLog, setBoardroomLog] = useState<BoardroomTickerEvent[]>([]);
  const [timeLimitSeconds, setTimeLimitSeconds] = useState<number | null>(null);
  const [startedAt, setStartedAt] = useState<number>(Date.now());

  const hasOpenModal =
    isGrimoireOpen || isProfileModalOpen || isTeamDashboardOpen || isBetaFeedbackOpen;

  const updateAndSyncProfile = useCallback((patch: Partial<PlayerProfile>) => {
    setPlayerProfile((prev) => {
      const next: PlayerProfile = {
        ...prev,
        ...patch,
        updatedAt: Date.now(),
      };
      savePlayerProfile(next);
      if (next.playerName.trim()) {
        syncProfileToTeamServer(next).catch(() => {});
      }
      return next;
    });
  }, []);

  useEffect(() => {
    if (playerProfile.playerName.trim()) {
      syncProfileToTeamServer(playerProfile).catch(() => {});
    }
  }, []);

  const persistRun = useCallback(
    (nextState: {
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
      warRoomMeters: WarRoomMeters;
      boardroomLog: BoardroomTickerEvent[];
      timeLimitSeconds: number | null;
      startedAt: number;
      mode: GameMode;
      selectedCategory: CategoryId | null;
      completedAt: number | null;
    }) => {
      const fullState: SavedGameState = {
        mode: nextState.mode,
        selectedCategory: nextState.selectedCategory,
        questionIds: nextState.questionIds,
        currentIndex: nextState.currentIndex,
        score: nextState.score,
        streak: nextState.streak,
        bestStreak: nextState.bestStreak,
        hearts: nextState.hearts,
        shields: nextState.shields,
        rechargesUsed: nextState.rechargesUsed,
        answers: nextState.answers,
        missedQuestionIds: nextState.missedQuestionIds,
        warRoomMeters: nextState.warRoomMeters,
        boardroomLog: nextState.boardroomLog,
        timeLimitSeconds: nextState.timeLimitSeconds,
        startedAt: nextState.startedAt,
        completedAt: nextState.completedAt,
      };
      setSavedRun(fullState);
      saveActiveRun(fullState);
    },
    []
  );

  const launchRun = (
    runMode: GameMode,
    ids: string[],
    category: CategoryId | null = null,
    opts?: { allowShuffle?: boolean; timeLimitSeconds?: number | null }
  ) => {
    if (!playerProfile.playerName.trim()) {
      setIsProfileModalOpen(true);
    }
    const orderedIds =
      opts?.allowShuffle && shuffleQuestions ? shuffleArray(ids) : ids;
    const now = Date.now();
    const freshMeters = { ...INITIAL_WAR_ROOM_METERS };
    const limit = opts?.timeLimitSeconds ?? null;

    setMode(runMode);
    setSelectedCategory(category);
    setQuestionIds(orderedIds);
    setCurrentIndex(0);
    setScore(0);
    setStreak(0);
    setBestStreak(0);
    setHearts(3);
    setShields(1);
    setRechargesUsed(0);
    setAnswers([]);
    setWarRoomMeters(freshMeters);
    setBoardroomLog([]);
    setTimeLimitSeconds(limit);
    setStartedAt(now);
    setScreen('playing');

    persistRun({
      mode: runMode,
      selectedCategory: category,
      questionIds: orderedIds,
      currentIndex: 0,
      score: 0,
      streak: 0,
      bestStreak: 0,
      hearts: 3,
      shields: 1,
      rechargesUsed: 0,
      answers: [],
      missedQuestionIds: missedIds,
      warRoomMeters: freshMeters,
      boardroomLog: [],
      timeLimitSeconds: limit,
      startedAt: now,
      completedAt: null,
    });
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  // BUG #2 FIX: Campaign uses true Island 01 -> Island 07 progression!
  const handleStartFull = () => {
    setActiveScenarioId('gail');
    launchRun('full', getCampaignOrderedQuestionIds(), null, { allowShuffle: true });
  };

  const handleStartCategory = (categoryId: CategoryId) => {
    setActiveScenarioId('gail');
    const ids = getQuestionsByCategory(categoryId).map((q) => q.id);
    launchRun('category', ids, categoryId, { allowShuffle: true });
  };

  const handleStartDailyRaid = () => {
    setActiveScenarioId('gail');
    launchRun('daily', getDailyRaidQuestionIds(), null, { allowShuffle: false });
  };

  const handleStartOfficialExam = () => {
    setActiveScenarioId('gail');
    launchRun('exam', buildOfficialExamQuestionIds(), null, {
      allowShuffle: false,
      timeLimitSeconds: 60 * 60, // 60 minutes
    });
  };

  const handleStartReview = () => {
    if (missedIds.length === 0) return;
    setActiveScenarioId('gail');
    launchRun('review', missedIds, null, { allowShuffle: false });
  };

  const handleResumeRun = () => {
    if (!savedRun) return;
    setActiveScenarioId('gail');
    setMode(savedRun.mode);
    setSelectedCategory(savedRun.selectedCategory);
    setQuestionIds(savedRun.questionIds);
    setCurrentIndex(savedRun.currentIndex);
    setScore(savedRun.score);
    setStreak(savedRun.streak);
    setBestStreak(savedRun.bestStreak);
    setHearts(savedRun.hearts ?? 3);
    setShields(savedRun.shields ?? 1);
    setRechargesUsed(savedRun.rechargesUsed ?? 0);
    setAnswers(savedRun.answers);
    setWarRoomMeters(savedRun.warRoomMeters ?? { ...INITIAL_WAR_ROOM_METERS });
    setBoardroomLog(savedRun.boardroomLog ?? []);
    setTimeLimitSeconds(savedRun.timeLimitSeconds ?? null);
    setStartedAt(savedRun.startedAt ?? Date.now());
    setScreen('playing');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleSubmitAnswer = (
    record: AnswerRecord,
    nextStreak: number,
    nextHearts: number,
    nextShields: number,
    nextRecharges: number,
    nextMeters: WarRoomMeters,
    tickerEvent: BoardroomTickerEvent
  ) => {
    if (answers.some((a) => a.questionId === record.questionId)) return;

    const nextAnswers = [...answers, record];
    const nextScore = score + record.pointsEarned;
    const nextBestStreak = Math.max(bestStreak, nextStreak);
    const nextLog = [tickerEvent, ...boardroomLog].slice(0, 20);

    setAnswers(nextAnswers);
    setScore(nextScore);
    setStreak(nextStreak);
    setBestStreak(nextBestStreak);
    setHearts(nextHearts);
    setShields(nextShields);
    setRechargesUsed(nextRecharges);
    setWarRoomMeters(nextMeters);
    setBoardroomLog(nextLog);

    const updatedBestXp = Math.max(bestScore, nextScore);
    if (nextScore > bestScore) {
      setBestScore(nextScore);
      saveBestScore(nextScore);
    }

    let nextMasteredList = masteredIds;
    if (record.isCorrect && !masteredIds.includes(record.questionId)) {
      nextMasteredList = [...masteredIds, record.questionId];
      setMasteredIds(nextMasteredList);
      saveMasteredIds(nextMasteredList);
    }

    // BUG #7 FIX: Correct answer in ANY mode removes the question from missedIds (no stale closure)
    let updatedMissed = missedIds;
    if (!record.isCorrect) {
      if (!missedIds.includes(record.questionId)) {
        updatedMissed = [...missedIds, record.questionId];
      }
    } else if (missedIds.includes(record.questionId)) {
      updatedMissed = missedIds.filter((id) => id !== record.questionId);
    }

    if (updatedMissed !== missedIds) {
      setMissedIds(updatedMissed);
      saveMissedIds(updatedMissed);
    }

    const overallWeighted =
      computeWeightedExamSimulationFromMastered(nextMasteredList).totalScaledScore;

    updateAndSyncProfile({
      bestXpScore: updatedBestXp,
      masteredQuestionsCount: nextMasteredList.length,
      highestWeightedScore: Math.max(
        playerProfile.highestWeightedScore,
        overallWeighted
      ),
    });

    persistRun({
      mode,
      selectedCategory,
      questionIds,
      currentIndex,
      score: nextScore,
      streak: nextStreak,
      bestStreak: nextBestStreak,
      hearts: nextHearts,
      shields: nextShields,
      rechargesUsed: nextRecharges,
      answers: nextAnswers,
      missedQuestionIds: updatedMissed,
      warRoomMeters: nextMeters,
      boardroomLog: nextLog,
      timeLimitSeconds,
      startedAt,
      completedAt: null,
    });
  };

  const finishCurrentRun = useCallback(() => {
    // BUG #3 FIX: Only conquer islands with >= 70% accuracy, and compute real Island Medals!
    const catStats = computeCategoryStats(questionIds, answers);
    const updatedConqueredSet = new Set<CategoryId>(conqueredIslands);
    const updatedMedals: Partial<Record<CategoryId, IslandMedal>> = {
      ...(playerProfile.islandMedals ?? {}),
    };

    for (const st of catStats) {
      const fullCatTotal = getQuestionsByCategory(st.categoryId).length;
      if (st.answered >= fullCatTotal) {
        const earnedMedal = computeIslandMedal(st.accuracy, st.answered, fullCatTotal);
        const existingMedal = updatedMedals[st.categoryId] ?? 'none';
        if (MEDAL_RANK[earnedMedal] > MEDAL_RANK[existingMedal]) {
          updatedMedals[st.categoryId] = earnedMedal;
        }
        if (st.accuracy >= 70) {
          updatedConqueredSet.add(st.categoryId);
        }
      }
    }

    // Also conquer any island where >= 70% of all questions are mastered overall
    for (const cat of CATEGORIES) {
      const catQs = getQuestionsByCategory(cat.id);
      const catMastered = catQs.filter((q) => masteredIds.includes(q.id)).length;
      if (catQs.length > 0 && catMastered / catQs.length >= 0.7) {
        updatedConqueredSet.add(cat.id);
      }
    }

    const updatedConquered = Array.from(updatedConqueredSet);
    setConqueredIslands(updatedConquered);
    saveConqueredIslands(updatedConquered);

    const sessionExam = computeSessionWeightedExamScore(questionIds, answers);
    const overallExam = computeWeightedExamSimulationFromMastered(masteredIds);

    // Only count session score toward highestWeightedScore on multi-section runs (full or exam)
    const isFullCoverageRun = mode === 'full' || mode === 'exam';
    const newHighestWeighted = Math.max(
      playerProfile.highestWeightedScore,
      overallExam.totalScaledScore,
      isFullCoverageRun ? sessionExam.totalScaledScore : 0
    );

    // BUG #3 FIX: Real Mestre GAIL criterion — requires >= 700/1000 on full/exam OR overall mastered!
    const achievedMestreGail =
      playerProfile.isMestreGail ||
      overallExam.totalScaledScore >= 700 ||
      (isFullCoverageRun && sessionExam.totalScaledScore >= 700);

    // Update Daily Raid streak & leaderboard if mode === 'daily'
    let nextDailyStreak = playerProfile.dailyStreak || 0;
    let nextLastDailyDate = playerProfile.lastDailyDate;
    if (mode === 'daily') {
      const todayKey = getTodayDateKey();
      if (playerProfile.lastDailyDate !== todayKey) {
        nextDailyStreak =
          playerProfile.lastDailyDate && isYesterday(playerProfile.lastDailyDate, todayKey)
            ? nextDailyStreak + 1
            : 1;
        nextLastDailyDate = todayKey;
      }
      const totalTimeSec = Math.max(1, Math.round((Date.now() - startedAt) / 1000));
      submitDailyRaidResult({
        playerId: playerProfile.playerId,
        playerName: playerProfile.playerName.trim() || 'Comandante',
        avatarId: playerProfile.avatarId,
        dateKey: todayKey,
        correctCount: answers.filter((a) => a.isCorrect).length,
        totalCount: questionIds.length,
        score,
        warRoomAvg: computeWarRoomAverage(warRoomMeters),
        totalTimeSec,
      }).catch(() => {});
    }

    const totalAnswered = answers.length;
    const accuracy =
      totalAnswered > 0
        ? Math.round((answers.filter((a) => a.isCorrect).length / totalAnswered) * 100)
        : 0;
    const nextHistory = [
      ...(playerProfile.examHistory ?? []),
      {
        date: Date.now(),
        mode,
        weightedScore: sessionExam.totalScaledScore,
        accuracy,
        warRoomAvg: computeWarRoomAverage(warRoomMeters),
      },
    ].slice(-20);

    updateAndSyncProfile({
      isMestreGail: achievedMestreGail,
      mestreGailAwardedAt:
        achievedMestreGail && !playerProfile.mestreGailAwardedAt
          ? Date.now()
          : playerProfile.mestreGailAwardedAt,
      highestWeightedScore: newHighestWeighted,
      bestXpScore: Math.max(bestScore, score),
      conqueredIslandsCount: updatedConquered.length,
      masteredQuestionsCount: masteredIds.length,
      islandMedals: updatedMedals,
      dailyStreak: nextDailyStreak,
      lastDailyDate: nextLastDailyDate,
      examHistory: nextHistory,
    });

    persistRun({
      mode,
      selectedCategory,
      questionIds,
      currentIndex,
      score,
      streak,
      bestStreak,
      hearts,
      shields,
      rechargesUsed,
      answers,
      missedQuestionIds: missedIds,
      warRoomMeters,
      boardroomLog,
      timeLimitSeconds,
      startedAt,
      completedAt: Date.now(),
    });
    setScreen('summary');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }, [
    questionIds,
    answers,
    conqueredIslands,
    playerProfile,
    masteredIds,
    mode,
    startedAt,
    score,
    warRoomMeters,
    bestScore,
    updateAndSyncProfile,
    persistRun,
    selectedCategory,
    currentIndex,
    streak,
    bestStreak,
    hearts,
    shields,
    rechargesUsed,
    missedIds,
    boardroomLog,
    timeLimitSeconds,
  ]);

  const handleNextQuestion = () => {
    if (currentIndex + 1 >= questionIds.length) {
      finishCurrentRun();
    } else {
      const nextIdx = currentIndex + 1;
      setCurrentIndex(nextIdx);
      persistRun({
        mode,
        selectedCategory,
        questionIds,
        currentIndex: nextIdx,
        score,
        streak,
        bestStreak,
        hearts,
        shields,
        rechargesUsed,
        answers,
        missedQuestionIds: missedIds,
        warRoomMeters,
        boardroomLog,
        timeLimitSeconds,
        startedAt,
        completedAt: null,
      });
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }
  };

  const handleSaveCommanderProfile = (
    name: string,
    teamRole: string,
    avatarId: CommanderAvatarId
  ) => {
    const overallExam = computeWeightedExamSimulationFromMastered(masteredIds);
    updateAndSyncProfile({
      playerName: name,
      teamRole,
      avatarId,
      highestWeightedScore: Math.max(
        playerProfile.highestWeightedScore,
        overallExam.totalScaledScore
      ),
      bestXpScore: bestScore,
      conqueredIslandsCount: conqueredIslands.length,
      masteredQuestionsCount: masteredIds.length,
    });
    setIsProfileModalOpen(false);
  };

  const handleSelectAvatar = (avatarId: CommanderAvatarId) => {
    updateAndSyncProfile({ avatarId });
  };

  const handleResetProfile = () => {
    const freshProfile = resetAllPlayerStorage();
    setPlayerProfile(freshProfile);
    setSavedRun(null);
    setMissedIds([]);
    setMasteredIds([]);
    setConqueredIslands([]);
    setBestScore(0);
    setScore(0);
    setStreak(0);
    setBestStreak(0);
    setAnswers([]);
    setWarRoomMeters({ ...INITIAL_WAR_ROOM_METERS });
    setBoardroomLog([]);
    setScreen('home');
    setIsProfileModalOpen(true);
  };

  const handleUpdateCertificate = (cert: OfficialCertificateAttachment) => {
    updateAndSyncProfile({ officialCertificate: cert });
  };

  const handleToggleMuted = () => {
    const next = !muted;
    setMuted(next);
    saveMuted(next);
  };

  const handleToggleAutoVoiceHook = () => {
    const next = !autoVoiceHook;
    setAutoVoiceHook(next);
    saveAutoVoiceHook(next);
  };

  const handleClearMissed = () => {
    setMissedIds([]);
    saveMissedIds([]);
  };

  const handleScrollToSection = (sectionId: string) => {
    if (sectionId === 'ancoras') {
      setIsGrimoireOpen(true);
      return;
    }
    if (screen !== 'home') {
      setScreen('home');
      setTimeout(() => {
        document.getElementById(sectionId)?.scrollIntoView({ behavior: 'smooth' });
      }, 60);
    } else {
      document.getElementById(sectionId)?.scrollIntoView({ behavior: 'smooth' });
    }
  };

  const handlePlayAgain = () => {
    if (mode === 'category' && selectedCategory) {
      handleStartCategory(selectedCategory);
    } else if (mode === 'daily') {
      handleStartDailyRaid();
    } else if (mode === 'exam') {
      handleStartOfficialExam();
    } else if (mode === 'review') {
      launchRun('review', questionIds, null);
    } else {
      handleStartFull();
    }
  };

  useEffect(() => {
    document.title = 'GAIL Quest — War Room · Generative AI Leader';
  }, []);

  const currentQuestionId =
    screen === 'playing' ? questionIds[currentIndex] : undefined;

  return (
    <div className="min-h-screen flex flex-col text-slate-100">
      <Header
        screen={screen}
        missedCount={missedIds.length}
        conqueredCount={conqueredIslands.length}
        playerProfile={playerProfile}
        onNavigateHome={() => {
          setScreen('home');
          window.scrollTo({ top: 0, behavior: 'smooth' });
        }}
        onStartFullGame={handleStartFull}
        onStartReview={handleStartReview}
        onScrollToSection={handleScrollToSection}
        onOpenTeamDashboard={() => setIsTeamDashboardOpen(true)}
        onOpenProfileModal={() => setIsProfileModalOpen(true)}
        onOpenBetaFeedback={() => setIsBetaFeedbackOpen(true)}
      />

      <div className="flex-1">
        {screen === 'home' && (
          <HomeView
            savedRun={savedRun}
            missedIds={missedIds}
            masteredIds={masteredIds}
            conqueredIslands={conqueredIslands}
            bestScore={bestScore}
            muted={muted}
            playerProfile={playerProfile}
            activeScenarioId={activeScenarioId}
            shuffleQuestions={shuffleQuestions}
            onSelectScenario={setActiveScenarioId}
            onSelectAvatar={handleSelectAvatar}
            onToggleShuffle={setShuffleQuestions}
            onStartFull={handleStartFull}
            onStartDailyRaid={handleStartDailyRaid}
            onStartOfficialExam={handleStartOfficialExam}
            onResumeRun={handleResumeRun}
            onStartCategory={handleStartCategory}
            onStartReview={handleStartReview}
            onClearMissed={handleClearMissed}
            onOpenGrimoire={() => setIsGrimoireOpen(true)}
            onOpenProfileModal={() => setIsProfileModalOpen(true)}
            onOpenTeamDashboard={() => setIsTeamDashboardOpen(true)}
          />
        )}

        {screen === 'playing' && (
          <GameView
            mode={mode}
            questionIds={questionIds}
            currentIndex={currentIndex}
            score={score}
            streak={streak}
            hearts={hearts}
            shields={shields}
            rechargesUsed={rechargesUsed}
            answers={answers}
            warRoomMeters={warRoomMeters}
            boardroomLog={boardroomLog}
            timeLimitSeconds={timeLimitSeconds}
            startedAt={startedAt}
            muted={muted}
            autoVoiceHook={autoVoiceHook}
            hasOpenModal={hasOpenModal}
            playerName={playerProfile.playerName}
            avatarId={playerProfile.avatarId}
            isMestreGail={playerProfile.isMestreGail}
            onToggleMuted={handleToggleMuted}
            onToggleAutoVoiceHook={handleToggleAutoVoiceHook}
            onOpenGrimoire={() => setIsGrimoireOpen(true)}
            onSubmitAnswer={handleSubmitAnswer}
            onNextQuestion={handleNextQuestion}
            onFinishExamEarly={finishCurrentRun}
            onPauseAndExit={() => {
              setScreen('home');
              window.scrollTo({ top: 0, behavior: 'smooth' });
            }}
          />
        )}

        {screen === 'summary' && (
          <SummaryView
            mode={mode}
            questionIds={questionIds}
            score={score}
            bestScore={bestScore}
            bestStreak={bestStreak}
            answers={answers}
            warRoomMeters={warRoomMeters}
            boardroomLog={boardroomLog}
            muted={muted}
            playerProfile={playerProfile}
            onUpdateCertificate={handleUpdateCertificate}
            onOpenTeamDashboard={() => setIsTeamDashboardOpen(true)}
            onRetryErrors={(errorIds) => launchRun('review', errorIds, null)}
            onPlayAgain={handlePlayAgain}
            onReturnHome={() => {
              setScreen('home');
              window.scrollTo({ top: 0, behavior: 'smooth' });
            }}
          />
        )}
      </div>

      <GrimoireModal
        isOpen={isGrimoireOpen}
        masteredIds={masteredIds}
        muted={muted}
        onClose={() => setIsGrimoireOpen(false)}
      />

      <CommanderProfileModal
        isOpen={isProfileModalOpen}
        playerProfile={playerProfile}
        isFirstTimeOnboarding={!playerProfile.playerName.trim()}
        onSaveProfile={handleSaveCommanderProfile}
        onResetProfile={handleResetProfile}
        onClose={() => setIsProfileModalOpen(false)}
      />

      <TeamDashboardModal
        isOpen={isTeamDashboardOpen}
        playerProfile={playerProfile}
        onUpdateCertificate={handleUpdateCertificate}
        onOpenProfileModal={() => {
          setIsTeamDashboardOpen(false);
          setIsProfileModalOpen(true);
        }}
        onStartDailyRaid={handleStartDailyRaid}
        onClose={() => setIsTeamDashboardOpen(false)}
      />

      <BetaFeedbackModal
        isOpen={isBetaFeedbackOpen}
        playerProfile={playerProfile}
        screen={screen}
        mode={screen === 'playing' ? mode : undefined}
        questionId={currentQuestionId}
        onClose={() => setIsBetaFeedbackOpen(false)}
      />

      <footer className="border-t border-slate-800/80 bg-slate-950/90 mt-10">
        <div className="mx-auto max-w-[1240px] px-6 py-4 flex flex-wrap items-center justify-between gap-4 text-xs text-slate-400">
          <span>
            GAIL Quest · War Room de Certificação Google Cloud (Playtest Beta)
          </span>
          <span>
            {ALL_QUESTIONS.length} incidentes oficiais · 23 Pílulas Sonoras · Mestre Orion
          </span>
        </div>
      </footer>
    </div>
  );
}
