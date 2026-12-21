import { useCallback, useEffect, useState } from 'react';
import { CommanderProfileModal } from './components/CommanderProfileModal';
import { GameView } from './components/GameView';
import { GrimoireModal } from './components/GrimoireModal';
import { Header } from './components/Header';
import { HomeView } from './components/HomeView';
import { SummaryView } from './components/SummaryView';
import { TeamDashboardModal } from './components/TeamDashboardModal';
import { CATEGORIES } from './data/categories';
import { ALL_QUESTIONS, getQuestionsByCategory } from './data/questions';
import {
  AnswerRecord,
  CategoryId,
  CertificationScenarioId,
  CommanderAvatarId,
  GameMode,
  GameScreen,
  OfficialCertificateAttachment,
  PlayerProfile,
  SavedGameState,
} from './types/quiz';
import {
  computeSessionWeightedExamScore,
  computeWeightedExamSimulationFromMastered,
} from './utils/scoring';
import {
  loadActiveRun,
  loadBestScore,
  loadConqueredIslands,
  loadMasteredIds,
  loadMissedIds,
  loadMuted,
  loadPlayerProfile,
  resetAllPlayerStorage,
  saveActiveRun,
  saveBestScore,
  saveConqueredIslands,
  saveMasteredIds,
  saveMissedIds,
  saveMuted,
  savePlayerProfile,
  syncProfileToTeamServer,
} from './utils/storage';

