import { ChangeEvent, useEffect, useMemo, useState } from 'react';
import { motion } from 'motion/react';
import {
  Activity,
  ArrowRight,
  Award,
  CheckCircle2,
  Download,
  FileBadge,
  Flame,
  Gauge,
  RotateCcw,
  ShieldAlert,
  Sparkles,
  Swords,
  Trophy,
  Upload,
  Users,
  XCircle,
} from 'lucide-react';
import { CATEGORY_MAP } from '../data/categories';
import { QUESTION_BY_ID } from '../data/questions';
import {
  AnswerRecord,
  BoardroomTickerEvent,
  GameMode,
  OfficialCertificateAttachment,
  PlayerProfile,
  WarRoomMeters,
} from '../types/quiz';
import {
  computeCategoryStats,
  computeSessionWeightedExamScore,
  getMasteryRank,
} from '../utils/scoring';
import {
  sanitizeExternalUrl,
  uploadOfficialCertificateToServer,
} from '../utils/storage';
import { getVisualMnemonicForQuestion } from '../utils/visualMnemonics';
import {
  computeBoardroomVerdict,
  computeWarRoomAverage,
  WAR_ROOM_METER_LIST,
} from '../utils/warRoomEngine';
import { BossIllustration, ExplorerAvatar } from './BossIllustration';
import { CombatVfxBurst, CombatVfxOverlay } from './CombatVfxOverlay';
import { VisualMemoryAnchor } from './VisualMemoryAnchor';

interface SummaryViewProps {
  mode: GameMode;
  questionIds: string[];
  score: number;
  bestScore: number;
  bestStreak: number;
  answers: AnswerRecord[];
  warRoomMeters: WarRoomMeters;
  boardroomLog: BoardroomTickerEvent[];
  muted: boolean;
  playerProfile: PlayerProfile;
  onUpdateCertificate: (cert: OfficialCertificateAttachment) => void;
  onOpenTeamDashboard: () => void;
  onRetryErrors: (errorQuestionIds: string[]) => void;
  onPlayAgain: () => void;
  onReturnHome: () => void;
}

