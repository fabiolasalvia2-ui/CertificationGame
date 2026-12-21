import { ChangeEvent, useMemo, useState } from 'react';
import {
  ArrowRight,
  Award,
  CheckCircle2,
  FileBadge,
  Flame,
  RotateCcw,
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
  GameMode,
  OfficialCertificateAttachment,
  PlayerProfile,
} from '../types/quiz';
import {
  computeCategoryStats,
  computeSessionWeightedExamScore,
  getMasteryRank,
} from '../utils/scoring';
import { uploadOfficialCertificateToServer } from '../utils/storage';
import { getVisualMnemonicForQuestion } from '../utils/visualMnemonics';
import { BossIllustration, ExplorerAvatar } from './BossIllustration';
import { VisualMemoryAnchor } from './VisualMemoryAnchor';

interface SummaryViewProps {
  mode: GameMode;
  questionIds: string[];
  score: number;
  bestScore: number;
  bestStreak: number;
  answers: AnswerRecord[];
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

  const displayedAnswers = reviewFilter === 'errors' ? wrongAnswers : answers;
  const wrongQuestionIds = wrongAnswers.map((a) => a.questionId);

  const cleanName = playerProfile.playerName.trim() || 'Explorador';
  const earnedMestreGailNow =
    playerProfile.isMestreGail ||
    weightedSessionExam.totalScaledScore >= 700 ||
    mode === 'full';

  const graduatedTitle = earnedMestreGailNow
    ? `Mestre GAIL ${cleanName}`
    : `Comandante ${cleanName}`;

  const modeLabel =
    mode === 'full'
      ? 'Campanha GAIL Concluída'
      : mode === 'review'
      ? 'Arena de Revanche Concluída'
      : 'Guardião da Ilha Derrotado';

