import { useMemo, useState } from 'react';
import {
  ArrowRight,
  Award,
  CheckCircle2,
  Compass,
  Construction,
  FileBadge,
  Flame,
  Heart,
  Layers,
  Play,
  RotateCcw,
  Shield,
  Shuffle,
  Sparkles,
  Swords,
  Trophy,
  UserCheck,
  Users,
  Volume2,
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
  PlayerProfile,
  SavedGameState,
} from '../types/quiz';
import { computeWeightedExamSimulationFromMastered } from '../utils/scoring';
import { formatPlayerTitle } from '../utils/storage';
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
  playerProfile: PlayerProfile;
  activeScenarioId: CertificationScenarioId;
  shuffleQuestions: boolean;
  onSelectScenario: (scenarioId: CertificationScenarioId) => void;
  onSelectAvatar: (avatarId: CommanderAvatarId) => void;
  onToggleShuffle: (value: boolean) => void;
  onStartFull: () => void;
  onResumeRun: () => void;
  onStartCategory: (categoryId: CategoryId) => void;
  onStartReview: () => void;
  onClearMissed: () => void;
  onOpenProfileModal: () => void;
  onOpenTeamDashboard: () => void;
}

const MAP_BG_PATH = '/src/assets/images/gail_archipelago_map_bg_1796239375564.jpg';
const MASTER_PORTRAIT_PATH =
  '/src/assets/images/gail_master_mentor_portrait_1796299863006.jpg';

const VISUAL_GRIMOIRE_PREVIEW = [
  {
    title: 'Miragem da Quimera → Alucinação',
    trigger: 'IA inventa fatos ou comunicados com confiança',
    color: '#C084FC',
  },
  {
    title: 'Gancho Dourado → RAG',
    trigger: 'Busca documentação recente SEM retreinar o modelo',
    color: '#34D399',
  },
  {
    title: 'Cristal Transparente → IA Explicável',
    trigger: 'RH precisa saber POR QUE o modelo excluiu candidatos',
    color: '#2DD4BF',
  },
  {
    title: 'Termômetro Fogo & Gelo → Temperatura',
    trigger: 'Controla aleatoriedade e criatividade no AI Studio',
    color: '#FB923C',
  },
  {
    title: 'Prisma Fotográfico → Imagen (Difusão)',
    trigger: 'Gera imagens fotorrealistas a partir de descrições de texto',
    color: '#F472B6',
  },
  {
    title: 'Claquete de Cinema → Google Veo',
    trigger: 'Gera vídeos por prompt estático (não serve p/ telemetria ao vivo)',
    color: '#FBBF24',
  },
  {
    title: 'Cérebro + Loop + Mãos → Agentes de IA',
    trigger: 'Modelo de Fundação + Raciocínio de Repetição + Ferramentas',
    color: '#EC4899',
  },
  {
    title: 'Escudo Aegis Blindado → SAIF',
    trigger: 'Padrões de segurança contra ameaças próprias de IA',
    color: '#14B8A6',
  },
];