function shuffleArray<T>(items: T[]): T[] {
  const copy = [...items];
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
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
  const [shuffleQuestions, setShuffleQuestions] = useState<boolean>(false);
  const [isGrimoireOpen, setIsGrimoireOpen] = useState<boolean>(false);

  // Player Profile & Modals
  const [playerProfile, setPlayerProfile] = useState<PlayerProfile>(() =>
    loadPlayerProfile()
  );
  const [isProfileModalOpen, setIsProfileModalOpen] = useState<boolean>(
    () => !loadPlayerProfile().playerName.trim()
  );
  const [isTeamDashboardOpen, setIsTeamDashboardOpen] = useState<boolean>(false);

  // Active battle state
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

  const updateAndSyncProfile = useCallback(
    (patch: Partial<PlayerProfile>) => {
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
    },
    []
  );

  // Sync existing profile on first mount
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
        missedQuestionIds: missedIds,
        completedAt: nextState.completedAt,
      };
      setSavedRun(fullState);
      saveActiveRun(fullState);
    },
    [missedIds]
  );

  const launchRun = (
    runMode: GameMode,
    ids: string[],
    category: CategoryId | null = null
  ) => {
    if (!playerProfile.playerName.trim()) {
      setIsProfileModalOpen(true);
    }
    const orderedIds = shuffleQuestions ? shuffleArray(ids) : ids;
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
      completedAt: null,
    });
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleStartFull = () => {
    setActiveScenarioId('gail');
    launchRun(
      'full',
      ALL_QUESTIONS.map((q) => q.id),
      null
    );
  };

  const handleStartCategory = (categoryId: CategoryId) => {
    setActiveScenarioId('gail');
    const ids = getQuestionsByCategory(categoryId).map((q) => q.id);
    launchRun('category', ids, categoryId);
  };

  const handleStartReview = () => {
    if (missedIds.length === 0) return;
    setActiveScenarioId('gail');
    launchRun('review', missedIds, null);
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
    setScreen('playing');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleSubmitAnswer = (
    record: AnswerRecord,
    nextStreak: number,
    nextHearts: number,
    nextShields: number,
    nextRecharges: number
  ) => {
    if (answers.some((a) => a.questionId === record.questionId)) return;

    const nextAnswers = [...answers, record];
    const nextScore = score + record.pointsEarned;
    const nextBestStreak = Math.max(bestStreak, nextStreak);

    setAnswers(nextAnswers);
    setScore(nextScore);
    setStreak(nextStreak);
    setBestStreak(nextBestStreak);
    setHearts(nextHearts);
    setShields(nextShields);
    setRechargesUsed(nextRecharges);

    const updatedBestXp = Math.max(bestScore, nextScore);
    if (nextScore > bestScore) {
      setBestScore(nextScore);
      saveBestScore(nextScore);
    }

    let nextMasteredList = masteredIds;
    if (record.isCorrect) {
      if (!masteredIds.includes(record.questionId)) {
        nextMasteredList = [...masteredIds, record.questionId];
        setMasteredIds(nextMasteredList);
        saveMasteredIds(nextMasteredList);
      }
    }

    let updatedMissed = missedIds;
    if (!record.isCorrect) {
      if (!missedIds.includes(record.questionId)) {
        updatedMissed = [...missedIds, record.questionId];
      }
    } else if (mode === 'review') {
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
      completedAt: null,
    });
  };

  const handleNextQuestion = () => {
    if (currentIndex + 1 >= questionIds.length) {
      let updatedConquered = conqueredIslands;
      if (mode === 'category' && selectedCategory) {
        if (!conqueredIslands.includes(selectedCategory)) {
          updatedConquered = [...conqueredIslands, selectedCategory];
          setConqueredIslands(updatedConquered);
          saveConqueredIslands(updatedConquered);
        }
      } else if (mode === 'full') {
        const allCats = CATEGORIES.map((c) => c.id);
        updatedConquered = allCats;
        setConqueredIslands(allCats);
        saveConqueredIslands(allCats);
      }

      const sessionExam = computeSessionWeightedExamScore(questionIds, answers);
      const overallExam = computeWeightedExamSimulationFromMastered(masteredIds);
      const newHighestWeighted = Math.max(
        playerProfile.highestWeightedScore,
        sessionExam.totalScaledScore,
        overallExam.totalScaledScore
      );

      // Award Mestre GAIL title upon completing the game and obtaining the score
      const achievedMestreGail =
        playerProfile.isMestreGail ||
        mode === 'full' ||
        sessionExam.totalScaledScore >= 700 ||
        overallExam.totalScaledScore >= 700;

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
        completedAt: Date.now(),
      });
      setScreen('summary');
      window.scrollTo({ top: 0, behavior: 'smooth' });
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
    setScreen('home');
    setIsProfileModalOpen(true);
  };

  const handleUpdateCertificate = (cert: OfficialCertificateAttachment) => {
    updateAndSyncProfile({
      officialCertificate: cert,
    });
  };

  const handleToggleMuted = () => {
    const next = !muted;
    setMuted(next);
    saveMuted(next);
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
    } else if (mode === 'review') {
      launchRun('review', questionIds, null);
    } else {
      handleStartFull();
    }
  };

  useEffect(() => {
    document.title = 'GAIL Quest — A Odisséia do Generative AI Leader';
  }, []);

  return (
    <div className="min-h-screen flex flex-col bg-[#070D19] text-slate-100">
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
      />

      <div className="flex-1">
        {screen === 'home' && (
          <HomeView
            savedRun={savedRun}
            missedIds={missedIds}
            masteredIds={masteredIds}
            conqueredIslands={conqueredIslands}
            bestScore={bestScore}
            playerProfile={playerProfile}
            activeScenarioId={activeScenarioId}
            shuffleQuestions={shuffleQuestions}
            onSelectScenario={setActiveScenarioId}
            onSelectAvatar={handleSelectAvatar}
            onToggleShuffle={setShuffleQuestions}
            onStartFull={handleStartFull}
            onResumeRun={handleResumeRun}
            onStartCategory={handleStartCategory}
            onStartReview={handleStartReview}
            onClearMissed={handleClearMissed}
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
            muted={muted}
            playerName={playerProfile.playerName}
            avatarId={playerProfile.avatarId}
            isMestreGail={playerProfile.isMestreGail}
            onToggleMuted={handleToggleMuted}
            onOpenGrimoire={() => setIsGrimoireOpen(true)}
            onSubmitAnswer={handleSubmitAnswer}
            onNextQuestion={handleNextQuestion}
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
        onClose={() => setIsTeamDashboardOpen(false)}
      />

      <footer className="border-t border-slate-800 bg-slate-950 mt-12">
        <div className="mx-auto max-w-[1240px] px-6 py-5 flex flex-wrap items-center justify-between gap-4 text-xs text-slate-400">
          <span>
            GAIL Quest · Ecossistema de Certificações Google Cloud & Painel Geral da Equipe
          </span>
          <span>
            {ALL_QUESTIONS.length} desafios oficiais GAIL com Âncoras Visuais e Mestre Orion
          </span>
        </div>
      </footer>
    </div>
  );
}