  const handleCertificateFileUpload = (e: ChangeEvent<HTMLInputElement>) => {
    setUploadErrorMsg(null);
    setUploadSuccessMsg(null);
    const file = e.target.files?.[0];
    if (!file) return;

    if (file.size > 10 * 1024 * 1024) {
      setUploadErrorMsg('O arquivo deve ter no máximo 10 MB.');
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
        credentialUrl: credentialUrl.trim() || undefined,
        examPassDate: new Date().toISOString().slice(0, 10),
        uploadedAt: Date.now(),
      };

      onUpdateCertificate(cert);
      await uploadOfficialCertificateToServer(playerProfile.playerId, cert);
      setUploadSuccessMsg(
        'Certificado Oficial do Google Cloud salvo e publicado no Painel Geral da Equipe!'
      );
    };
    reader.readAsDataURL(file);
  };

  return (
    <main className="mx-auto max-w-[1240px] px-4 sm:px-6 py-10 space-y-10 text-white">
      {/* Victory & Mestre GAIL Graduation Hero Banner */}
      <section className="rounded-3xl border-2 border-amber-400/70 bg-gradient-to-b from-slate-900 via-slate-900 to-slate-950 p-6 sm:p-8 space-y-6 shadow-2xl">
        <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-6">
          <div className="flex items-start gap-4 max-w-2xl">
            <ExplorerAvatar
              avatarId={playerProfile.avatarId}
              className="w-20 h-20 sm:w-24 sm:h-24 shrink-0"
            />
            <div className="space-y-3">
              <div className="flex flex-wrap items-center gap-2">
                <span className="inline-flex items-center gap-1.5 rounded-xl bg-amber-400 px-3.5 py-1.5 text-xs font-black text-slate-950 shadow">
                  <Trophy className="h-4 w-4" />
                  TÍTULO CONCEDIDO: {graduatedTitle.toUpperCase()}
                </span>
                <span className="rounded-xl border border-emerald-400/50 bg-emerald-500/15 px-3 py-1.5 font-mono text-xs font-bold text-emerald-300">
                  ★ {modeLabel} · {totalQuestions} desafios
                </span>
              </div>

              <h1 className="font-display text-3xl sm:text-4xl font-extrabold text-white leading-tight">
                Parabéns, <span className="text-amber-400">{graduatedTitle}</span>!
              </h1>

              <p className="text-sm sm:text-base text-slate-200 leading-relaxed">
                Você iniciou a jornada como{' '}
                <strong className="text-sky-300">Comandante {cleanName}</strong>, concluiu a
                missão com nota ponderada de{' '}
                <strong className="text-amber-300 font-mono">
                  {weightedSessionExam.totalScaledScore}/1000 pontos
                </strong>{' '}
                e conquistou o título oficial do jogo:{' '}
                <strong className="text-emerald-300">Mestre GAIL</strong>! ({rank.title} —{' '}
                {rank.subtitle})
              </p>
            </div>
          </div>

          <div className="flex flex-wrap items-center gap-3 shrink-0">
            <button
              type="button"
              onClick={onOpenTeamDashboard}
              className="inline-flex items-center gap-2 rounded-xl bg-emerald-400 px-5 py-3 text-sm font-extrabold text-slate-950 hover:bg-emerald-300 transition-colors whitespace-nowrap shrink-0 cursor-pointer shadow-lg"
            >
              <Users className="h-4 w-4" />
              Ver Painel Geral da Equipe
            </button>

            {wrongQuestionIds.length > 0 && (
              <button
                type="button"
                onClick={() => onRetryErrors(wrongQuestionIds)}
                className="inline-flex items-center gap-2 rounded-xl bg-rose-500 px-5 py-3 text-sm font-extrabold text-white hover:bg-rose-400 transition-colors whitespace-nowrap shrink-0 cursor-pointer shadow-lg"
              >
                <Swords className="h-4 w-4" />
                Revanche nos {wrongQuestionIds.length}{' '}
                {wrongQuestionIds.length === 1 ? 'Erro' : 'Erros'}
                <ArrowRight className="h-4 w-4" />
              </button>
            )}
            <button
              type="button"
              onClick={onPlayAgain}
              className="inline-flex items-center gap-2 rounded-xl bg-amber-400 px-5 py-3 text-sm font-extrabold text-slate-950 hover:bg-amber-300 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
            >
              <RotateCcw className="h-4 w-4" />
              Jogar Novamente
            </button>
            <button
              type="button"
              onClick={onReturnHome}
              className="rounded-xl border border-slate-700 bg-slate-800 px-4 py-3 text-sm font-bold text-slate-200 hover:bg-slate-700 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
            >
              Mapa Mundial
            </button>
          </div>
        </div>

        {/* KPI Strip */}
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-5 pt-6 border-t border-slate-800">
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
            <p className="text-xs text-slate-400 mt-0.5">
              {weightedSessionExam.isPassingReady
                ? '★ Acima da meta (700)'
                : 'Meta oficial: 700 pts'}
            </p>
          </div>

          <div className="rounded-xl bg-slate-950 border border-slate-800 p-4">
            <div className="flex items-center gap-1.5 text-xs text-slate-400">
              <Trophy className="h-3.5 w-3.5 text-amber-400" />
              <span>XP Total (Ponderado)</span>
            </div>
            <p className="mt-1 font-mono text-2xl font-extrabold tabular-nums text-amber-400">
              {score.toLocaleString('pt-BR')}
            </p>
            <p className="text-xs text-slate-400 mt-0.5 tabular-nums">
              Recorde: {Math.max(bestScore, score).toLocaleString('pt-BR')} XP
            </p>
          </div>

          <div className="rounded-xl bg-slate-950 border border-slate-800 p-4">
            <div className="flex items-center gap-1.5 text-xs text-slate-400">
              <CheckCircle2 className="h-3.5 w-3.5 text-emerald-400" />
              <span>Precisão GAIL</span>
            </div>
            <p className="mt-1 font-mono text-2xl font-extrabold tabular-nums text-emerald-400">
              {accuracy}%
            </p>
            <p className="text-xs text-slate-400 mt-0.5 tabular-nums">
              {correctAnswers.length} de {totalQuestions} golpes certeiros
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
            <p className="text-xs text-slate-400 mt-0.5">Acertos consecutivos</p>
          </div>

          <div className="rounded-xl bg-slate-950 border border-slate-800 p-4">
            <div className="flex items-center gap-1.5 text-xs text-slate-400">
              <XCircle className="h-3.5 w-3.5 text-rose-400" />
              <span>Para Revisar</span>
            </div>
            <p className="mt-1 font-mono text-2xl font-extrabold tabular-nums text-rose-400">
              {wrongAnswers.length}
            </p>
            <p className="text-xs text-slate-400 mt-0.5">Com Âncora Visual abaixo</p>
          </div>
        </div>
      </section>

      {/* OFFICIAL GOOGLE CLOUD EXAM CERTIFICATE UPLOAD SECTION (POST-OFFICIAL EXAM) */}
      <section className="rounded-3xl border-2 border-emerald-400/60 bg-gradient-to-r from-emerald-950/40 via-slate-900 to-slate-950 p-6 sm:p-8 space-y-5 shadow-xl">
        <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-6">
          <div className="space-y-2 max-w-2xl">
            <div className="inline-flex items-center gap-2 text-xs font-extrabold uppercase tracking-wider text-emerald-300">
              <FileBadge className="h-4 w-4" />
              <span>CERTIFICADO DA PROVA OFICIAL GOOGLE CLOUD (EXTERNO AO JOGO)</span>
            </div>
            <h2 className="font-display text-2xl font-extrabold text-white">
              Suba seu Certificado Oficial após passar na Prova do Google Cloud
            </h2>
            <p className="text-sm text-slate-300 leading-relaxed">
              Já realizou a prova oficial de certificação do Google Cloud e foi aprovado?
              Suba aqui o PDF ou imagem do seu <strong className="text-white">Certificado Oficial</strong>{' '}
              para exibir o selo verificado ao lado do seu título de{' '}
              <strong className="text-amber-300">{graduatedTitle}</strong> no Painel Geral da
              Equipe!
            </p>
          </div>

          <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-3 shrink-0">
            <label className="inline-flex items-center justify-center gap-2 rounded-xl bg-emerald-400 px-6 py-3.5 text-sm font-extrabold text-slate-950 hover:bg-emerald-300 transition-colors shadow-lg cursor-pointer whitespace-nowrap">
              <Upload className="h-4 w-4" />
              <span>
                {playerProfile.officialCertificate
                  ? `Certificado Enviado (${playerProfile.officialCertificate.fileName})`
                  : 'Subir Certificado Oficial (PDF / Imagem)'}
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
              className="inline-flex items-center justify-center gap-2 rounded-xl border border-emerald-400/50 bg-slate-950 px-5 py-3.5 text-sm font-extrabold text-emerald-300 hover:bg-slate-900 transition-colors cursor-pointer whitespace-nowrap"
            >
              <Sparkles className="h-4 w-4" />
              Abrir Painel da Equipe
            </button>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-3 pt-2 border-t border-slate-800/80">
          <input
            type="url"
            value={credentialUrl}
            onChange={(e) => setCredentialUrl(e.target.value)}
            placeholder="Opcional: Link da Credencial Oficial (https://www.credential.net/...)"
            className="flex-1 min-w-[260px] rounded-xl border border-slate-700 bg-slate-950 px-4 py-2.5 text-xs text-white placeholder:text-slate-500 focus:border-emerald-400 focus:outline-none"
          />
          {playerProfile.officialCertificate && (
            <span className="inline-flex items-center gap-1.5 text-xs font-extrabold text-emerald-400">
              <CheckCircle2 className="h-4 w-4" />
              Publicado no Painel Geral da Equipe
            </span>
          )}
        </div>

        {uploadSuccessMsg && (
          <p className="text-xs font-bold text-emerald-300 bg-emerald-950/70 border border-emerald-500/40 rounded-xl px-4 py-2.5">
            ✓ {uploadSuccessMsg}
          </p>
        )}
        {uploadErrorMsg && (
          <p className="text-xs font-bold text-rose-300 bg-rose-950/70 border border-rose-500/40 rounded-xl px-4 py-2.5">
            {uploadErrorMsg}
          </p>
        )}
      </section>

      {/* Official GAIL Exam Guide 4-Section Weighted Report */}
      <section className="rounded-2xl border border-slate-800 bg-slate-900 p-8 space-y-6">
        <div>
          <h2 className="font-display text-xl font-bold text-white">
            Resultado Ponderado pelas 4 Seções do Guia do Exame (30% · 35% · 20% · 15%)
          </h2>
          <p className="text-sm text-slate-400 mt-1">
            Veja como seu desempenho se distribui segundo os pesos oficiais da certificação Google
            Cloud Generative AI Leader.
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
                {sec.correctQuestions}/{sec.answeredQuestions} acertos · Peso:{' '}
                <strong className="text-emerald-400">
                  {sec.weightedPointsEarned}/{sec.maxWeightedPoints} pts
                </strong>
              </p>
            </div>
          ))}
        </div>
      </section>

      {/* Island Guardians Defeated Gallery */}
      <section className="rounded-2xl border border-slate-800 bg-slate-900 p-8 space-y-6">
        <div>
          <h2 className="font-display text-xl font-bold text-white">
            Domínio por Ilha & Guardião GAIL
          </h2>
          <p className="text-sm text-slate-400 mt-1">
            Confira seu percentual de vitória contra cada Chefão da certificação.
          </p>
        </div>

        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {categoryStats.map((stat) => {
            const cat = CATEGORY_MAP[stat.categoryId];
            return (
              <div
                key={stat.categoryId}
                className="rounded-xl border border-slate-800 bg-slate-950 p-4 flex items-center gap-4"
              >
                <BossIllustration
                  categoryId={stat.categoryId}
                  className="w-16 h-16 shrink-0"
                />
                <div className="flex-1 min-w-0 space-y-1.5">
                  <div className="flex items-center justify-between gap-2">
                    <p className="text-xs font-bold text-sky-400 truncate">
                      0{cat.islandNumber}. {cat.islandName} (S{cat.examSectionNumber}·
                      {cat.examSectionWeightPercent}%)
                    </p>
                    <span className="font-mono text-xs font-extrabold tabular-nums text-amber-400 shrink-0">
                      {stat.accuracy}%
                    </span>
                  </div>
                  <p className="font-display text-sm font-bold text-white truncate">
                    {cat.bossName}
                  </p>
                  <div className="h-2 w-full overflow-hidden rounded-full bg-slate-800">
                    <div
                      className={`h-full transition-all ${
                        stat.accuracy >= 80
                          ? 'bg-emerald-400'
                          : stat.accuracy >= 50
                          ? 'bg-amber-400'
                          : 'bg-rose-500'
                      }`}
                      style={{ width: `${stat.accuracy}%` }}
                    />
                  </div>
                  <p className="text-[11px] text-slate-400 tabular-nums">
                    {stat.correct} de {stat.answered} derrotadas
                  </p>
                </div>
              </div>
            );
          })}
        </div>
      </section>

      {/* Detailed Pedagogical & Visual Anchor Review */}
      <section className="space-y-5">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <h2 className="font-display text-xl font-bold text-white">
              Grimório Pós-Batalha: Âncoras Visuais e Explicações
            </h2>
            <p className="text-sm text-slate-400 mt-1">
              Revise a Âncora Visual de cada erro para fixar a resposta certa antes da prova GAIL.
            </p>
          </div>

          <div className="flex items-center gap-1 p-1 bg-slate-900 border border-slate-800 rounded-xl">
            <button
              type="button"
              onClick={() => setReviewFilter('errors')}
              className={`px-3.5 py-1.5 text-xs font-bold rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
                reviewFilter === 'errors'
                  ? 'bg-amber-400 text-slate-950'
                  : 'text-slate-300 hover:text-white'
              }`}
            >
              Apenas Erros ({wrongAnswers.length})
            </button>
            <button
              type="button"
              onClick={() => setReviewFilter('all')}
              className={`px-3.5 py-1.5 text-xs font-bold rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
                reviewFilter === 'all'
                  ? 'bg-amber-400 text-slate-950'
                  : 'text-slate-300 hover:text-white'
              }`}
            >
              Todas ({answers.length})
            </button>
          </div>
        </div>

        {displayedAnswers.length === 0 ? (
          <div className="rounded-2xl border border-emerald-500/40 bg-emerald-950/30 p-8 text-center space-y-2">
            <CheckCircle2 className="h-8 w-8 text-emerald-400 mx-auto" />
            <h3 className="font-display text-lg font-bold text-white">
              Vitória Impecável — Zero Erros!
            </h3>
            <p className="text-sm text-slate-300">
              Você derrotou todos os desafios desta sessão sem sofrer nenhum contra-ataque.
            </p>
          </div>
        ) : (
          <div className="space-y-6">
            {displayedAnswers.map((record, idx) => {
              const question = QUESTION_BY_ID[record.questionId];
              if (!question) return null;

              const catInfo = CATEGORY_MAP[question.category];
              const correctOpts = question.options.filter((o) => o.isCorrect);
              const wrongChosen = question.options.filter(
                (o) => record.selectedOptionIds.includes(o.id) && !o.isCorrect
              );
              const mnemonic = getVisualMnemonicForQuestion(question);

              return (
                <article
                  key={record.questionId}
                  className="rounded-2xl border border-slate-800 bg-slate-900 p-6 space-y-5"
                >
                  <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
                    <span className="text-sky-400 font-bold">
                      Desafio {idx + 1} · {catInfo.islandName} (Seção {catInfo.examSectionNumber} ·{' '}
                      {catInfo.examSectionWeightPercent}% da Prova)
                    </span>
                    <span
                      className={`inline-flex items-center gap-1 font-bold ${
                        record.isCorrect ? 'text-emerald-400' : 'text-rose-400'
                      }`}
                    >
                      {record.isCorrect ? (
                        <>
                          <CheckCircle2 className="h-4 w-4" />
                          Golpe Certeiro (+{record.pointsEarned} XP)
                        </>
                      ) : (
                        <>
                          <XCircle className="h-4 w-4" />
                          Contra-Ataque Sofrido
                        </>
                      )}
                    </span>
                  </div>

                  <h3 className="font-display text-base sm:text-lg font-semibold text-white leading-snug">
                    {question.prompt}
                  </h3>

                  <VisualMemoryAnchor
                    mnemonic={mnemonic}
                    isSuccess={record.isCorrect}
                  />

                  {!record.isCorrect && wrongChosen.length > 0 && (
                    <div className="rounded-xl border border-rose-500/40 bg-rose-950/35 p-4 space-y-2">
                      <p className="text-xs font-bold uppercase tracking-wider text-rose-300">
                        Sua escolha e por que falhou:
                      </p>
                      {wrongChosen.map((w) => (
                        <div key={w.id} className="space-y-1">
                          <p className="text-sm font-bold text-white">“{w.text}”</p>
                          <p className="text-sm text-rose-100/90 leading-relaxed">
                            {w.wrongReason}
                          </p>
                        </div>
                      ))}
                    </div>
                  )}

                  <div className="rounded-xl border border-emerald-500/40 bg-emerald-950/30 p-4 space-y-2">
                    <p className="text-xs font-bold uppercase tracking-wider text-emerald-300">
                      {correctOpts.length > 1
                        ? 'Alternativas Corretas (Ponto Fraco)'
                        : 'Alternativa Correta (Ponto Fraco)'}
                    </p>
                    <ul className="space-y-1">
                      {correctOpts.map((c) => (
                        <li key={c.id} className="text-sm font-bold text-white">
                          {c.text}
                        </li>
                      ))}
                    </ul>
                    <p className="text-sm text-slate-200 leading-relaxed pt-2 border-t border-emerald-500/20">
                      {question.pedagogicalExplanation}
                    </p>
                  </div>
                </article>
              );
            })}
          </div>
        )}
      </section>
    </main>
  );
}
