import { useMemo, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import {
  ArrowRight,
  Award,
  CheckCircle2,
  Clock,
  Compass,
  Construction,
  FileBadge,
  Flame,
  Gauge,
  Heart,
  Layers,
  Play,
  Radio,
  RotateCcw,
  Shield,
  Shuffle,
  Sparkles,
  Swords,
  Trophy,
  UserCheck,
  Users,
  Volume2,
  Zap,
} from 'lucide-react';
import { CATEGORIES, CATEGORY_MAP, OFFICIAL_EXAM_SECTIONS } from '../data/categories';
import {
  CERTIFICATION_SCENARIOS,
  SCENARIO_BY_ID,
} from '../data/certificationScenarios';
import { ALL_QUESTIONS, getQuestionsByCategory } from '../data/questions';
import {
  CategoryId,
  CertificationScenarioId,
  CommanderAvatarId,
  IslandMedal,
  PlayerProfile,
  SavedGameState,
} from '../types/quiz';
import { computeWeightedExamSimulationFromMastered } from '../utils/scoring';
import { formatPlayerTitle } from '../utils/storage';
import { getTodayDateKey } from '../utils/warRoomEngine';
import {
  BossIllustration,
  COMMANDER_AVATARS,
  ExplorerAvatar,
  getCommanderAvatarOption,
} from './BossIllustration';
import { MasterBriefingCutscene } from './MasterBriefingCutscene';
import { UnderConstructionScenarioView } from './UnderConstructionScenarioView';

interface HomeViewProps {
  savedRun: SavedGameState | null;
  missedIds: string[];
  masteredIds: string[];
  conqueredIslands: CategoryId[];
  bestScore: number;
  muted: boolean;
  playerProfile: PlayerProfile;
  activeScenarioId: CertificationScenarioId;
  shuffleQuestions: boolean;
  onSelectScenario: (scenarioId: CertificationScenarioId) => void;
  onSelectAvatar: (avatarId: CommanderAvatarId) => void;
  onToggleShuffle: (value: boolean) => void;
  onStartFull: () => void;
  onStartDailyRaid: () => void;
  onStartOfficialExam: () => void;
  onResumeRun: () => void;
  onStartCategory: (categoryId: CategoryId) => void;
  onStartReview: () => void;
  onClearMissed: () => void;
  onOpenGrimoire: () => void;
  onOpenProfileModal: () => void;
  onOpenTeamDashboard: () => void;
}

type HomeTabId = 'map' | 'modes' | 'readiness' | 'certs';

const MAP_BG_PATH = '/src/assets/images/gail_archipelago_map_bg_1796239375564.jpg';
const MASTER_PORTRAIT_PATH =
  '/src/assets/images/gail_master_mentor_portrait_1796299863006.jpg';

const MEDAL_LABELS: Record<IslandMedal, { text: string; classes: string }> = {
  none: { text: 'Pendente', classes: 'bg-slate-800 text-slate-400' },
  bronze: { text: 'Bronze', classes: 'bg-orange-500/20 text-orange-300 border border-orange-400/40' },
  silver: { text: 'Prata', classes: 'bg-slate-300/20 text-slate-200 border border-slate-300/40' },
  gold: { text: 'Ouro', classes: 'bg-amber-400/20 text-amber-300 border border-amber-400/50' },
  perfect: { text: 'Perfeito ★', classes: 'bg-emerald-400/20 text-emerald-300 border border-emerald-400/50' },
};

export function HomeView({
  savedRun,
  missedIds,
  masteredIds,
  conqueredIslands,
  bestScore,
  muted,
  playerProfile,
  activeScenarioId,
  shuffleQuestions,
  onSelectScenario,
  onSelectAvatar,
  onToggleShuffle,
  onStartFull,
  onStartDailyRaid,
  onStartOfficialExam,
  onResumeRun,
  onStartCategory,
  onStartReview,
  onClearMissed,
  onOpenGrimoire,
  onOpenProfileModal,
  onOpenTeamDashboard,
}: HomeViewProps) {
  const [activeTab, setActiveTab] = useState<HomeTabId>('map');
  const [providerFilter, setProviderFilter] = useState<'all' | 'google_cloud' | 'anthropic'>('all');
  const [selectedIslandId, setSelectedIslandId] = useState<CategoryId>('fundamentos');
  const [previewMasterForIsland, setPreviewMasterForIsland] = useState<CategoryId | null>(null);

  const hasActiveSavedRun = Boolean(
    savedRun && !savedRun.completedAt && savedRun.answers.length < savedRun.questionIds.length
  );
  const savedAnsweredCount = savedRun?.answers.length ?? 0;
  const savedTotalCount = savedRun?.questionIds.length ?? ALL_QUESTIONS.length;

  const selectedIsland = CATEGORY_MAP[selectedIslandId];
  const selectedIslandQuestions = getQuestionsByCategory(selectedIslandId);
  const selectedIslandMastered = selectedIslandQuestions.filter((q) =>
    masteredIds.includes(q.id)
  ).length;
  const selectedMedal: IslandMedal = playerProfile.islandMedals?.[selectedIslandId] ?? 'none';

  const totalMasteredCount = ALL_QUESTIONS.filter((q) => masteredIds.includes(q.id)).length;
  const explorerLevel = Math.min(10, Math.floor(totalMasteredCount / 9) + 1);

  const examSim = useMemo(
    () => computeWeightedExamSimulationFromMastered(masteredIds),
    [masteredIds]
  );

  const commanderDisplayName = formatPlayerTitle(
    playerProfile.playerName,
    playerProfile.isMestreGail
  );
  const activeAvatarOption = getCommanderAvatarOption(playerProfile.avatarId);
  const activeScenario = SCENARIO_BY_ID[activeScenarioId] ?? SCENARIO_BY_ID.gail;
  const todayKey = getTodayDateKey();
  const completedDailyToday = playerProfile.lastDailyDate === todayKey;

  return (
    <main className="mx-auto max-w-[1240px] px-4 sm:px-6 py-6 space-y-6 text-white">
      {/* COMPACT WAR ROOM HERO LAUNCHPAD */}
      <section className="war-surface relative overflow-hidden rounded-3xl border border-slate-800 p-5 sm:p-7">
        <div className="grid gap-6 lg:grid-cols-12 items-center">
          <div className="lg:col-span-7 space-y-4">
            <div className="flex flex-wrap items-center gap-2 text-[11px] font-mono font-bold text-sky-300">
              <span className="rounded-md bg-amber-400/15 border border-amber-400/40 px-2 py-0.5 text-amber-300">
                WAR ROOM · SALA DE CRISE GAIL
              </span>
              <span>4 MEDIDORES VIVOS</span>
              <span aria-hidden="true">·</span>
              <span>ÁUDIO-MEMÓRIA P/ PROVA</span>
            </div>

            <h1 className="font-display text-2xl sm:text-4xl font-extrabold tracking-tight text-white leading-tight">
              Bem-vindo ao War Room,{' '}
              <span className="text-amber-400">{commanderDisplayName}</span>
            </h1>

            <p className="text-sm text-slate-300 leading-relaxed max-w-2xl">
              Assuma o comando como <strong className="text-white">Líder de IA Generativa</strong>:
              equilibre <strong className="text-teal-300">Ética SAIF</strong>,{' '}
              <strong className="text-amber-300">FinOps</strong>,{' '}
              <strong className="text-sky-300">Velocidade</strong> e{' '}
              <strong className="text-emerald-300">Precisão</strong> enquanto neutraliza os 88
              incidentes oficiais da certificação com pílulas sonoras do Mestre Orion.
            </p>

            {/* Primary Action Strip */}
            <div className="pt-1 flex flex-wrap items-center gap-2.5">
              {hasActiveSavedRun ? (
                <>
                  <button
                    type="button"
                    onClick={onResumeRun}
                    className="inline-flex items-center gap-2 rounded-xl bg-amber-400 px-5 py-3 text-sm font-extrabold text-slate-950 transition-all hover:bg-amber-300 shadow-lg cursor-pointer"
                  >
                    <Play className="h-4 w-4 fill-current" />
                    Continuar Missão ({savedAnsweredCount}/{savedTotalCount})
                  </button>
                  <button
                    type="button"
                    onClick={onStartFull}
                    className="inline-flex items-center gap-1.5 rounded-xl border border-slate-700 bg-slate-800 px-4 py-3 text-xs sm:text-sm font-bold text-slate-200 hover:bg-slate-700 cursor-pointer"
                  >
                    <RotateCcw className="h-4 w-4" />
                    Nova Campanha (01→07)
                  </button>
                </>
              ) : (
                <button
                  type="button"
                  onClick={onStartFull}
                  className="inline-flex items-center gap-2 rounded-xl bg-gradient-to-r from-amber-400 to-orange-500 px-6 py-3.5 text-sm font-extrabold text-slate-950 transition-all hover:brightness-110 shadow-lg cursor-pointer"
                >
                  <Swords className="h-4 w-4" />
                  Iniciar Campanha War Room (Ilha 01 → 07)
                  <ArrowRight className="h-4 w-4" />
                </button>
              )}

              <button
                type="button"
                onClick={onStartDailyRaid}
                className="inline-flex items-center gap-2 rounded-xl border border-sky-400/50 bg-sky-500/15 px-4 py-3 text-xs sm:text-sm font-extrabold text-sky-200 hover:bg-sky-500/25 transition-colors cursor-pointer"
              >
                <Flame className="h-4 w-4 text-amber-400" />
                {completedDailyToday ? 'Refazer Crise do Dia (5)' : 'Crise do Dia · 5 Questões'}
              </button>

              <button
                type="button"
                onClick={onStartOfficialExam}
                className="inline-flex items-center gap-1.5 rounded-xl border border-slate-700 bg-slate-900 px-4 py-3 text-xs sm:text-sm font-bold text-slate-200 hover:border-amber-400/50 hover:text-amber-300 transition-colors cursor-pointer"
              >
                <Clock className="h-4 w-4 text-rose-400" />
                Simulado Oficial (45)
              </button>
            </div>
          </div>

          {/* Right Compact Commander Status & Quick Avatar Switcher */}
          <div className="lg:col-span-5 rounded-2xl border border-slate-800 bg-slate-950/90 p-4 sm:p-5 space-y-3.5">
            <div className="flex items-center gap-3.5">
              <button
                type="button"
                onClick={onOpenProfileModal}
                title="Editar perfil ou trocar avatar"
                className="shrink-0 cursor-pointer"
              >
                <ExplorerAvatar avatarId={playerProfile.avatarId} className="w-16 h-16" />
              </button>
              <div className="min-w-0 flex-1">
                <span
                  className={`inline-flex items-center gap-1 rounded-md px-2 py-0.5 text-[10px] font-extrabold ${
                    playerProfile.isMestreGail
                      ? 'bg-amber-400 text-slate-950'
                      : 'bg-sky-500/15 text-sky-300 border border-sky-400/35'
                  }`}
                >
                  {playerProfile.isMestreGail ? (
                    <>
                      <Trophy className="h-3 w-3" />
                      MESTRE GAIL · NÍVEL {explorerLevel}
                    </>
                  ) : (
                    <>COMANDANTE · NÍVEL {explorerLevel}</>
                  )}
                </span>
                <h2 className="font-display text-base sm:text-lg font-extrabold text-white truncate mt-0.5">
                  {commanderDisplayName}
                </h2>
                <p className="text-xs text-slate-400 tabular-nums">
                  {activeAvatarOption.name} ·{' '}
                  <strong className="text-amber-300 font-mono">
                    {examSim.totalScaledScore}/1000 pts
                  </strong>
                  {playerProfile.dailyStreak ? (
                    <span className="text-orange-400 font-bold">
                      {' '}
                      · 🔥 {playerProfile.dailyStreak}d
                    </span>
                  ) : null}
                </p>
              </div>
            </div>

            {/* 6-Avatar Quick Picker */}
            <div className="grid grid-cols-6 gap-1.5">
              {COMMANDER_AVATARS.map((av) => {
                const isCurrent = av.id === (playerProfile.avatarId || 'paladino_neural');
                return (
                  <button
                    key={av.id}
                    type="button"
                    onClick={() => onSelectAvatar(av.id)}
                    title={`${av.name} — ${av.archetype}`}
                    className={`relative overflow-hidden rounded-xl border-2 aspect-square transition-all cursor-pointer ${
                      isCurrent
                        ? 'scale-105 shadow-md'
                        : 'border-slate-800 opacity-60 hover:opacity-100 hover:border-slate-600'
                    }`}
                    style={isCurrent ? { borderColor: av.accentHex } : undefined}
                  >
                    <img
                      src={av.imagePath}
                      alt={av.name}
                      referrerPolicy="no-referrer"
                      className="h-full w-full object-cover"
                    />
                  </button>
                );
              })}
            </div>

            {/* Compact KPI Strip */}
            <div className="grid grid-cols-3 gap-2 text-center">
              <div className="rounded-xl bg-slate-900 border border-slate-800 p-2">
                <p className="text-[10px] text-slate-400">Recorde XP</p>
                <p className="font-mono text-xs sm:text-sm font-extrabold tabular-nums text-amber-400">
                  {bestScore.toLocaleString('pt-BR')}
                </p>
              </div>
              <div className="rounded-xl bg-slate-900 border border-slate-800 p-2">
                <p className="text-[10px] text-slate-400">Prontidão</p>
                <p
                  className={`font-mono text-xs sm:text-sm font-extrabold tabular-nums ${
                    examSim.isPassingReady ? 'text-emerald-400' : 'text-sky-400'
                  }`}
                >
                  {examSim.totalScaledScore}/1000
                </p>
              </div>
              <div className="rounded-xl bg-slate-900 border border-slate-800 p-2">
                <p className="text-[10px] text-slate-400">Ilhas (≥70%)</p>
                <p className="font-mono text-xs sm:text-sm font-extrabold tabular-nums text-emerald-400">
                  {conqueredIslands.length}/7
                </p>
              </div>
            </div>

            <div className="grid grid-cols-2 gap-2">
              <button
                type="button"
                onClick={onOpenProfileModal}
                className="inline-flex items-center justify-center gap-1.5 rounded-xl border border-slate-700 bg-slate-900 px-3 py-2 text-xs font-bold text-slate-200 hover:bg-slate-800 cursor-pointer"
              >
                <UserCheck className="h-3.5 w-3.5 text-amber-400" />
                Perfil / Zerar
              </button>
              <button
                type="button"
                onClick={onOpenTeamDashboard}
                className="inline-flex items-center justify-center gap-1.5 rounded-xl border border-emerald-400/45 bg-emerald-500/15 px-3 py-2 text-xs font-extrabold text-emerald-300 hover:bg-emerald-500/25 cursor-pointer"
              >
                <Users className="h-3.5 w-3.5" />
                Equipe & Daily
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* CLEAN 4-TAB COMMAND NAVIGATION */}
      <nav
        aria-label="Seções do Hub War Room"
        className="flex items-center gap-2 overflow-x-auto pb-1"
      >
        {[
          { id: 'map' as const, label: 'Mapa & Ilhas GAIL', icon: Compass },
          {
            id: 'modes' as const,
            label: `Modos de Jogo${missedIds.length > 0 ? ` (${missedIds.length})` : ''}`,
            icon: Swords,
          },
          { id: 'readiness' as const, label: 'Prontidão p/ Prova (4 Seções)', icon: Gauge },
          { id: 'certs' as const, label: 'Certificações (Google & Anthropic)', icon: Layers },
        ].map((tab) => {
          const Icon = tab.icon;
          const active = activeTab === tab.id;
          return (
            <button
              key={tab.id}
              type="button"
              onClick={() => setActiveTab(tab.id)}
              className={`inline-flex items-center gap-2 rounded-xl px-4 py-2.5 text-xs sm:text-sm font-extrabold transition-all whitespace-nowrap shrink-0 cursor-pointer ${
                active
                  ? 'bg-amber-400 text-slate-950 shadow-lg'
                  : 'border border-slate-800 bg-slate-900/90 text-slate-300 hover:bg-slate-800 hover:text-white'
              }`}
            >
              <Icon className="h-4 w-4" />
              {tab.label}
            </button>
          );
        })}

        <button
          type="button"
          onClick={onOpenGrimoire}
          className="ml-auto inline-flex items-center gap-1.5 rounded-xl border border-slate-700 bg-slate-900/95 px-4 py-2.5 text-xs font-extrabold text-sky-300 hover:border-sky-400/60 hover:bg-slate-800 whitespace-nowrap shrink-0 cursor-pointer"
        >
          <Radio className="h-4 w-4 text-amber-400" />
          Rádio de Pílulas ({totalMasteredCount}/88)
        </button>
      </nav>

      {/* OPTIONAL PREVIEW STAGE FOR MESTRE ORION RIGHT ON HOME (Now respects muted + Close button!) */}
      <AnimatePresence>
        {previewMasterForIsland && (
          <motion.div
            initial={{ opacity: 0, y: -10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
          >
            <MasterBriefingCutscene
              category={CATEGORY_MAP[previewMasterForIsland]}
              questionCountInPhase={getQuestionsByCategory(previewMasterForIsland).length}
              muted={muted}
              commanderName={playerProfile.playerName}
              onClose={() => setPreviewMasterForIsland(null)}
              onStartCombat={() => {
                const targetId = previewMasterForIsland;
                setPreviewMasterForIsland(null);
                onStartCategory(targetId);
              }}
            />
          </motion.div>
        )}
      </AnimatePresence>

      {/* TAB CONTENT */}
      <AnimatePresence mode="wait">
        {activeTab === 'map' && (
          <motion.section
            key="tab-map"
            id="trilhas"
            initial={{ opacity: 0, y: 8 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -6 }}
            transition={{ duration: 0.2 }}
            className="grid gap-5 lg:grid-cols-12 items-stretch"
          >
            {/* Left: Desktop Interactive Archipelago SVG Map + Mobile Touch Trail */}
            <div className="lg:col-span-8 war-surface rounded-2xl border border-slate-800 p-3.5 sm:p-4 flex flex-col justify-between gap-3">
              {/* Desktop Painted Map */}
              <div className="hidden sm:block relative rounded-xl overflow-hidden border border-slate-800">
                <img
                  src={MAP_BG_PATH}
                  alt="Mapa do Arquipélago GAIL"
                  referrerPolicy="no-referrer"
                  className="w-full h-auto block opacity-75"
                />
                <div className="absolute inset-0 bg-slate-950/35" />

                <svg
                  viewBox="0 0 1120 630"
                  className="absolute inset-0 w-full h-full select-none"
                  role="img"
                  aria-label="7 Ilhas Interativas da Certificação GAIL"
                >
                  <path
                    d="M 150 430 L 285 215 L 445 455 L 575 190 L 725 430 L 860 205 L 985 395"
                    fill="none"
                    stroke="#FBBF24"
                    strokeWidth="5"
                    strokeDasharray="12 10"
                    strokeLinecap="round"
                    className="animate-route-flow"
                  />

                  {CATEGORIES.map((cat) => {
                    const isSelected = cat.id === selectedIslandId;
                    const catQuestions = getQuestionsByCategory(cat.id);
                    const catMastered = catQuestions.filter((q) =>
                      masteredIds.includes(q.id)
                    ).length;
                    const isConquered =
                      conqueredIslands.includes(cat.id) ||
                      catMastered === catQuestions.length;

                    const coordsMap: Record<CategoryId, { x: number; y: number }> = {
                      fundamentos: { x: 150, y: 430 },
                      modelos: { x: 285, y: 215 },
                      prompts_workspace: { x: 445, y: 455 },
                      rag_embasamento: { x: 575, y: 190 },
                      agentes: { x: 725, y: 430 },
                      cloud_mlops: { x: 860, y: 205 },
                      etica_seguranca: { x: 985, y: 395 },
                    };
                    const { x, y } = coordsMap[cat.id];

                    return (
                      <g
                        key={cat.id}
                        onClick={() => setSelectedIslandId(cat.id)}
                        className="cursor-pointer"
                        role="button"
                        tabIndex={0}
                        aria-label={`Ilha ${cat.islandNumber}: ${cat.islandName}`}
                        onKeyDown={(e) => {
                          if (e.key === 'Enter' || e.key === ' ') {
                            e.preventDefault();
                            setSelectedIslandId(cat.id);
                          }
                        }}
                      >
                        {isSelected && (
                          <>
                            <circle
                              cx={x}
                              cy={y}
                              r="68"
                              fill={cat.accentHex}
                              fillOpacity="0.22"
                            />
                            <circle
                              cx={x}
                              cy={y}
                              r="60"
                              fill="none"
                              stroke="#FBBF24"
                              strokeWidth="4"
                              strokeDasharray="8 5"
                            />
                          </>
                        )}

                        <circle
                          cx={x}
                          cy={y}
                          r="44"
                          fill="#0F172A"
                          stroke={
                            isConquered ? '#10B981' : isSelected ? '#FBBF24' : cat.accentHex
                          }
                          strokeWidth={isSelected ? '5' : '3.5'}
                        />

                        <rect
                          x={x - 52}
                          y={y - 56}
                          width="34"
                          height="24"
                          rx="7"
                          fill={isConquered ? '#10B981' : '#FBBF24'}
                        />
                        <text
                          x={x - 35}
                          y={y - 39}
                          textAnchor="middle"
                          fill="#0F172A"
                          fontSize="13"
                          fontWeight="900"
                          fontFamily="JetBrains Mono, monospace"
                        >
                          0{cat.islandNumber}
                        </text>

                        <rect
                          x={x - 14}
                          y={y - 56}
                          width="68"
                          height="24"
                          rx="7"
                          fill="#0F172A"
                          stroke={cat.accentHex}
                          strokeWidth="2"
                        />
                        <text
                          x={x + 20}
                          y={y - 39}
                          textAnchor="middle"
                          fill="#38BDF8"
                          fontSize="11"
                          fontWeight="900"
                          fontFamily="JetBrains Mono, monospace"
                        >
                          S{cat.examSectionNumber}·{cat.examSectionWeightPercent}%
                        </text>

                        <text
                          x={x}
                          y={y + 6}
                          textAnchor="middle"
                          fill="#FFFFFF"
                          fontSize="18"
                          fontWeight="800"
                          fontFamily="Outfit, sans-serif"
                        >
                          {isConquered ? '★' : `${catMastered}/${catQuestions.length}`}
                        </text>

                        <rect
                          x={x - 82}
                          y={y + 50}
                          width="164"
                          height="30"
                          rx="8"
                          fill={isSelected ? '#FBBF24' : '#0F172A'}
                          stroke={isSelected ? '#FEF08A' : cat.accentHex}
                          strokeWidth="2"
                        />
                        <text
                          x={x}
                          y={y + 70}
                          textAnchor="middle"
                          fill={isSelected ? '#0F172A' : '#FFFFFF'}
                          fontSize="13"
                          fontWeight="800"
                          fontFamily="Outfit, sans-serif"
                        >
                          {cat.islandName}
                        </text>
                      </g>
                    );
                  })}
                </svg>
              </div>

              {/* Mobile Vertical Interactive Island Trail (replaces tiny SVG on phones!) */}
              <div className="sm:hidden space-y-2">
                <p className="text-xs font-mono font-bold uppercase tracking-wider text-sky-400">
                  Trilha das 7 Ilhas GAIL (Toque para inspecionar)
                </p>
                {CATEGORIES.map((cat) => {
                  const isSelected = cat.id === selectedIslandId;
                  const qs = getQuestionsByCategory(cat.id);
                  const mastered = qs.filter((q) => masteredIds.includes(q.id)).length;
                  const medal = playerProfile.islandMedals?.[cat.id] ?? 'none';
                  return (
                    <button
                      key={cat.id}
                      type="button"
                      onClick={() => setSelectedIslandId(cat.id)}
                      className={`w-full flex items-center justify-between gap-3 rounded-xl border p-3 text-left transition-all cursor-pointer ${
                        isSelected
                          ? 'border-amber-400 bg-slate-900 ring-1 ring-amber-400/50'
                          : 'border-slate-800 bg-slate-950/80'
                      }`}
                    >
                      <div className="flex items-center gap-3 min-w-0">
                        <span
                          className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg font-mono text-xs font-black text-slate-950"
                          style={{ backgroundColor: cat.accentHex }}
                        >
                          0{cat.islandNumber}
                        </span>
                        <div className="min-w-0">
                          <p className="font-display text-sm font-bold text-white truncate">
                            {cat.islandName}
                          </p>
                          <p className="text-[11px] text-slate-400 truncate">
                            {cat.bossName} · S{cat.examSectionNumber} ({cat.examSectionWeightPercent}%)
                          </p>
                        </div>
                      </div>
                      <div className="text-right shrink-0">
                        <span className="font-mono text-xs font-bold text-emerald-400 block">
                          {mastered}/{qs.length}
                        </span>
                        {medal !== 'none' && (
                          <span className="text-[10px] font-bold text-amber-300 uppercase">
                            {MEDAL_LABELS[medal].text}
                          </span>
                        )}
                      </div>
                    </button>
                  );
                })}
              </div>

              {/* Quick Selector Pills (Desktop) */}
              <div className="hidden sm:flex items-center gap-1.5 overflow-x-auto pb-0.5">
                {CATEGORIES.map((cat) => {
                  const active = cat.id === selectedIslandId;
                  return (
                    <button
                      key={cat.id}
                      type="button"
                      onClick={() => setSelectedIslandId(cat.id)}
                      className={`px-3 py-1.5 rounded-xl text-xs font-extrabold transition-all whitespace-nowrap shrink-0 cursor-pointer ${
                        active
                          ? 'bg-amber-400 text-slate-950 shadow'
                          : 'bg-slate-900 border border-slate-800 text-slate-300 hover:bg-slate-800'
                      }`}
                    >
                      0{cat.islandNumber}. {cat.islandName}
                    </button>
                  );
                })}
              </div>
            </div>

            {/* Right: Selected Island Boss Showcase + Medal + Audio Briefing */}
            <aside className="lg:col-span-4 war-surface rounded-2xl border border-amber-400/45 p-5 flex flex-col justify-between gap-4">
              <div className="space-y-4">
                <div className="flex flex-wrap items-center justify-between gap-2 text-xs font-bold">
                  <span className="text-sky-400 font-mono">
                    ILHA 0{selectedIsland.islandNumber} · {selectedIslandQuestions.length} INCIDENTES
                  </span>
                  <span
                    className={`rounded-md px-2 py-0.5 font-mono text-[10px] font-black uppercase ${MEDAL_LABELS[selectedMedal].classes}`}
                  >
                    Medalha: {MEDAL_LABELS[selectedMedal].text}
                  </span>
                </div>

                <div className="rounded-2xl border border-slate-800 bg-slate-950 p-3.5 flex items-center gap-3.5">
                  <BossIllustration categoryId={selectedIsland.id} className="w-20 h-20 shrink-0" />
                  <div className="space-y-1 min-w-0">
                    <p className="text-[11px] font-bold text-amber-400">
                      {selectedIsland.bossTitle}
                    </p>
                    <h3 className="font-display text-base font-extrabold text-white leading-snug">
                      {selectedIsland.bossName}
                    </h3>
                    <p className="text-[11px] font-mono font-bold text-rose-400 tabular-nums">
                      HP Real: {selectedIslandQuestions.length * 100} · Seção{' '}
                      {selectedIsland.examSectionNumber} ({selectedIsland.examSectionWeightPercent}%)
                    </p>
                  </div>
                </div>

                {/* Mestre Orion Briefing Preview */}
                <div className="rounded-2xl border border-sky-400/35 bg-slate-950/90 p-3.5 flex items-center gap-3">
                  <img
                    src={MASTER_PORTRAIT_PATH}
                    alt="Mestre Orion"
                    referrerPolicy="no-referrer"
                    className="h-12 w-12 rounded-full object-cover border-2 border-amber-400 shrink-0"
                  />
                  <div className="min-w-0 flex-1 space-y-1">
                    <p className="text-[10px] font-extrabold uppercase tracking-wider text-sky-300">
                      Briefing em Áudio do Mestre Orion
                    </p>
                    <p className="text-xs text-slate-300 line-clamp-2">
                      Ouça os segredos de <strong className="text-amber-300">{selectedIsland.shortTitle}</strong> antes de entrar na sala de crise.
                    </p>
                    <button
                      type="button"
                      onClick={() => setPreviewMasterForIsland(selectedIsland.id)}
                      className="inline-flex items-center gap-1 text-xs font-extrabold text-amber-400 hover:text-amber-300 cursor-pointer"
                    >
                      <Volume2 className="h-3.5 w-3.5" />
                      Ouvir Aula Agora →
                    </button>
                  </div>
                </div>

                <div className="space-y-1">
                  <h4 className="font-display text-sm font-bold text-white">
                    {selectedIsland.islandName} — {selectedIsland.shortTitle}
                  </h4>
                  <p className="text-xs text-slate-300 leading-relaxed">
                    {selectedIsland.description}
                  </p>
                </div>

                <div className="space-y-1.5">
                  <div className="flex items-center justify-between text-xs">
                    <span className="text-slate-400">Incidentes dominados</span>
                    <span className="font-mono font-bold tabular-nums text-emerald-400">
                      {selectedIslandMastered}/{selectedIslandQuestions.length}
                    </span>
                  </div>
                  <div className="h-2 w-full overflow-hidden rounded-full bg-slate-950">
                    <div
                      className="h-full rounded-full bg-emerald-400 transition-all duration-300"
                      style={{
                        width: `${Math.round(
                          (selectedIslandMastered /
                            Math.max(1, selectedIslandQuestions.length)) *
                            100
                        )}%`,
                      }}
                    />
                  </div>
                </div>
              </div>

              <button
                type="button"
                onClick={() => onStartCategory(selectedIsland.id)}
                className="w-full inline-flex items-center justify-center gap-2 rounded-xl bg-gradient-to-r from-sky-400 to-blue-500 px-5 py-3.5 text-sm font-extrabold text-slate-950 hover:brightness-110 transition-all shadow-lg cursor-pointer"
              >
                <Swords className="h-4 w-4" />
                Enfrentar {selectedIsland.bossName}
              </button>
            </aside>
          </motion.section>
        )}

        {activeTab === 'modes' && (
          <motion.section
            key="tab-modes"
            id="revisao"
            initial={{ opacity: 0, y: 8 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -6 }}
            transition={{ duration: 0.2 }}
            className="grid gap-4 md:grid-cols-2"
          >
            {/* Mode 1: War Room Campaign */}
            <div className="war-surface rounded-2xl border border-amber-400/45 p-6 flex flex-col justify-between gap-5">
              <div className="space-y-2.5">
                <div className="flex items-center justify-between">
                  <span className="inline-flex items-center gap-1.5 rounded-lg bg-amber-400 px-2.5 py-1 text-[11px] font-black text-slate-950">
                    <Swords className="h-3.5 w-3.5" />
                    CAMPANHA WAR ROOM
                  </span>
                  <button
                    type="button"
                    onClick={() => onToggleShuffle(!shuffleQuestions)}
                    className={`inline-flex items-center gap-1 rounded-lg border px-2.5 py-1 text-[11px] font-bold cursor-pointer ${
                      shuffleQuestions
                        ? 'border-sky-400 bg-sky-500/20 text-sky-300'
                        : 'border-slate-700 bg-slate-900 text-slate-300'
                    }`}
                  >
                    <Shuffle className="h-3 w-3" />
                    {shuffleQuestions ? 'Embaralhado' : 'Ordem 01→07'}
                  </button>
                </div>
                <h3 className="font-display text-xl font-extrabold text-white">
                  Jornada Completa (88 Incidentes · 7 Chefões)
                </h3>
                <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
                  Progressão corrigida da Ilha 01 à Ilha 07 com briefings do Mestre Orion, 4
                  medidores vivos, Assinatura Executiva (2x risco/impacto) e Pílulas Sonoras após
                  cada turno.
                </p>
              </div>
              <button
                type="button"
                onClick={onStartFull}
                className="inline-flex items-center justify-center gap-2 rounded-xl bg-amber-400 px-5 py-3 text-sm font-extrabold text-slate-950 hover:bg-amber-300 cursor-pointer"
              >
                Iniciar Campanha Completa
                <ArrowRight className="h-4 w-4" />
              </button>
            </div>

            {/* Mode 2: Daily Raid */}
            <div className="war-surface rounded-2xl border border-sky-400/45 p-6 flex flex-col justify-between gap-5">
              <div className="space-y-2.5">
                <div className="flex items-center justify-between">
                  <span className="inline-flex items-center gap-1.5 rounded-lg bg-sky-400 px-2.5 py-1 text-[11px] font-black text-slate-950">
                    <Flame className="h-3.5 w-3.5" />
                    DAILY RAID · {todayKey}
                  </span>
                  <span className="font-mono text-xs font-bold text-amber-300">
                    🔥 Ofensiva: {playerProfile.dailyStreak || 0} dias
                  </span>
                </div>
                <h3 className="font-display text-xl font-extrabold text-white">
                  Crise do Dia da Equipe (5 Questões · ~3 min)
                </h3>
                <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
                  Todos os 5 testadores recebem exatamente os <strong>mesmos 5 incidentes</strong>{' '}
                  hoje (cobrindo as 4 seções da prova). Ideal para treinar todo dia e comparar no
                  placar diário!
                </p>
              </div>
              <div className="flex flex-wrap gap-2">
                <button
                  type="button"
                  onClick={onStartDailyRaid}
                  className="flex-1 inline-flex items-center justify-center gap-2 rounded-xl bg-sky-400 px-5 py-3 text-sm font-extrabold text-slate-950 hover:bg-sky-300 cursor-pointer"
                >
                  {completedDailyToday ? 'Jogar Novamente Hoje' : 'Entrar na Crise de Hoje'}
                  <ArrowRight className="h-4 w-4" />
                </button>
                <button
                  type="button"
                  onClick={onOpenTeamDashboard}
                  className="rounded-xl border border-slate-700 bg-slate-900 px-4 py-3 text-xs font-bold text-slate-200 hover:bg-slate-800 cursor-pointer"
                >
                  Ver Placar
                </button>
              </div>
            </div>

            {/* Mode 3: Official Timed Exam Mode */}
            <div className="war-surface rounded-2xl border border-emerald-400/45 p-6 flex flex-col justify-between gap-5">
              <div className="space-y-2.5">
                <div className="flex items-center justify-between">
                  <span className="inline-flex items-center gap-1.5 rounded-lg bg-emerald-400 px-2.5 py-1 text-[11px] font-black text-slate-950">
                    <Clock className="h-3.5 w-3.5" />
                    SIMULADO OFICIAL GAIL
                  </span>
                  <span className="font-mono text-xs font-bold text-emerald-300">
                    45 Questões · 60 min
                  </span>
                </div>
                <h3 className="font-display text-xl font-extrabold text-white">
                  Prova Cronometrada (Pesos Reais 30/35/20/15%)
                </h3>
                <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
                  Sem dicas, sem Grimório e sem spoilers durante a prova — só revela sua nota
                  ponderada <strong>0–1000</strong> e o diagnóstico por domínio ao final. Tire{' '}
                  <strong>≥ 700</strong> para conquistar o título real de <strong>Mestre GAIL</strong>!
                </p>
              </div>
              <button
                type="button"
                onClick={onStartOfficialExam}
                className="inline-flex items-center justify-center gap-2 rounded-xl bg-emerald-400 px-5 py-3 text-sm font-extrabold text-slate-950 hover:bg-emerald-300 cursor-pointer"
              >
                Iniciar Simulado Oficial
                <ArrowRight className="h-4 w-4" />
              </button>
            </div>

            {/* Mode 4: Arena de Revanche */}
            <div className="war-surface rounded-2xl border border-rose-500/45 p-6 flex flex-col justify-between gap-5">
              <div className="space-y-2.5">
                <div className="flex items-center justify-between">
                  <span className="inline-flex items-center gap-1.5 rounded-lg bg-rose-500 px-2.5 py-1 text-[11px] font-black text-white">
                    <Zap className="h-3.5 w-3.5" />
                    ARENA DE REVANCHE
                  </span>
                  <span className="font-mono text-xs font-bold text-rose-300">
                    {missedIds.length} pendentes
                  </span>
                </div>
                <h3 className="font-display text-xl font-extrabold text-white">
                  Caderno de Erros & Recuperação Focada
                </h3>
                <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
                  {missedIds.length > 0
                    ? `Você tem ${missedIds.length} incidente(s) que contra-atacaram você. Acertá-los em qualquer modo agora os remove automaticamente da lista!`
                    : 'Nenhum erro pendente no momento! Qualquer deslize em batalha fica salvo aqui para revanche rápida.'}
                </p>
              </div>
              <div className="flex flex-wrap gap-2">
                <button
                  type="button"
                  disabled={missedIds.length === 0}
                  onClick={onStartReview}
                  className={`flex-1 inline-flex items-center justify-center gap-2 rounded-xl px-5 py-3 text-sm font-extrabold transition-all ${
                    missedIds.length > 0
                      ? 'bg-rose-500 text-white hover:bg-rose-400 cursor-pointer'
                      : 'bg-slate-800 text-slate-500 cursor-not-allowed'
                  }`}
                >
                  Entrar na Revanche ({missedIds.length})
                  <ArrowRight className="h-4 w-4" />
                </button>
                {missedIds.length > 0 && (
                  <button
                    type="button"
                    onClick={onClearMissed}
                    className="rounded-xl border border-slate-700 bg-slate-900 px-4 py-3 text-xs font-bold text-slate-300 hover:bg-slate-800 cursor-pointer"
                  >
                    Limpar
                  </button>
                )}
              </div>
            </div>
          </motion.section>
        )}

        {activeTab === 'readiness' && (
          <motion.section
            key="tab-readiness"
            initial={{ opacity: 0, y: 8 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -6 }}
            transition={{ duration: 0.2 }}
            className="space-y-5"
          >
            <div className="war-surface rounded-2xl border border-slate-800 p-6 space-y-5">
              <div className="flex flex-wrap items-center justify-between gap-4">
                <div>
                  <div className="flex items-center gap-2 text-xs font-bold text-amber-400">
                    <Award className="h-4 w-4" />
                    <span>PESOS OFICIAIS DO GUIA DO EXAME GENERATIVE AI LEADER</span>
                  </div>
                  <h2 className="font-display text-xl sm:text-2xl font-extrabold text-white mt-1">
                    Prontidão Ponderada por Seção da Prova
                  </h2>
                </div>
                <div className="rounded-xl border border-amber-400/40 bg-slate-950 px-4 py-2.5 text-right">
                  <p className="text-[10px] font-mono text-slate-400">
                    META MESTRE GAIL (≥ 700 PTS)
                  </p>
                  <p className="font-mono text-lg font-black text-amber-400 tabular-nums">
                    {examSim.totalScaledScore} / 1000 PTS{' '}
                    <span className="text-xs font-bold text-emerald-400">
                      {examSim.isPassingReady ? '★ PRONTO' : '· TREINANDO'}
                    </span>
                  </p>
                </div>
              </div>

              <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
                {OFFICIAL_EXAM_SECTIONS.map((sec) => {
                  const breakdown = examSim.sections.find(
                    (s) => s.sectionNumber === sec.sectionNumber
                  );
                  const firstIslandId = sec.categoryIds[0];

                  return (
                    <div
                      key={sec.sectionNumber}
                      className="rounded-2xl border border-slate-800 bg-slate-950 p-4 flex flex-col justify-between space-y-3"
                    >
                      <div className="space-y-2">
                        <div className="flex items-center justify-between gap-2">
                          <span
                            className="rounded-lg px-2 py-0.5 font-mono text-xs font-black text-slate-950"
                            style={{ backgroundColor: sec.accentHex }}
                          >
                            SEÇÃO {sec.sectionNumber} · {sec.weightPercent}%
                          </span>
                          <span className="font-mono text-xs font-bold text-amber-400">
                            {sec.xpMultiplier.toFixed(2)}x XP
                          </span>
                        </div>
                        <h3 className="font-display text-sm font-bold text-white leading-snug">
                          {sec.title.replace(/^Seção \d+:\s*/, '')}
                        </h3>
                        <p className="text-xs text-slate-400 leading-relaxed">{sec.summary}</p>
                      </div>

                      <div className="space-y-2 pt-2 border-t border-slate-800/80">
                        <div className="flex items-center justify-between text-xs font-mono tabular-nums">
                          <span className="text-slate-400">
                            {breakdown?.correctQuestions ?? 0}/{breakdown?.totalQuestions ?? 0}
                          </span>
                          <span className="text-emerald-400 font-bold">
                            {breakdown?.weightedPointsEarned ?? 0}/{breakdown?.maxWeightedPoints ?? 0} pts
                          </span>
                        </div>
                        <div className="h-2 w-full overflow-hidden rounded-full bg-slate-800">
                          <div
                            className="h-full rounded-full transition-all duration-300"
                            style={{
                              width: `${breakdown?.accuracyPercent ?? 0}%`,
                              backgroundColor: sec.accentHex,
                            }}
                          />
                        </div>
                        <button
                          type="button"
                          onClick={() => {
                            setSelectedIslandId(firstIslandId);
                            setPreviewMasterForIsland(firstIslandId);
                          }}
                          className="w-full inline-flex items-center justify-center gap-1.5 rounded-xl border border-sky-400/40 bg-sky-500/10 px-3 py-2 text-xs font-bold text-sky-300 hover:bg-sky-500/20 cursor-pointer"
                        >
                          <Volume2 className="h-3.5 w-3.5" />
                          Ouvir Mestre Seção {sec.sectionNumber}
                        </button>
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>

            {/* Rules Strip */}
            <div className="grid gap-4 sm:grid-cols-3">
              <div className="rounded-2xl border border-slate-800 bg-slate-900/85 p-5 space-y-2">
                <Gauge className="h-5 w-5 text-teal-400" />
                <h3 className="font-display text-base font-bold text-white">
                  4 Medidores Vivos do War Room
                </h3>
                <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
                  Suas respostas movem em tempo real <strong>Ética SAIF</strong>,{' '}
                  <strong>FinOps</strong>, <strong>Velocidade</strong> e{' '}
                  <strong>Precisão</strong> — definindo o Veredito da Diretoria no final!
                </p>
              </div>
              <div className="rounded-2xl border border-slate-800 bg-slate-900/85 p-5 space-y-2">
                <Zap className="h-5 w-5 text-amber-400" />
                <h3 className="font-display text-base font-bold text-white">
                  Assinatura Executiva (Overclock 2x)
                </h3>
                <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
                  Tem certeza da resposta? Ative o <strong>Overclock 2x</strong> antes de confirmar
                  para ganhar +80% XP e dano crítico — mas se errar, o impacto nos KPIs dobra!
                </p>
              </div>
              <div className="rounded-2xl border border-slate-800 bg-slate-900/85 p-5 space-y-2">
                <Radio className="h-5 w-5 text-sky-400" />
                <h3 className="font-display text-base font-bold text-white">
                  Áudio-Memória para a Prova
                </h3>
                <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
                  Cada conceito dispara uma assinatura sonora exclusiva + pílula falada curta. Use o{' '}
                  <strong>Rádio Revisão</strong> no Grimório para ouvir todas em sequência!
                </p>
              </div>
            </div>
          </motion.section>
        )}

        {activeTab === 'certs' && (
          <motion.section
            key="tab-certs"
            id="cenarios"
            initial={{ opacity: 0, y: 8 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -6 }}
            transition={{ duration: 0.2 }}
            className="space-y-5"
          >
            <div className="war-surface rounded-2xl border border-slate-800 p-5 space-y-4">
              <div className="flex flex-wrap items-center justify-between gap-3">
                <div>
                  <p className="text-xs font-mono font-bold uppercase tracking-wider text-sky-400">
                    HUB MULTI-CERTIFICAÇÃO · GOOGLE CLOUD &amp; ANTHROPIC CLAUDE
                  </p>
                  <h2 className="font-display text-lg sm:text-xl font-extrabold text-white">
                    {CERTIFICATION_SCENARIOS.length} Trilhas de Certificação Mapeadas
                  </h2>
                </div>
                <div className="flex flex-wrap items-center gap-2">
                  {(
                    [
                      { id: 'all', label: `Todas (${CERTIFICATION_SCENARIOS.length})` },
                      {
                        id: 'google_cloud',
                        label: `Google Cloud (${CERTIFICATION_SCENARIOS.filter((s) => s.provider === 'google_cloud').length})`,
                      },
                      {
                        id: 'anthropic',
                        label: `Anthropic Claude (${CERTIFICATION_SCENARIOS.filter((s) => s.provider === 'anthropic').length})`,
                      },
                    ] as const
                  ).map((f) => (
                    <button
                      key={f.id}
                      type="button"
                      onClick={() => setProviderFilter(f.id)}
                      className={`rounded-xl px-3 py-1.5 text-xs font-extrabold transition-colors cursor-pointer border ${
                        providerFilter === f.id
                          ? f.id === 'anthropic'
                            ? 'border-orange-400/70 bg-orange-500/25 text-orange-200'
                            : 'border-amber-400/70 bg-amber-400/20 text-amber-200'
                          : 'border-slate-700 bg-slate-950/70 text-slate-300 hover:border-slate-600'
                      }`}
                    >
                      {f.label}
                    </button>
                  ))}
                  <button
                    type="button"
                    onClick={onOpenTeamDashboard}
                    className="inline-flex items-center gap-1.5 rounded-xl border border-emerald-400/45 bg-emerald-500/15 px-3.5 py-1.5 text-xs font-extrabold text-emerald-300 hover:bg-emerald-500/25 cursor-pointer"
                  >
                    <FileBadge className="h-4 w-4" />
                    Certificados da Equipe
                  </button>
                </div>
              </div>

              <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
                {CERTIFICATION_SCENARIOS.filter(
                  (scen) => providerFilter === 'all' || scen.provider === providerFilter
                ).map((scen) => {
                  const isSelected = scen.id === activeScenarioId;
                  const isActive = scen.status === 'active';
                  return (
                    <button
                      key={scen.id}
                      type="button"
                      onClick={() => onSelectScenario(scen.id)}
                      className={`text-left rounded-2xl border p-3.5 transition-all flex flex-col justify-between gap-2.5 cursor-pointer ${
                        isSelected
                          ? 'border-amber-400 bg-slate-950 ring-2 ring-amber-400/40'
                          : 'border-slate-800 bg-slate-950/70 hover:border-slate-700'
                      }`}
                    >
                      <div className="space-y-1.5">
                        <div className="flex items-center justify-between gap-1">
                          <div className="flex items-center gap-1.5">
                            <span
                              className="rounded-md px-2 py-0.5 font-mono text-[11px] font-black text-slate-950"
                              style={{ backgroundColor: scen.accentHex }}
                            >
                              {scen.code}
                            </span>
                            <span className="rounded-md border border-slate-700/80 bg-slate-900 px-1.5 py-0.5 font-mono text-[9px] font-bold text-slate-300">
                              {scen.providerLabel}
                            </span>
                          </div>
                          {isActive ? (
                            <span className="rounded-md bg-emerald-500/20 px-1.5 py-0.5 font-mono text-[10px] font-extrabold text-emerald-300">
                              ATIVO
                            </span>
                          ) : (
                            <span className="inline-flex items-center gap-0.5 rounded-md bg-amber-500/15 px-1.5 py-0.5 font-mono text-[10px] font-bold text-amber-300">
                              <Construction className="h-2.5 w-2.5" />
                              BREVE
                            </span>
                          )}
                        </div>
                        <p className="font-display text-xs font-extrabold text-white leading-snug line-clamp-2">
                          {scen.title}
                        </p>
                      </div>
                      <div className="pt-2 border-t border-slate-800/80 flex items-center justify-between text-[10px] font-mono text-slate-400">
                        <span>{scen.tier} · {scen.domains.length} domínios</span>
                        <span className={isActive ? 'text-amber-400 font-bold' : ''}>
                          {isActive ? '96 Qs' : 'Roadmap'}
                        </span>
                      </div>
                    </button>
                  );
                })}
              </div>
            </div>

            {activeScenario.status === 'under_construction' && (
              <UnderConstructionScenarioView
                scenario={activeScenario}
                commanderDisplayName={commanderDisplayName}
                onReturnToGail={() => {
                  onSelectScenario('gail');
                  setActiveTab('map');
                }}
              />
            )}
          </motion.section>
        )}
      </AnimatePresence>

      {/* Hidden anchor helpers for top nav scrolling */}
      <div id="ancoras" className="sr-only" aria-hidden="true" />
      <div className="hidden">
        <CheckCircle2 />
        <Heart />
        <Shield />
        <Sparkles />
      </div>
    </main>
  );
}