export function HomeView({
  savedRun,
  missedIds,
  masteredIds,
  conqueredIslands,
  bestScore,
  playerProfile,
  activeScenarioId,
  shuffleQuestions,
  onSelectScenario,
  onSelectAvatar,
  onToggleShuffle,
  onStartFull,
  onResumeRun,
  onStartCategory,
  onStartReview,
  onClearMissed,
  onOpenProfileModal,
  onOpenTeamDashboard,
}: HomeViewProps) {
  const [selectedIslandId, setSelectedIslandId] = useState<CategoryId>('fundamentos');
  const [previewMasterForIsland, setPreviewMasterForIsland] = useState<CategoryId | null>(
    null
  );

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

  return (
    <main className="mx-auto max-w-[1240px] px-4 sm:px-6 py-8 space-y-10 text-white">
      {/* MULTI-CERTIFICATION GOOGLE CLOUD SCENARIOS HUB */}
      <section
        id="cenarios"
        aria-label="Cenários de Certificações Google Cloud"
        className="rounded-2xl border-2 border-slate-800 bg-slate-900/95 p-5 sm:p-6 space-y-4 shadow-xl scroll-mt-20"
      >
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <div className="flex items-center gap-2 text-xs font-extrabold uppercase tracking-wider text-sky-400">
              <Layers className="h-4 w-4" />
              <span>UNIVERSO DE CERTIFICAÇÕES GOOGLE CLOUD · MÚLTIPLOS CENÁRIOS</span>
            </div>
            <h2 className="font-display text-lg sm:text-xl font-extrabold text-white mt-0.5">
              Escolha o Cenário da Certificação Google Cloud
            </h2>
          </div>

          <div className="flex flex-wrap items-center gap-2">
            <button
              type="button"
              onClick={onOpenTeamDashboard}
              className="inline-flex items-center gap-1.5 rounded-xl border border-emerald-400/50 bg-emerald-500/15 px-3.5 py-2 text-xs font-extrabold text-emerald-300 hover:bg-emerald-500/25 transition-colors cursor-pointer"
            >
              <Users className="h-4 w-4" />
              Painel Geral da Equipe & Certificado Oficial
            </button>
          </div>
        </div>

        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4 xl:grid-cols-7">
          {CERTIFICATION_SCENARIOS.map((scen) => {
            const isSelected = scen.id === activeScenarioId;
            const isActive = scen.status === 'active';

            return (
              <button
                key={scen.id}
                type="button"
                onClick={() => onSelectScenario(scen.id)}
                className={`group text-left rounded-2xl border-2 p-3.5 transition-all flex flex-col justify-between gap-2.5 cursor-pointer ${
                  isSelected
                    ? 'border-amber-400 bg-slate-950 ring-2 ring-amber-400/40 shadow-lg -translate-y-0.5'
                    : 'border-slate-800 bg-slate-950/70 hover:border-slate-700 hover:bg-slate-950'
                }`}
              >
                <div className="space-y-1.5">
                  <div className="flex items-center justify-between gap-1.5">
                    <span
                      className="rounded-md px-2 py-0.5 font-mono text-[11px] font-black text-slate-950"
                      style={{ backgroundColor: scen.accentHex }}
                    >
                      {scen.code}
                    </span>

                    {isActive ? (
                      <span className="inline-flex items-center gap-1 rounded-md bg-emerald-500/20 border border-emerald-400/50 px-1.5 py-0.5 font-mono text-[10px] font-extrabold text-emerald-300">
                        ● ATIVO
                      </span>
                    ) : (
                      <span className="inline-flex items-center gap-1 rounded-md bg-amber-500/15 border border-amber-400/40 px-1.5 py-0.5 font-mono text-[10px] font-bold text-amber-300">
                        <Construction className="h-2.5 w-2.5" />
                        EM CONSTRUÇÃO
                      </span>
                    )}
                  </div>

                  <p className="font-display text-xs sm:text-sm font-extrabold text-white leading-snug line-clamp-2">
                    {scen.title}
                  </p>
                </div>

                <div className="pt-2 border-t border-slate-800/80 flex items-center justify-between text-[11px] font-mono">
                  <span className="text-slate-400">{scen.tier}</span>
                  <span
                    className={
                      isActive ? 'text-amber-400 font-bold' : 'text-slate-500'
                    }
                  >
                    {isActive ? '88 Questões' : 'Em breve'}
                  </span>
                </div>
              </button>
            );
          })}
        </div>
      </section>

      {/* IF USER SELECTED AN UNDER-CONSTRUCTION CERTIFICATION SCENARIO, SHOW ITS DEDICATED ENVIRONMENT */}
      {activeScenario.status === 'under_construction' ? (
        <UnderConstructionScenarioView
          scenario={activeScenario}
          commanderDisplayName={commanderDisplayName}
          onReturnToGail={() => onSelectScenario('gail')}
        />
      ) : (
        <>
          {/* Hero Launchpad Banner (Generative AI Leader Scenario) */}
          <section className="relative overflow-hidden rounded-2xl border-2 border-amber-400/40 bg-slate-900 p-6 sm:p-8 shadow-2xl">
            <div className="grid gap-8 lg:grid-cols-12 items-center">
              <div className="lg:col-span-7 space-y-4">
                <div className="flex flex-wrap items-center gap-2 text-xs font-bold text-amber-400">
                  <span>CENÁRIO 01: GENERATIVE AI LEADER (30% · 35% · 20% · 15%)</span>
                  <span aria-hidden="true">·</span>
                  <span>MESTRE ORION EM ÁUDIO</span>
                  <span aria-hidden="true">·</span>
                  <span>{ALL_QUESTIONS.length} QUESTÕES OFICIAIS</span>
                </div>

                <h1 className="font-display text-3xl sm:text-4xl font-extrabold tracking-tight text-white leading-tight text-balance">
                  Bem-vindo,{' '}
                  <span className="text-amber-400">{commanderDisplayName}</span>!
                </h1>

                <p className="text-sm sm:text-base text-slate-300 leading-relaxed max-w-2xl">
                  No início de cada fase, o{' '}
                  <strong className="text-sky-300">Mestre Orion (Mestre da IA)</strong>{' '}
                  explica o tema em{' '}
                  <strong className="text-amber-300">áudio e animação holográfica</strong>!
                  Ao concluir a campanha e obter sua nota oficial ponderada, você receberá
                  a patente suprema de <strong className="text-emerald-300">Mestre GAIL</strong>{' '}
                  no Painel Geral da Equipe.
                </p>

                <div className="pt-2 flex flex-wrap items-center gap-3">
                  {hasActiveSavedRun ? (
                    <>
                      <button
                        type="button"
                        onClick={onResumeRun}
                        className="inline-flex items-center gap-2 rounded-xl bg-amber-400 px-6 py-3 text-sm font-extrabold text-slate-950 transition-all hover:bg-amber-300 shadow-lg whitespace-nowrap shrink-0 cursor-pointer"
                      >
                        <Play className="h-4 w-4 fill-current" />
                        Continuar Missão ({savedAnsweredCount}/{savedTotalCount})
                      </button>
                      <button
                        type="button"
                        onClick={onStartFull}
                        className="inline-flex items-center gap-2 rounded-xl border border-slate-700 bg-slate-800 px-4 py-3 text-sm font-bold text-slate-200 transition-colors hover:bg-slate-700 whitespace-nowrap shrink-0 cursor-pointer"
                      >
                        <RotateCcw className="h-4 w-4" />
                        Nova Campanha (88 Desafios)
                      </button>
                    </>
                  ) : (
                    <button
                      type="button"
                      onClick={onStartFull}
                      className="inline-flex items-center gap-2 rounded-xl bg-gradient-to-r from-amber-400 to-orange-500 px-6 py-3.5 text-sm font-extrabold text-slate-950 transition-all hover:brightness-110 shadow-lg whitespace-nowrap shrink-0 cursor-pointer"
                    >
                      <Swords className="h-4 w-4" />
                      Iniciar Campanha GAIL Completa (88 Questões)
                      <ArrowRight className="h-4 w-4" />
                    </button>
                  )}

                  <button
                    type="button"
                    onClick={() => onToggleShuffle(!shuffleQuestions)}
                    className={`inline-flex items-center gap-1.5 rounded-xl border px-3.5 py-3 text-xs font-bold transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
                      shuffleQuestions
                        ? 'border-sky-400 bg-sky-500/20 text-sky-300'
                        : 'border-slate-700 bg-slate-800/80 text-slate-300 hover:bg-slate-800'
                    }`}
                  >
                    <Shuffle className="h-3.5 w-3.5" />
                    {shuffleQuestions ? 'Modo Sorteio: Ativo' : 'Ordem de Campanha'}
                  </button>
                </div>
              </div>

              {/* Right Commander Profile, Quick Avatar Picker & Official Weighted Score Simulator Card */}
              <div className="lg:col-span-5 rounded-2xl border border-slate-700/80 bg-slate-950/95 p-5 space-y-4">
                <div className="flex items-start justify-between gap-3">
                  <div className="flex items-center gap-3.5 min-w-0">
                    <button
                      type="button"
                      onClick={onOpenProfileModal}
                      title="Clique para trocar o avatar ou editar perfil"
                      className="relative group shrink-0 cursor-pointer"
                    >
                      <ExplorerAvatar
                        avatarId={playerProfile.avatarId}
                        className="w-16 h-16"
                      />
                    </button>
                    <div className="min-w-0">
                      <span
                        className={`inline-flex items-center gap-1 rounded-lg px-2.5 py-0.5 text-[11px] font-extrabold ${
                          playerProfile.isMestreGail
                            ? 'bg-amber-400 text-slate-950'
                            : 'bg-sky-500/20 text-sky-300 border border-sky-400/40'
                        }`}
                      >
                        {playerProfile.isMestreGail ? (
                          <>
                            <Trophy className="h-3 w-3" />
                            TÍTULO: MESTRE GAIL · NÍVEL {explorerLevel}
                          </>
                        ) : (
                          <>PATENTE ATUAL: COMANDANTE · NÍVEL {explorerLevel}</>
                        )}
                      </span>
                      <h2 className="font-display text-lg font-extrabold text-white truncate mt-1">
                        {commanderDisplayName}
                      </h2>
                      <p className="text-xs text-slate-400 tabular-nums">
                        Classe:{' '}
                        <strong
                          className="font-bold"
                          style={{ color: activeAvatarOption.accentHex }}
                        >
                          {activeAvatarOption.name}
                        </strong>{' '}
                        · Nota:{' '}
                        <strong className="text-amber-300 font-mono">
                          {examSim.totalScaledScore}/1000
                        </strong>
                      </p>
                    </div>
                  </div>
                </div>

                {/* Quick 6-Avatar Switcher Bar right on the Home Commander Card */}
                <div className="rounded-xl border border-slate-800 bg-slate-900/90 p-2.5 space-y-1.5">
                  <div className="flex items-center justify-between text-[11px]">
                    <span className="font-extrabold uppercase tracking-wider text-slate-400">
                      Trocar Avatar do Jogador:
                    </span>
                    <span
                      className="font-mono font-bold"
                      style={{ color: activeAvatarOption.accentHex }}
                    >
                      {activeAvatarOption.name}
                    </span>
                  </div>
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
                              : 'border-slate-800 opacity-65 hover:opacity-100 hover:border-slate-600'
                          }`}
                          style={
                            isCurrent
                              ? {
                                  borderColor: av.accentHex,
                                  boxShadow: `0 0 10px ${av.accentHex}66`,
                                }
                              : undefined
                          }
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
                </div>

                <div className="h-2.5 w-full overflow-hidden rounded-full bg-slate-800 p-0.5">
                  <div
                    className="h-full rounded-full bg-gradient-to-r from-sky-400 to-amber-400 transition-all duration-300"
                    style={{
                      width: `${Math.max(
                        4,
                        Math.round((examSim.totalScaledScore / 1000) * 100)
                      )}%`,
                    }}
                  />
                </div>

                <div className="grid grid-cols-3 gap-2.5 text-center">
                  <div className="rounded-xl bg-slate-900 border border-slate-800 p-2.5">
                    <p className="text-[11px] text-slate-400">Recorde XP</p>
                    <p className="font-mono text-sm font-extrabold tabular-nums text-amber-400">
                      {bestScore.toLocaleString('pt-BR')}
                    </p>
                  </div>
                  <div className="rounded-xl bg-slate-900 border border-slate-800 p-2.5">
                    <p className="text-[11px] text-slate-400">Nota GAIL</p>
                    <p
                      className={`font-mono text-sm font-extrabold tabular-nums ${
                        examSim.isPassingReady ? 'text-emerald-400' : 'text-sky-400'
                      }`}
                    >
                      {examSim.totalScaledScore}/1000
                    </p>
                  </div>
                  <div className="rounded-xl bg-slate-900 border border-slate-800 p-2.5">
                    <p className="text-[11px] text-slate-400">Certificado Oficial</p>
                    <p
                      className={`font-mono text-xs font-extrabold ${
                        playerProfile.officialCertificate
                          ? 'text-emerald-400'
                          : 'text-slate-400'
                      }`}
                    >
                      {playerProfile.officialCertificate ? '★ Enviado' : 'Pendente'}
                    </p>
                  </div>
                </div>

                {/* Commander Profile Controls: Alterar Avatar/Nome / Zerar Perfil + Subir Certificado Oficial */}
                <div className="pt-1 grid grid-cols-2 gap-2">
                  <button
                    type="button"
                    onClick={onOpenProfileModal}
                    className="inline-flex items-center justify-center gap-1.5 rounded-xl border border-slate-700 bg-slate-900 px-3 py-2.5 text-xs font-bold text-slate-200 hover:bg-slate-800 transition-colors cursor-pointer"
                  >
                    <UserCheck className="h-3.5 w-3.5 text-amber-400" />
                    Avatar / Nome / Zerar
                  </button>

                  <button
                    type="button"
                    onClick={onOpenTeamDashboard}
                    className="inline-flex items-center justify-center gap-1.5 rounded-xl border border-emerald-400/50 bg-emerald-500/15 px-3 py-2.5 text-xs font-extrabold text-emerald-300 hover:bg-emerald-500/25 transition-colors cursor-pointer"
                  >
                    {playerProfile.officialCertificate ? (
                      <>
                        <CheckCircle2 className="h-3.5 w-3.5" />
                        Painel & Certificado
                      </>
                    ) : (
                      <>
                        <FileBadge className="h-3.5 w-3.5" />
                        Subir Certificado
                      </>
                    )}
                  </button>
                </div>
              </div>
            </div>
          </section>

          {/* OFFICIAL GOOGLE CLOUD EXAM WEIGHTS DASHBOARD (30% · 35% · 20% · 15%) */}
          <section className="rounded-2xl border border-slate-800 bg-slate-900/90 p-6 space-y-5 shadow-xl">
            <div className="flex flex-wrap items-center justify-between gap-4">
              <div>
                <div className="flex items-center gap-2 text-xs font-bold text-amber-400">
                  <Award className="h-4 w-4" />
                  <span>PESOS OFICIAIS DO GUIA DO EXAME GENERATIVE AI LEADER</span>
                </div>
                <h2 className="font-display text-xl sm:text-2xl font-extrabold text-white mt-1">
                  As 4 Seções Oficiais da Prova e Seu Domínio Ponderado
                </h2>
                <p className="text-xs sm:text-sm text-slate-300">
                  A pontuação do jogo aplica multiplicadores reais conforme a importância de cada
                  seção no exame oficial (Seção 2 tem o maior peso: 35%!).
                </p>
              </div>
              <div className="rounded-xl border border-amber-400/40 bg-slate-950 px-4 py-2.5 text-right">
                <p className="text-[11px] font-mono text-slate-400">
                  META PARA TÍTULO MESTRE GAIL (700 PTS)
                </p>
                <p className="font-mono text-lg font-black text-amber-400 tabular-nums">
                  {examSim.totalScaledScore} / 1000 PTS{' '}
                  <span className="text-xs font-bold text-emerald-400">
                    {examSim.isPassingReady ? '★ PRONTO P/ PROVA' : '· EM TREINAMENTO'}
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
                    className="rounded-2xl border border-slate-800 bg-slate-950 p-4 flex flex-col justify-between space-y-3 hover:border-amber-400/50 transition-colors"
                  >
                    <div className="space-y-2">
                      <div className="flex items-center justify-between gap-2">
                        <span
                          className="rounded-lg px-2.5 py-1 font-mono text-xs font-black text-slate-950"
                          style={{ backgroundColor: sec.accentHex }}
                        >
                          SEÇÃO {sec.sectionNumber} · {sec.weightPercent}%
                        </span>
                        <span className="font-mono text-xs font-bold text-amber-400">
                          Bônus {sec.xpMultiplier.toFixed(2)}x XP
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
                          {breakdown?.correctQuestions ?? 0}/{breakdown?.totalQuestions ?? 0}{' '}
                          questões
                        </span>
                        <span className="text-emerald-400 font-bold">
                          {breakdown?.weightedPointsEarned ?? 0}/
                          {breakdown?.maxWeightedPoints ?? 0} pts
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
                        className="w-full mt-1 inline-flex items-center justify-center gap-1.5 rounded-xl border border-sky-400/40 bg-sky-500/10 px-3 py-2 text-xs font-bold text-sky-300 hover:bg-sky-500/20 transition-colors cursor-pointer"
                      >
                        <Volume2 className="h-3.5 w-3.5" />
                        Ouvir Mestre da Seção {sec.sectionNumber}
                      </button>
                    </div>
                  </div>
                );
              })}
            </div>
          </section>

          {/* OPTIONAL PREVIEW STAGE FOR MESTRE ORION RIGHT ON HOME */}
          {previewMasterForIsland && (
            <div className="space-y-3">
              <MasterBriefingCutscene
                category={CATEGORY_MAP[previewMasterForIsland]}
                questionCountInPhase={
                  getQuestionsByCategory(previewMasterForIsland).length
                }
                muted={false}
                commanderName={playerProfile.playerName}
                onStartCombat={() => {
                  const targetId = previewMasterForIsland;
                  setPreviewMasterForIsland(null);
                  onStartCategory(targetId);
                }}
              />
            </div>
          )}

          {/* INTERACTIVE PAINTED ARCHIPELAGO WORLD MAP + BOSS CARD */}
          <section id="trilhas" className="space-y-5 scroll-mt-20">
            <div className="flex flex-wrap items-end justify-between gap-4">
              <div>
                <div className="flex items-center gap-2 text-xs font-bold text-sky-400">
                  <Compass className="h-4 w-4" />
                  <span>MAPA DO ARQUIPÉLAGO GAIL · COM PESOS DO EXAME</span>
                </div>
                <h2 className="font-display text-2xl sm:text-3xl font-extrabold text-white mt-1">
                  Escolha uma Ilha para Ouvir o Mestre Orion e Enfrentar o Guardião
                </h2>
                <p className="text-sm text-slate-300">
                  Cada ilha exibe seu peso oficial na prova GAIL e começa com a aula animada em
                  áudio do Mestre Orion.
                </p>
              </div>
            </div>

            <div className="grid gap-6 lg:grid-cols-12 items-stretch">
              {/* Illustrated Fantasy Archipelago Map Canvas */}
              <div className="lg:col-span-8 rounded-2xl border-2 border-amber-400/50 bg-slate-950 p-3 sm:p-4 flex flex-col justify-between relative overflow-hidden shadow-2xl">
                <div className="relative rounded-xl overflow-hidden border border-slate-800">
                  <img
                    src={MAP_BG_PATH}
                    alt="Mapa Místico do Arquipélago GAIL"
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
                          aria-label={`Ilha ${cat.islandNumber}: ${cat.islandName} (Seção ${cat.examSectionNumber} - ${cat.examSectionWeightPercent}%)`}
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
                                r="62"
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

                {/* Bottom Quick Selector Buttons */}
                <div className="mt-3 flex items-center gap-2 overflow-x-auto pb-1">
                  {CATEGORIES.map((cat) => {
                    const active = cat.id === selectedIslandId;
                    return (
                      <button
                        key={cat.id}
                        type="button"
                        onClick={() => setSelectedIslandId(cat.id)}
                        className={`px-3.5 py-2 rounded-xl text-xs font-extrabold transition-all whitespace-nowrap shrink-0 cursor-pointer ${
                          active
                            ? 'bg-amber-400 text-slate-950 shadow'
                            : 'bg-slate-900 border border-slate-800 text-slate-300 hover:bg-slate-800'
                        }`}
                      >
                        0{cat.islandNumber}. {cat.islandName} ({cat.examSectionWeightPercent}%)
                      </button>
                    );
                  })}
                </div>
              </div>

              {/* Right Panel: Collectible RPG Boss Monster Card + Mestre Orion Preview */}
              <aside className="lg:col-span-4 rounded-2xl border-2 border-amber-400/60 bg-gradient-to-b from-slate-900 via-slate-900 to-slate-950 p-6 flex flex-col justify-between shadow-2xl">
                <div className="space-y-4">
                  <div className="flex flex-wrap items-center justify-between gap-2 text-xs font-bold">
                    <span className="text-sky-400">
                      ILHA 0{selectedIsland.islandNumber} · {selectedIslandQuestions.length}{' '}
                      DESAFIOS
                    </span>
                    <span className="rounded-lg bg-amber-400/20 border border-amber-400/40 px-2.5 py-0.5 font-mono text-amber-300">
                      Seção {selectedIsland.examSectionNumber} ·{' '}
                      {selectedIsland.examSectionWeightPercent}% da Prova
                    </span>
                  </div>

                  {/* Boss Portrait Showcase */}
                  <div className="rounded-2xl border-2 border-slate-700 bg-slate-950 p-4 flex items-center gap-4">
                    <BossIllustration
                      categoryId={selectedIsland.id}
                      className="w-20 h-20 shrink-0"
                    />
                    <div className="space-y-1 min-w-0">
                      <p className="text-xs font-bold text-amber-400">
                        {selectedIsland.bossTitle}
                      </p>
                      <h3 className="font-display text-lg font-extrabold text-white leading-snug">
                        {selectedIsland.bossName}
                      </h3>
                      <p className="text-xs font-mono font-bold text-rose-400 tabular-nums">
                        HP: {selectedIslandQuestions.length * 100} · Bônus{' '}
                        {selectedIsland.xpWeightMultiplier.toFixed(2)}x XP
                      </p>
                    </div>
                  </div>

                  {/* Mestre Orion Stage Briefing Preview Card */}
                  <div className="rounded-2xl border border-sky-400/40 bg-slate-950/90 p-3.5 flex items-center gap-3">
                    <img
                      src={MASTER_PORTRAIT_PATH}
                      alt="Mestre Orion"
                      referrerPolicy="no-referrer"
                      className="h-14 w-14 rounded-full object-cover border-2 border-amber-400 shrink-0"
                    />
                    <div className="min-w-0 flex-1 space-y-1">
                      <p className="text-[11px] font-extrabold uppercase tracking-wider text-sky-300">
                        Aula em Áudio no Início da Fase
                      </p>
                      <p className="text-xs text-slate-200 line-clamp-2">
                        Mestre Orion explica os 3 segredos de{' '}
                        <strong className="text-amber-300">{selectedIsland.shortTitle}</strong>{' '}
                        antes do duelo!
                      </p>
                      <button
                        type="button"
                        onClick={() => setPreviewMasterForIsland(selectedIsland.id)}
                        className="inline-flex items-center gap-1 text-xs font-extrabold text-amber-400 hover:text-amber-300 cursor-pointer"
                      >
                        <Volume2 className="h-3.5 w-3.5" />
                        Ouvir Aula do Mestre Orion →
                      </button>
                    </div>
                  </div>

                  <div className="space-y-1.5">
                    <h4 className="font-display text-base font-bold text-white">
                      {selectedIsland.islandName} ({selectedIsland.shortTitle})
                    </h4>
                    <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
                      {selectedIsland.description}
                    </p>
                  </div>

                  {/* Island Progress Bar */}
                  <div className="space-y-1.5 pt-1">
                    <div className="flex items-center justify-between text-xs">
                      <span className="font-semibold text-slate-400">
                        Questões seladas na ilha
                      </span>
                      <span className="font-mono font-bold tabular-nums text-emerald-400">
                        {selectedIslandMastered} / {selectedIslandQuestions.length}
                      </span>
                    </div>
                    <div className="h-2.5 w-full overflow-hidden rounded-full bg-slate-950 p-0.5">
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

                <div className="mt-5 pt-4 border-t border-slate-800">
                  <button
                    type="button"
                    onClick={() => onStartCategory(selectedIsland.id)}
                    className="w-full inline-flex items-center justify-center gap-2 rounded-xl bg-gradient-to-r from-sky-400 to-blue-500 px-5 py-3.5 text-sm font-extrabold text-slate-950 hover:brightness-110 transition-all shadow-lg whitespace-nowrap shrink-0 cursor-pointer"
                  >
                    <Swords className="h-4 w-4" />
                    Iniciar Fase com Mestre + {selectedIsland.bossName}
                  </button>
                </div>
              </aside>
            </div>
          </section>

          {/* VISUAL MEMORY GRIMOIRE PREVIEW */}
          <section id="ancoras" className="space-y-5 scroll-mt-20">
            <div className="flex flex-wrap items-end justify-between gap-4">
              <div>
                <div className="flex items-center gap-2 text-xs font-bold text-amber-400">
                  <Sparkles className="h-4 w-4" />
                  <span>MEMÓRIA FOTOGRÁFICA PARA O EXAME GAIL</span>
                </div>
                <h2 className="font-display text-2xl sm:text-3xl font-extrabold text-white mt-1">
                  Grimório de Âncoras Visuais
                </h2>
                <p className="text-sm text-slate-300">
                  Cada questão respondida no jogo ativa uma carta visual como estas abaixo para
                  você lembrar imediatamente da resposta certa na hora da prova:
                </p>
              </div>
            </div>

            <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
              {VISUAL_GRIMOIRE_PREVIEW.map((item) => (
                <div
                  key={item.title}
                  className="rounded-2xl border border-slate-800 bg-slate-900/90 p-5 space-y-2.5 hover:border-amber-400/50 transition-colors"
                >
                  <div
                    className="h-2 w-12 rounded-full"
                    style={{ backgroundColor: item.color }}
                  />
                  <h3 className="font-display text-base font-bold text-white leading-snug">
                    {item.title}
                  </h3>
                  <p className="text-xs font-mono text-sky-300 leading-relaxed">
                    Gatilho: {item.trigger}
                  </p>
                </div>
              ))}
            </div>
          </section>

          {/* Arena de Revanche (Caderno de Erros) */}
          <section id="revisao" className="scroll-mt-20">
            <div className="rounded-2xl border-2 border-rose-500/40 bg-slate-900 p-6 sm:p-8 flex flex-col md:flex-row md:items-center md:justify-between gap-6">
              <div className="space-y-2 max-w-2xl">
                <div className="flex items-center gap-2 text-xs font-bold text-rose-400">
                  <Swords className="h-4 w-4" />
                  <span>ARENA DE REVANCHE · CADERNO DE ERROS</span>
                </div>
                <h2 className="font-display text-2xl font-extrabold text-white">
                  Derrote as Questões que Contra-Atacaram Você
                </h2>
                <p className="text-sm text-slate-300 leading-relaxed">
                  {missedIds.length > 0
                    ? `Você tem ${missedIds.length} ${
                        missedIds.length === 1 ? 'desafio pendente' : 'desafios pendentes'
                      } na Arena de Revanche. Entre para revisar as Âncoras Visuais e eliminá-los da lista!`
                    : 'Sempre que você errar uma questão em batalha, ela ficará capturada aqui para você fazer uma revanche focada antes da prova.'}
                </p>
              </div>

              <div className="flex flex-wrap items-center gap-3 shrink-0">
                <button
                  type="button"
                  disabled={missedIds.length === 0}
                  onClick={onStartReview}
                  className={`inline-flex items-center gap-2 rounded-xl px-6 py-3.5 text-sm font-extrabold whitespace-nowrap shrink-0 transition-all ${
                    missedIds.length > 0
                      ? 'bg-rose-500 text-white hover:bg-rose-400 shadow-lg cursor-pointer'
                      : 'bg-slate-800 text-slate-500 cursor-not-allowed'
                  }`}
                >
                  Entrar na Arena de Revanche ({missedIds.length})
                  <ArrowRight className="h-4 w-4" />
                </button>
                {missedIds.length > 0 && (
                  <button
                    type="button"
                    onClick={onClearMissed}
                    className="rounded-xl border border-slate-700 bg-slate-800 px-4 py-3.5 text-sm font-semibold text-slate-300 hover:bg-slate-700 whitespace-nowrap shrink-0 cursor-pointer"
                  >
                    Zerar Lista
                  </button>
                )}
              </div>
            </div>
          </section>

          {/* Rules Strip */}
          <section className="grid gap-4 sm:grid-cols-3">
            <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-5 space-y-2">
              <Heart className="h-5 w-5 text-rose-500 fill-rose-500" />
              <h3 className="font-display text-base font-bold text-white">
                Fênix GAIL (Sem Game Over Punitivo)
              </h3>
              <p className="text-sm text-slate-300 leading-relaxed">
                Perdeu os 3 corações? A Fênix GAIL restaura sua energia na hora e reinicia
                apenas o combo, permitindo concluir todas as 88 questões.
              </p>
            </div>

            <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-5 space-y-2">
              <Shield className="h-5 w-5 text-sky-400" />
              <h3 className="font-display text-base font-bold text-white">
                Escudos Aegis de Combo
              </h3>
              <p className="text-sm text-slate-300 leading-relaxed">
                A cada 3 acertos seguidos você forja 1 Escudo Aegis (máx. 2) que reflete o
                contra-ataque do Chefão e salva seu multiplicador.
              </p>
            </div>

            <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-5 space-y-2">
              <Flame className="h-5 w-5 text-amber-400 fill-amber-400" />
              <h3 className="font-display text-base font-bold text-white">
                De Comandante a Mestre GAIL
              </h3>
              <p className="text-sm text-slate-300 leading-relaxed">
                Comece como Comandante e, ao finalizar a campanha e obter sua nota oficial,
                receba o título de Mestre GAIL e suba seu Certificado Oficial no painel da
                equipe!
              </p>
            </div>
          </section>
        </>
      )}
    </main>
  );
}