export function SummaryView({
  mode,
  questionIds,
  score,
  bestScore,
  bestStreak,
  answers,
  warRoomMeters,
  boardroomLog,
  muted,
  playerProfile,
  onUpdateCertificate,
  onOpenTeamDashboard,
  onRetryErrors,
  onPlayAgain,
  onReturnHome,
}: SummaryViewProps) {
  const [reviewFilter, setReviewFilter] = useState<'errors' | 'all'>('errors');
  const [credentialUrl, setCredentialUrl] = useState<string>(
    playerProfile.officialCertificate?.credentialUrl || ''
  );
  const [uploadSuccessMsg, setUploadSuccessMsg] = useState<string | null>(null);
  const [uploadErrorMsg, setUploadErrorMsg] = useState<string | null>(null);
  const [victoryBurst, setVictoryBurst] = useState<CombatVfxBurst | null>(null);

  const totalQuestions = answers.length;
  const correctAnswers = answers.filter((a) => a.isCorrect);
  const wrongAnswers = answers.filter((a) => !a.isCorrect);
  const accuracy =
    totalQuestions > 0 ? Math.round((correctAnswers.length / totalQuestions) * 100) : 0;

  const rank = getMasteryRank(accuracy, totalQuestions);
  const categoryStats = useMemo(
    () => computeCategoryStats(questionIds, answers),
    [questionIds, answers]
  );
  const weightedSessionExam = useMemo(
    () => computeSessionWeightedExamScore(questionIds, answers),
    [questionIds, answers]
  );

  const warRoomAvg = computeWarRoomAverage(warRoomMeters);
  const verdict = useMemo(
    () => computeBoardroomVerdict(warRoomMeters, weightedSessionExam.totalScaledScore),
    [warRoomMeters, weightedSessionExam.totalScaledScore]
  );

  useEffect(() => {
    if (weightedSessionExam.totalScaledScore >= 700) {
      setVictoryBurst({ id: Date.now(), kind: 'victory', accentColor: '#FBBF24' });
    }
  }, [weightedSessionExam.totalScaledScore]);

  const displayedAnswers = reviewFilter === 'errors' ? wrongAnswers : answers;
  const wrongQuestionIds = wrongAnswers.map((a) => a.questionId);

  const cleanName = playerProfile.playerName.trim() || 'Explorador';

  // BUG #3 FIX: Only show Mestre GAIL if truly earned (not unconditionally on mode === 'full' with 0 points!)
  const isMestreGailNow = playerProfile.isMestreGail;
  const graduatedTitle = isMestreGailNow
    ? `Mestre GAIL ${cleanName}`
    : `Comandante ${cleanName}`;

  const modeLabel =
    mode === 'exam'
      ? 'Simulado Oficial Concluído'
      : mode === 'daily'
      ? 'Crise do Dia (Daily Raid) Concluída'
      : mode === 'full'
      ? 'Campanha War Room Concluída'
      : mode === 'review'
      ? 'Arena de Revanche Concluída'
      : 'Operação de Ilha Concluída';

  const handleDownloadShareCard = () => {
    const canvas = document.createElement('canvas');
    canvas.width = 1200;
    canvas.height = 630;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    // Background
    const bgGrad = ctx.createLinearGradient(0, 0, 1200, 630);
    bgGrad.addColorStop(0, '#060B16');
    bgGrad.addColorStop(1, '#0F172A');
    ctx.fillStyle = bgGrad;
    ctx.fillRect(0, 0, 1200, 630);

    // Subtle accent border
    ctx.strokeStyle = verdict.accentHex;
    ctx.lineWidth = 6;
    ctx.strokeRect(24, 24, 1152, 582);

    ctx.fillStyle = verdict.accentHex;
    ctx.font = 'bold 24px monospace';
    ctx.fillText(`GAIL QUEST · WAR ROOM  |  ${verdict.badge}`, 70, 95);

    ctx.fillStyle = '#FFFFFF';
    ctx.font = 'bold 54px sans-serif';
    ctx.fillText(graduatedTitle, 70, 175);

    ctx.fillStyle = '#94A3B8';
    ctx.font = '26px sans-serif';
    ctx.fillText(`${modeLabel} · ${verdict.title}`, 70, 225);

    // Big Score Box
    ctx.fillStyle = '#090E1C';
    ctx.fillRect(70, 270, 320, 170);
    ctx.strokeStyle = '#334155';
    ctx.lineWidth = 2;
    ctx.strokeRect(70, 270, 320, 170);

    ctx.fillStyle = '#94A3B8';
    ctx.font = 'bold 18px monospace';
    ctx.fillText('NOTA PONDERADA GAIL', 95, 315);

    ctx.fillStyle = weightedSessionExam.isPassingReady ? '#34D399' : '#FBBF24';
    ctx.font = 'bold 64px monospace';
    ctx.fillText(`${weightedSessionExam.totalScaledScore}/1000`, 95, 395);

    // 4 War Room Meters
    WAR_ROOM_METER_LIST.forEach((m, idx) => {
      const mx = 430 + (idx % 2) * 355;
      const my = 270 + Math.floor(idx / 2) * 95;
      const val = warRoomMeters[m.key];
      ctx.fillStyle = '#090E1C';
      ctx.fillRect(mx, my, 330, 75);
      ctx.fillStyle = '#CBD5E1';
      ctx.font = 'bold 18px sans-serif';
      ctx.fillText(m.label, mx + 20, my + 32);
      ctx.fillStyle = val <= 38 ? '#F43F5E' : m.accentHex;
      ctx.font = 'bold 24px monospace';
      ctx.fillText(`${val}%`, mx + 245, my + 34);
      ctx.fillStyle = '#1E293B';
      ctx.fillRect(mx + 20, my + 48, 290, 12);
      ctx.fillStyle = val <= 38 ? '#F43F5E' : m.accentHex;
      ctx.fillRect(mx + 20, my + 48, Math.round((val / 100) * 290), 12);
    });

    ctx.fillStyle = '#E2E8F0';
    ctx.font = 'bold 22px monospace';
    ctx.fillText(
      `Precisão: ${accuracy}% (${correctAnswers.length}/${totalQuestions})  ·  XP: ${score.toLocaleString('pt-BR')}  ·  Maior Combo: ${bestStreak}x`,
      70,
      515
    );
    ctx.fillStyle = '#64748B';
    ctx.font = '18px monospace';
    ctx.fillText('Google Cloud Generative AI Leader · Playtest da Equipe', 70, 565);

    const link = document.createElement('a');
    link.download = `gail-quest-${cleanName.toLowerCase().replace(/\s+/g, '-')}.png`;
    link.href = canvas.toDataURL('image/png');
    link.click();
  };

  const handleCertificateFileUpload = (e: ChangeEvent<HTMLInputElement>) => {
    setUploadErrorMsg(null);
    setUploadSuccessMsg(null);
    const file = e.target.files?.[0];
    if (!file) return;

    if (file.size > 10 * 1024 * 1024) {
      setUploadErrorMsg('O arquivo deve ter no máximo 10 MB.');
      return;
    }

    const safeUrl = credentialUrl.trim() ? sanitizeExternalUrl(credentialUrl) : undefined;
    if (credentialUrl.trim() && !safeUrl) {
      setUploadErrorMsg('Link da credencial inválido. Use um endereço https://.');
      return;
    }

    const reader = new FileReader();
    reader.onload = async () => {
      const dataUrl = typeof reader.result === 'string' ? reader.result : '';
      if (!dataUrl) {
        setUploadErrorMsg('Erro ao ler o arquivo.');
        return;
      }

      const cert: OfficialCertificateAttachment = {
        fileName: file.name,
        mimeType: file.type || 'application/octet-stream',
        fileDataUrl: dataUrl,
        hasFile: true,
        credentialUrl: safeUrl,
        examPassDate: new Date().toISOString().slice(0, 10),
        uploadedAt: Date.now(),
      };

      const res = await uploadOfficialCertificateToServer(playerProfile.playerId, cert);
      if (!res) {
        setUploadErrorMsg('Não foi possível salvar no servidor agora. Tente novamente.');
        return;
      }

      onUpdateCertificate({
        fileName: cert.fileName,
        mimeType: cert.mimeType,
        hasFile: true,
        credentialUrl: safeUrl,
        examPassDate: cert.examPassDate,
        uploadedAt: cert.uploadedAt,
      });
      setUploadSuccessMsg(
        'Certificado Oficial do Google Cloud salvo e publicado no Painel da Equipe!'
      );
    };
    reader.readAsDataURL(file);
  };

  return (
    <main className="mx-auto max-w-[1200px] px-4 sm:px-6 py-8 space-y-8 text-white">
      {/* BOARDROOM EXECUTIVE VERDICT HERO BANNER */}
      <motion.section
        initial={{ opacity: 0, y: 14 }}
        animate={{ opacity: 1, y: 0 }}
        className="relative overflow-hidden war-surface rounded-3xl border-2 p-6 sm:p-8 space-y-6 shadow-2xl"
        style={{ borderColor: `${verdict.accentHex}88` }}
      >
        <CombatVfxOverlay burst={victoryBurst} />

        <div className="relative z-20 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-6">
          <div className="flex items-start gap-4 max-w-2xl">
            <ExplorerAvatar
              avatarId={playerProfile.avatarId}
              className="w-20 h-20 sm:w-24 sm:h-24 shrink-0"
            />
            <div className="space-y-2.5">
              <div className="flex flex-wrap items-center gap-2">
                <span
                  className="inline-flex items-center gap-1.5 rounded-xl px-3 py-1 text-xs font-black text-slate-950 shadow"
                  style={{ backgroundColor: verdict.accentHex }}
                >
                  {verdict.tier === 'critical' ? (
                    <ShieldAlert className="h-4 w-4" />
                  ) : (
                    <Trophy className="h-4 w-4" />
                  )}
                  {verdict.badge}
                </span>
                <span className="rounded-xl border border-slate-700 bg-slate-950 px-3 py-1 font-mono text-xs font-bold text-slate-300">
                  {modeLabel} · {totalQuestions} desafios
                </span>
              </div>

              <h1 className="font-display text-2xl sm:text-4xl font-extrabold text-white leading-tight">
                {verdict.title}
              </h1>

              <p className="text-sm text-slate-200 leading-relaxed">
                {verdict.executiveSummary}{' '}
                <strong className="text-amber-300">
                  ({graduatedTitle} · {rank.title})
                </strong>
              </p>
            </div>
          </div>

          <div className="flex flex-wrap items-center gap-2.5 shrink-0">
            <button
              type="button"
              onClick={handleDownloadShareCard}
              className="inline-flex items-center gap-2 rounded-xl border border-sky-400/50 bg-sky-500/15 px-4 py-3 text-xs sm:text-sm font-extrabold text-sky-200 hover:bg-sky-500/25 cursor-pointer"
            >
              <Download className="h-4 w-4" />
              Baixar Card PNG
            </button>

            <button
              type="button"
              onClick={onOpenTeamDashboard}
              className="inline-flex items-center gap-2 rounded-xl bg-emerald-400 px-4 py-3 text-xs sm:text-sm font-extrabold text-slate-950 hover:bg-emerald-300 cursor-pointer"
            >
              <Users className="h-4 w-4" />
              Painel da Equipe
            </button>

            {wrongQuestionIds.length > 0 && (
              <button
                type="button"
                onClick={() => onRetryErrors(wrongQuestionIds)}
                className="inline-flex items-center gap-2 rounded-xl bg-rose-500 px-4 py-3 text-xs sm:text-sm font-extrabold text-white hover:bg-rose-400 cursor-pointer"
              >
                <Swords className="h-4 w-4" />
                Revanche ({wrongQuestionIds.length})
              </button>
            )}

            <button
              type="button"
              onClick={onPlayAgain}
              className="inline-flex items-center gap-2 rounded-xl bg-amber-400 px-4 py-3 text-xs sm:text-sm font-extrabold text-slate-950 hover:bg-amber-300 cursor-pointer"
            >
              <RotateCcw className="h-4 w-4" />
              Jogar Novamente
            </button>

            <button
              type="button"
              onClick={onReturnHome}
              className="rounded-xl border border-slate-700 bg-slate-800 px-4 py-3 text-xs sm:text-sm font-bold text-slate-200 hover:bg-slate-700 cursor-pointer"
            >
              Voltar ao Hub
            </button>
          </div>
        </div>

        {/* 4 WAR ROOM FINAL KPI METERS */}
        <div className="relative z-20 rounded-2xl border border-slate-800 bg-slate-950/90 p-5 space-y-3">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <span className="inline-flex items-center gap-2 text-xs font-extrabold uppercase tracking-wider text-sky-300">
              <Gauge className="h-4 w-4" />
              RELATÓRIO FINAL DOS 4 PILARES DO WAR ROOM
            </span>
            <span className="font-mono text-xs font-black text-amber-300">
              SAÚDE MÉDIA DA EMPRESA: {warRoomAvg}%
            </span>
          </div>

          <div className="grid gap-3.5 sm:grid-cols-2 lg:grid-cols-4">
            {WAR_ROOM_METER_LIST.map((m) => {
              const val = warRoomMeters[m.key];
              const isDanger = val <= 38;
              return (
                <div
                  key={m.key}
                  className={`rounded-xl border p-3.5 space-y-2 ${
                    isDanger
                      ? 'border-rose-500/60 bg-rose-950/25'
                      : 'border-slate-800 bg-slate-900/80'
                  }`}
                >
                  <div className="flex items-center justify-between text-xs font-bold">
                    <span className="text-white">{m.label}</span>
                    <span
                      className="font-mono font-black tabular-nums"
                      style={{ color: isDanger ? '#F43F5E' : m.accentHex }}
                    >
                      {val}%
                    </span>
                  </div>
                  <div className="h-2.5 w-full overflow-hidden rounded-full bg-slate-800">
                    <div
                      className="h-full rounded-full"
                      style={{
                        width: `${val}%`,
                        backgroundColor: isDanger ? '#F43F5E' : m.accentHex,
                      }}
                    />
                  </div>
                  <p className="text-[11px] text-slate-400">{m.subtitle}</p>
                </div>
              );
            })}
          </div>
        </div>

        {/* Core Score KPI Strip */}
        <div className="relative z-20 grid gap-3.5 sm:grid-cols-2 lg:grid-cols-5">
          <div className="rounded-xl bg-slate-950 border border-slate-800 p-4">
            <div className="flex items-center gap-1.5 text-xs text-slate-400">
              <Award className="h-3.5 w-3.5 text-amber-400" />
              <span>Nota Ponderada GAIL</span>
            </div>
            <p
              className={`mt-1 font-mono text-2xl font-extrabold tabular-nums ${
                weightedSessionExam.isPassingReady ? 'text-emerald-400' : 'text-amber-400'
              }`}
            >
              {weightedSessionExam.totalScaledScore}/1000
            </p>
            <p className="text-[11px] text-slate-400 mt-0.5">
              {weightedSessionExam.isPassingReady ? '★ Acima da meta (700)' : 'Meta oficial: 700 pts'}
            </p>
          </div>

          <div className="rounded-xl bg-slate-950 border border-slate-800 p-4">
            <div className="flex items-center gap-1.5 text-xs text-slate-400">
              <Trophy className="h-3.5 w-3.5 text-amber-400" />
              <span>XP Total</span>
            </div>
            <p className="mt-1 font-mono text-2xl font-extrabold tabular-nums text-amber-400">
              {score.toLocaleString('pt-BR')}
            </p>
            <p className="text-[11px] text-slate-400 mt-0.5 tabular-nums">
              Recorde: {Math.max(bestScore, score).toLocaleString('pt-BR')} XP
            </p>
          </div>

          <div className="rounded-xl bg-slate-950 border border-slate-800 p-4">
            <div className="flex items-center gap-1.5 text-xs text-slate-400">
              <CheckCircle2 className="h-3.5 w-3.5 text-emerald-400" />
              <span>Precisão</span>
            </div>
            <p className="mt-1 font-mono text-2xl font-extrabold tabular-nums text-emerald-400">
              {accuracy}%
            </p>
            <p className="text-[11px] text-slate-400 mt-0.5 tabular-nums">
              {correctAnswers.length}/{totalQuestions} incidentes contidos
            </p>
          </div>

          <div className="rounded-xl bg-slate-950 border border-slate-800 p-4">
            <div className="flex items-center gap-1.5 text-xs text-slate-400">
              <Flame className="h-3.5 w-3.5 text-amber-400" />
              <span>Maior Combo</span>
            </div>
            <p className="mt-1 font-mono text-2xl font-extrabold tabular-nums text-white">
              {bestStreak}
            </p>
            <p className="text-[11px] text-slate-400 mt-0.5">Acertos seguidos</p>
          </div>

          <div className="rounded-xl bg-slate-950 border border-slate-800 p-4">
            <div className="flex items-center gap-1.5 text-xs text-slate-400">
              <XCircle className="h-3.5 w-3.5 text-rose-400" />
              <span>Para Revisar</span>
            </div>
            <p className="mt-1 font-mono text-2xl font-extrabold tabular-nums text-rose-400">
              {wrongAnswers.length}
            </p>
            <p className="text-[11px] text-slate-400 mt-0.5">Com Pílula Sonora abaixo</p>
          </div>
        </div>
      </motion.section>

      {/* BOARDROOM RECENT LOG */}
      {boardroomLog.length > 0 && (
        <section className="rounded-2xl border border-slate-800 bg-slate-900/90 p-5 space-y-3">
          <div className="flex items-center gap-2 text-xs font-extrabold uppercase tracking-wider text-sky-300">
            <Activity className="h-4 w-4" />
            <span>Últimos Eventos Registrados na Sala de Crise</span>
          </div>
          <div className="grid gap-2 md:grid-cols-2">
            {boardroomLog.slice(0, 6).map((ev) => (
              <div
                key={ev.id}
                className="flex items-center justify-between gap-3 rounded-xl border border-slate-800 bg-slate-950 px-3.5 py-2.5 text-xs"
              >
                <span className="text-slate-200 truncate">{ev.headline}</span>
                <span
                  className={`font-mono font-bold shrink-0 ${
                    ev.severity === 'positive'
                      ? 'text-emerald-400'
                      : ev.severity === 'shield'
                      ? 'text-sky-400'
                      : 'text-rose-400'
                  }`}
                >
                  {ev.impactSummary}
                </span>
              </div>
            ))}
          </div>
        </section>
      )}

      {/* 4-SECTION WEIGHTED EXAM BREAKDOWN */}
      <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6 space-y-5">
        <div>
          <h2 className="font-display text-xl font-bold text-white">
            Desempenho pelas 4 Seções Oficiais (30% · 35% · 20% · 15%)
          </h2>
          <p className="text-xs sm:text-sm text-slate-400 mt-1">
            Distribuição segundo os pesos oficiais da certificação Generative AI Leader.
          </p>
        </div>

        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {weightedSessionExam.sections.map((sec) => (
            <div
              key={sec.sectionNumber}
              className="rounded-xl border border-slate-800 bg-slate-950 p-4 space-y-3"
            >
              <div className="flex items-center justify-between gap-2">
                <span
                  className="rounded-md px-2 py-0.5 font-mono text-xs font-black text-slate-950"
                  style={{ backgroundColor: sec.accentHex }}
                >
                  SEÇÃO {sec.sectionNumber} ({sec.weightPercent}%)
                </span>
                <span className="font-mono text-xs font-extrabold text-amber-400">
                  {sec.accuracyPercent}%
                </span>
              </div>
              <p className="font-display text-sm font-bold text-white leading-snug">
                {sec.title.replace(/^Seção \d+:\s*/, '')}
              </p>
              <div className="h-2 w-full overflow-hidden rounded-full bg-slate-800">
                <div
                  className="h-full rounded-full"
                  style={{
                    width: `${sec.accuracyPercent}%`,
                    backgroundColor: sec.accentHex,
                  }}
                />
              </div>
              <p className="text-xs font-mono text-slate-400 tabular-nums">
                {sec.correctQuestions}/{sec.answeredQuestions} acertos ·{' '}
                <strong className="text-emerald-400">
                  {sec.weightedPointsEarned}/{sec.maxWeightedPoints} pts
                </strong>
              </p>
            </div>
          ))}
        </div>
      </section>

      {/* ISLAND GUARDIANS GALLERY */}
      <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6 space-y-5">
        <h2 className="font-display text-xl font-bold text-white">
          Domínio por Ilha & Guardião
        </h2>
        <div className="grid gap-3.5 sm:grid-cols-2 lg:grid-cols-3">
          {categoryStats.map((stat) => {
            const cat = CATEGORY_MAP[stat.categoryId];
            return (
              <div
                key={stat.categoryId}
                className="rounded-xl border border-slate-800 bg-slate-950 p-4 flex items-center gap-4"
              >
                <BossIllustration categoryId={stat.categoryId} className="w-14 h-14 shrink-0" />
                <div className="flex-1 min-w-0 space-y-1.5">
                  <div className="flex items-center justify-between gap-2">
                    <p className="text-xs font-bold text-sky-400 truncate">
                      0{cat.islandNumber}. {cat.islandName}
                    </p>
                    <span className="font-mono text-xs font-extrabold text-amber-400">
                      {stat.accuracy}%
                    </span>
                  </div>
                  <div className="h-2 w-full overflow-hidden rounded-full bg-slate-800">
                    <div
                      className="h-full rounded-full bg-emerald-400"
                      style={{ width: `${stat.accuracy}%` }}
                    />
                  </div>
                  <p className="text-[11px] font-mono text-slate-400">
                    {stat.correct}/{stat.answered} incidentes contidos
                  </p>
                </div>
              </div>
            );
          })}
        </div>
      </section>

      {/* OFFICIAL CERTIFICATE UPLOAD BOX */}
      <section className="rounded-2xl border border-emerald-400/45 bg-gradient-to-r from-emerald-950/35 via-slate-900 to-slate-950 p-6 space-y-4">
        <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
          <div className="space-y-1 max-w-2xl">
            <span className="inline-flex items-center gap-1.5 text-xs font-extrabold uppercase tracking-wider text-emerald-300">
              <FileBadge className="h-4 w-4" />
              CERTIFICADO OFICIAL GOOGLE CLOUD
            </span>
            <h2 className="font-display text-lg sm:text-xl font-extrabold text-white">
              Passou na prova oficial? Publique seu certificado no Painel da Equipe!
            </h2>
          </div>

          <div className="flex flex-wrap items-center gap-2.5 shrink-0">
            <label className="inline-flex items-center justify-center gap-2 rounded-xl bg-emerald-400 px-5 py-3 text-xs sm:text-sm font-extrabold text-slate-950 hover:bg-emerald-300 cursor-pointer">
              <Upload className="h-4 w-4" />
              <span>
                {playerProfile.officialCertificate
                  ? `Enviado (${playerProfile.officialCertificate.fileName})`
                  : 'Subir Certificado (PDF/Img)'}
              </span>
              <input
                type="file"
                accept=".pdf,image/png,image/jpeg,image/webp"
                onChange={handleCertificateFileUpload}
                className="hidden"
              />
            </label>
            <button
              type="button"
              onClick={onOpenTeamDashboard}
              className="inline-flex items-center gap-1.5 rounded-xl border border-emerald-400/45 bg-slate-950 px-4 py-3 text-xs sm:text-sm font-extrabold text-emerald-300 hover:bg-slate-900 cursor-pointer"
            >
              <Sparkles className="h-4 w-4" />
              Ver Equipe
            </button>
          </div>
        </div>

        <input
          type="url"
          value={credentialUrl}
          onChange={(e) => setCredentialUrl(e.target.value)}
          placeholder="Opcional: Link da Credencial Oficial (https://www.credential.net/...)"
          className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-2.5 text-xs text-white placeholder:text-slate-500 focus:border-emerald-400 focus:outline-none"
        />

        {uploadSuccessMsg && (
          <p className="text-xs font-bold text-emerald-300 bg-emerald-950/70 border border-emerald-500/40 rounded-xl px-4 py-2">
            ✓ {uploadSuccessMsg}
          </p>
        )}
        {uploadErrorMsg && (
          <p className="text-xs font-bold text-rose-300 bg-rose-950/70 border border-rose-500/40 rounded-xl px-4 py-2">
            {uploadErrorMsg}
          </p>
        )}
      </section>

      {/* ANSWER REVIEW WITH AUDIO MEMORY PILLS */}
      <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6 space-y-5">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="font-display text-xl font-bold text-white">
              Revisão com Pílulas Sonoras de Prova
            </h2>
            <p className="text-xs sm:text-sm text-slate-400">
              Clique em “Ouvir Lembrete de Prova” em qualquer card para reforçar o conceito.
            </p>
          </div>
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={() => setReviewFilter('errors')}
              className={`rounded-xl px-3.5 py-2 text-xs font-extrabold cursor-pointer ${
                reviewFilter === 'errors'
                  ? 'bg-rose-500 text-white'
                  : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
              }`}
            >
              Só Erros ({wrongAnswers.length})
            </button>
            <button
              type="button"
              onClick={() => setReviewFilter('all')}
              className={`rounded-xl px-3.5 py-2 text-xs font-extrabold cursor-pointer ${
                reviewFilter === 'all'
                  ? 'bg-amber-400 text-slate-950'
                  : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
              }`}
            >
              Todas ({answers.length})
            </button>
          </div>
        </div>

        {displayedAnswers.length === 0 ? (
          <div className="rounded-xl border border-emerald-500/35 bg-emerald-950/20 p-6 text-center space-y-1">
            <CheckCircle2 className="h-8 w-8 text-emerald-400 mx-auto" />
            <p className="font-display text-base font-bold text-white">
              Zero erros nesta sessão!
            </p>
            <p className="text-xs text-slate-400">
              Mude o filtro para “Todas” se quiser revisar e ouvir as pílulas sonoras.
            </p>
          </div>
        ) : (
          <div className="space-y-5">
            {displayedAnswers.map((ans) => {
              const q = QUESTION_BY_ID[ans.questionId];
              if (!q) return null;
              const mnemonic = getVisualMnemonicForQuestion(q);
              const correctOpts = q.options.filter((o) => o.isCorrect);
              const chosenWrong = q.options.filter(
                (o) => ans.selectedOptionIds.includes(o.id) && !o.isCorrect
              );

              return (
                <div
                  key={ans.questionId}
                  className={`rounded-2xl border p-5 space-y-4 ${
                    ans.isCorrect
                      ? 'border-emerald-500/35 bg-slate-950'
                      : 'border-rose-500/45 bg-slate-950'
                  }`}
                >
                  <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
                    <span className="font-mono font-bold text-amber-400">
                      {CATEGORY_MAP[q.category].islandName} · {q.id.toUpperCase()}
                    </span>
                    <span
                      className={`font-mono font-black ${
                        ans.isCorrect ? 'text-emerald-400' : 'text-rose-400'
                      }`}
                    >
                      {ans.isCorrect ? `✓ ACERTO (+${ans.pointsEarned} XP)` : '✗ ERRO'}
                    </span>
                  </div>

                  <p className="font-display text-base font-semibold text-white leading-snug">
                    {q.prompt}
                  </p>

                  {chosenWrong.length > 0 && (
                    <div className="rounded-xl border border-rose-500/35 bg-rose-950/30 p-3.5 space-y-1">
                      <p className="text-[11px] font-bold uppercase text-rose-300">
                        Sua escolha incorreta:
                      </p>
                      {chosenWrong.map((w) => (
                        <div key={w.id}>
                          <p className="text-xs sm:text-sm font-bold text-white">• {w.text}</p>
                          {w.wrongReason && (
                            <p className="text-xs text-rose-100/90 mt-0.5">{w.wrongReason}</p>
                          )}
                        </div>
                      ))}
                    </div>
                  )}

                  <div className="rounded-xl border border-emerald-500/30 bg-emerald-950/20 p-3.5 space-y-1">
                    <p className="text-[11px] font-bold uppercase text-emerald-300">
                      Resposta Correta:
                    </p>
                    {correctOpts.map((c) => (
                      <p key={c.id} className="text-xs sm:text-sm font-bold text-white">
                        • {c.text}
                      </p>
                    ))}
                    <p className="pt-1.5 text-xs text-slate-300 leading-relaxed">
                      {q.pedagogicalExplanation}
                    </p>
                  </div>

                  <VisualMemoryAnchor
                    mnemonic={mnemonic}
                    isSuccess={ans.isCorrect}
                    mutedFx={muted}
                  />
                </div>
              );
            })}
          </div>
        )}
      </section>
    </main>
  );
}
