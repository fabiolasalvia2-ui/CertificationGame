import { ChangeEvent, useEffect, useState } from 'react';
import {
  Award,
  CheckCircle2,
  ExternalLink,
  FileBadge,
  FileText,
  Flame,
  RefreshCw,
  Shield,
  Sparkles,
  Trophy,
  Upload,
  Users,
  X,
} from 'lucide-react';
import {
  DailyRaidEntry,
  OfficialCertificateAttachment,
  PlayerProfile,
  TeamMemberRecord,
} from '../types/quiz';
import {
  fetchDailyRaidBoard,
  fetchMemberCertificateData,
  fetchTeamLeaderboard,
  formatPlayerTitle,
  sanitizeExternalUrl,
  syncProfileToTeamServer,
  uploadOfficialCertificateToServer,
} from '../utils/storage';
import { getTodayDateKey } from '../utils/warRoomEngine';
import { getCommanderAvatarOption } from './BossIllustration';

interface TeamDashboardModalProps {
  isOpen: boolean;
  playerProfile: PlayerProfile;
  onUpdateCertificate: (cert: OfficialCertificateAttachment) => void;
  onOpenProfileModal: () => void;
  onStartDailyRaid?: () => void;
  onClose: () => void;
}

export function TeamDashboardModal({
  isOpen,
  playerProfile,
  onUpdateCertificate,
  onOpenProfileModal,
  onStartDailyRaid,
  onClose,
}: TeamDashboardModalProps) {
  const [members, setMembers] = useState<TeamMemberRecord[]>([]);
  const [dailyEntries, setDailyEntries] = useState<DailyRaidEntry[]>([]);
  const [loading, setLoading] = useState<boolean>(false);
  const [credentialUrl, setCredentialUrl] = useState<string>(
    playerProfile.officialCertificate?.credentialUrl || ''
  );
  const [examPassDate, setExamPassDate] = useState<string>(
    playerProfile.officialCertificate?.examPassDate ||
      new Date().toISOString().slice(0, 10)
  );
  const [uploadStatus, setUploadStatus] = useState<string | null>(null);
  const [uploadError, setUploadError] = useState<string | null>(null);
  const [viewingCertMember, setViewingCertMember] = useState<TeamMemberRecord | null>(null);
  const [loadedCertData, setLoadedCertData] = useState<OfficialCertificateAttachment | null>(null);
  const [loadingCert, setLoadingCert] = useState(false);

  const todayKey = getTodayDateKey();

  const loadBoard = async () => {
    setLoading(true);
    try {
      const [dailyList, teamList] = await Promise.all([
        fetchDailyRaidBoard(todayKey),
        playerProfile.playerName.trim()
          ? syncProfileToTeamServer(playerProfile).then((s) => s ?? fetchTeamLeaderboard())
          : fetchTeamLeaderboard(),
      ]);
      setDailyEntries(dailyList);
      setMembers(teamList);
    } finally {
      setLoading(false);
    }
  };

  // Only fetch when modal opens (fixes redundant POST sync bug)
  useEffect(() => {
    if (!isOpen) return;
    setCredentialUrl(playerProfile.officialCertificate?.credentialUrl || '');
    setUploadStatus(null);
    setUploadError(null);
    setViewingCertMember(null);
    setLoadedCertData(null);
    loadBoard();

    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [isOpen]);

  if (!isOpen) return null;

  const handleInspectCertificate = async (member: TeamMemberRecord) => {
    setViewingCertMember(member);
    setLoadedCertData(member.officialCertificate ?? null);
    if (member.officialCertificate?.hasFile && !member.officialCertificate.fileDataUrl) {
      setLoadingCert(true);
      const full = await fetchMemberCertificateData(member.playerId);
      setLoadingCert(false);
      if (full) setLoadedCertData(full);
    }
  };

  const handleFileChange = (e: ChangeEvent<HTMLInputElement>) => {
    setUploadError(null);
    setUploadStatus(null);
    const file = e.target.files?.[0];
    if (!file) return;

    if (file.size > 10 * 1024 * 1024) {
      setUploadError('O arquivo deve ter no máximo 10 MB (PDF, PNG ou JPG).');
      return;
    }

    const safeUrl = credentialUrl.trim() ? sanitizeExternalUrl(credentialUrl) : undefined;
    if (credentialUrl.trim() && !safeUrl) {
      setUploadError('O link da credencial deve começar com https:// ou http://.');
      return;
    }

    const reader = new FileReader();
    reader.onload = async () => {
      const dataUrl = typeof reader.result === 'string' ? reader.result : '';
      if (!dataUrl) {
        setUploadError('Não foi possível ler o arquivo selecionado.');
        return;
      }

      const cert: OfficialCertificateAttachment = {
        fileName: file.name,
        mimeType: file.type || 'application/octet-stream',
        fileDataUrl: dataUrl,
        hasFile: true,
        credentialUrl: safeUrl,
        examPassDate: examPassDate || undefined,
        uploadedAt: Date.now(),
      };

      const updatedList = await uploadOfficialCertificateToServer(playerProfile.playerId, cert);
      if (!updatedList) {
        setUploadError('Erro ao enviar o certificado para o servidor. Tente novamente.');
        return;
      }

      // Save only lightweight metadata in localStorage (avoids 5 MB quota crash)
      onUpdateCertificate({
        fileName: cert.fileName,
        mimeType: cert.mimeType,
        hasFile: true,
        credentialUrl: safeUrl,
        examPassDate: cert.examPassDate,
        uploadedAt: cert.uploadedAt,
      });
      setMembers(updatedList);
      setUploadStatus(
        'Certificado Oficial Google Cloud anexado e publicado no Painel da Equipe!'
      );
    };
    reader.readAsDataURL(file);
  };

  const handleSaveCredentialLinkOnly = async () => {
    setUploadError(null);
    setUploadStatus(null);
    const safeUrl = sanitizeExternalUrl(credentialUrl);
    if (!playerProfile.officialCertificate && !safeUrl) {
      setUploadError(
        'Selecione um arquivo (PDF/Imagem) ou informe um link válido começando com https://.'
      );
      return;
    }

    const cert: OfficialCertificateAttachment = {
      fileName:
        playerProfile.officialCertificate?.fileName || 'Credencial Oficial Google Cloud',
      mimeType: playerProfile.officialCertificate?.mimeType || 'text/uri-list',
      hasFile: playerProfile.officialCertificate?.hasFile ?? false,
      credentialUrl: safeUrl,
      examPassDate: examPassDate || undefined,
      uploadedAt: Date.now(),
    };

    const updatedList = await uploadOfficialCertificateToServer(playerProfile.playerId, cert);
    if (!updatedList) {
      setUploadError('Erro ao salvar a credencial no servidor.');
      return;
    }
    onUpdateCertificate(cert);
    setMembers(updatedList);
    setUploadStatus('Credencial oficial atualizada no Painel da Equipe!');
  };

  const totalMembers = members.length;
  const totalMestresGail = members.filter((m) => m.isMestreGail).length;
  const totalOfficialCerts = members.filter((m) => m.hasOfficialCertificate).length;
  const topScore =
    members.length > 0
      ? Math.max(...members.map((m) => m.highestWeightedScore))
      : playerProfile.highestWeightedScore;

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/85 p-4 backdrop-blur-md overflow-y-auto"
      role="dialog"
      aria-modal="true"
      aria-label="Painel Geral da Equipe e Certificados Oficiais"
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div className="relative my-auto w-full max-w-5xl rounded-3xl border border-amber-400/50 bg-slate-900 text-white shadow-2xl overflow-hidden max-h-[92vh] flex flex-col">
        {/* Header */}
        <div className="flex flex-wrap items-center justify-between gap-4 border-b border-slate-800 bg-slate-950 px-6 py-4">
          <div className="flex items-center gap-3">
            <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-amber-400 text-slate-950 shadow">
              <Users className="h-6 w-6" />
            </div>
            <div>
              <p className="text-xs font-extrabold uppercase tracking-wider text-amber-400">
                HALL DA FAMA DA EQUIPE · DAILY RAID & CERTIFICADOS
              </p>
              <h2 className="font-display text-xl sm:text-2xl font-extrabold text-white">
                Painel Geral da Equipe (Playtest)
              </h2>
            </div>
          </div>

          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={loadBoard}
              className="inline-flex items-center gap-1.5 rounded-xl border border-slate-700 bg-slate-800 px-3 py-2 text-xs font-bold text-slate-200 hover:bg-slate-700 cursor-pointer"
            >
              <RefreshCw className={`h-3.5 w-3.5 ${loading ? 'animate-spin' : ''}`} />
              Atualizar
            </button>
            <button
              type="button"
              onClick={onClose}
              className="rounded-xl border border-slate-700 bg-slate-800 p-2 text-slate-300 hover:bg-slate-700 hover:text-white cursor-pointer"
              aria-label="Fechar Painel Geral"
            >
              <X className="h-5 w-5" />
            </button>
          </div>
        </div>

        {/* Body */}
        <div className="overflow-y-auto p-6 space-y-6">
          {/* Team KPIs */}
          <div className="grid gap-3.5 sm:grid-cols-2 lg:grid-cols-4">
            <div className="rounded-2xl border border-slate-800 bg-slate-950 p-4">
              <div className="flex items-center gap-1.5 text-xs text-slate-400">
                <Users className="h-4 w-4 text-sky-400" />
                <span>Líderes na Equipe</span>
              </div>
              <p className="mt-1 font-mono text-2xl font-black text-white tabular-nums">
                {totalMembers}
              </p>
            </div>

            <div className="rounded-2xl border border-amber-400/35 bg-slate-950 p-4">
              <div className="flex items-center gap-1.5 text-xs text-amber-300">
                <Trophy className="h-4 w-4 text-amber-400" />
                <span>Graduados Mestre GAIL</span>
              </div>
              <p className="mt-1 font-mono text-2xl font-black text-amber-400 tabular-nums">
                {totalMestresGail}
              </p>
            </div>

            <div className="rounded-2xl border border-emerald-400/35 bg-slate-950 p-4">
              <div className="flex items-center gap-1.5 text-xs text-emerald-300">
                <FileBadge className="h-4 w-4 text-emerald-400" />
                <span>Certificados Oficiais</span>
              </div>
              <p className="mt-1 font-mono text-2xl font-black text-emerald-400 tabular-nums">
                {totalOfficialCerts}
              </p>
            </div>

            <div className="rounded-2xl border border-slate-800 bg-slate-950 p-4">
              <div className="flex items-center gap-1.5 text-xs text-slate-400">
                <Award className="h-4 w-4 text-sky-400" />
                <span>Maior Nota Simulador</span>
              </div>
              <p className="mt-1 font-mono text-2xl font-black text-sky-400 tabular-nums">
                {topScore}/1000
              </p>
            </div>
          </div>

          {/* Daily Raid Leaderboard for Today */}
          <div className="rounded-2xl border border-sky-400/40 bg-slate-950/90 p-5 space-y-3">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div>
                <p className="inline-flex items-center gap-1.5 text-xs font-extrabold uppercase tracking-wider text-sky-300">
                  <Flame className="h-4 w-4 text-amber-400" />
                  CRISE DO DIA (DAILY RAID · {todayKey})
                </p>
                <p className="text-xs text-slate-400 mt-0.5">
                  Os mesmos 5 incidentes de hoje para toda a equipe comparar desempenho!
                </p>
              </div>
              {onStartDailyRaid && (
                <button
                  type="button"
                  onClick={() => {
                    onClose();
                    onStartDailyRaid();
                  }}
                  className="rounded-xl bg-sky-400 px-4 py-2 text-xs font-extrabold text-slate-950 hover:bg-sky-300 cursor-pointer"
                >
                  Jogar Crise de Hoje (5 Questões)
                </button>
              )}
            </div>

            {dailyEntries.length === 0 ? (
              <p className="rounded-xl border border-slate-800 bg-slate-900/70 p-4 text-xs text-slate-400 text-center">
                Ninguém completou a Crise do Dia ainda — seja o primeiro a marcar tempo no placar de hoje!
              </p>
            ) : (
              <div className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
                {dailyEntries.map((entry, idx) => (
                  <div
                    key={entry.playerId}
                    className="flex items-center justify-between rounded-xl border border-slate-800 bg-slate-900 px-3.5 py-2.5 text-xs"
                  >
                    <div className="flex items-center gap-2.5 min-w-0">
                      <span className="font-mono font-black text-amber-400">#{idx + 1}</span>
                      <img
                        src={getCommanderAvatarOption(entry.avatarId).imagePath}
                        alt={entry.playerName}
                        className="h-7 w-7 rounded-lg object-cover shrink-0"
                      />
                      <div className="min-w-0">
                        <p className="font-bold text-white truncate">{entry.playerName}</p>
                        <p className="font-mono text-[10px] text-slate-400">
                          War Room {entry.warRoomAvg}% · {entry.totalTimeSec}s
                        </p>
                      </div>
                    </div>
                    <div className="text-right font-mono shrink-0">
                      <p className="font-black text-emerald-400">
                        {entry.correctCount}/{entry.totalCount}
                      </p>
                      <p className="text-[10px] text-amber-300">{entry.score} XP</p>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>

          {/* Official Google Cloud Certificate Upload Box */}
          <div className="rounded-2xl border border-emerald-400/45 bg-gradient-to-br from-emerald-950/30 via-slate-950 to-slate-950 p-5 space-y-4">
            <div className="flex flex-wrap items-start justify-between gap-3">
              <div className="space-y-1 max-w-2xl">
                <div className="inline-flex items-center gap-1.5 text-xs font-extrabold uppercase tracking-wider text-emerald-300">
                  <FileBadge className="h-4 w-4" />
                  <span>CERTIFICADO OFICIAL GOOGLE CLOUD (PÓS-PROVA OFICIAL)</span>
                </div>
                <h3 className="font-display text-lg font-extrabold text-white">
                  Passou na prova oficial? Publique seu Certificado aqui!
                </h3>
                <p className="text-xs text-slate-300 leading-relaxed">
                  Perfil atual:{' '}
                  <strong className="text-amber-300">
                    {formatPlayerTitle(playerProfile.playerName, playerProfile.isMestreGail)}
                  </strong>
                  . Arquivos são salvos separadamente no servidor sem pesar no navegador.
                </p>
              </div>
              {playerProfile.officialCertificate && (
                <span className="inline-flex items-center gap-1.5 rounded-xl bg-emerald-400 px-3 py-1.5 text-xs font-black text-slate-950">
                  <CheckCircle2 className="h-4 w-4" />
                  ANEXADO
                </span>
              )}
            </div>

            {!playerProfile.playerName.trim() ? (
              <div className="rounded-xl border border-amber-400/40 bg-amber-950/30 p-4 flex flex-wrap items-center justify-between gap-3">
                <p className="text-xs text-amber-200">
                  Registre seu nome de Comandante antes de publicar seu certificado.
                </p>
                <button
                  type="button"
                  onClick={onOpenProfileModal}
                  className="rounded-xl bg-amber-400 px-4 py-2 text-xs font-extrabold text-slate-950 hover:bg-amber-300 cursor-pointer"
                >
                  Registrar Nome
                </button>
              </div>
            ) : (
              <div className="grid gap-3 md:grid-cols-12 items-end">
                <div className="md:col-span-5 space-y-1">
                  <label className="block text-xs font-bold text-slate-300">
                    Arquivo (PDF, PNG ou JPG até 10 MB)
                  </label>
                  <label className="flex items-center justify-center gap-2 rounded-xl border-2 border-dashed border-emerald-400/50 bg-slate-900/90 px-3.5 py-2.5 text-xs font-extrabold text-emerald-300 hover:bg-emerald-950/40 transition-colors cursor-pointer">
                    <Upload className="h-4 w-4 shrink-0" />
                    <span className="truncate">
                      {playerProfile.officialCertificate?.fileName
                        ? `Substituir: ${playerProfile.officialCertificate.fileName}`
                        : 'Selecionar Certificado...'}
                    </span>
                    <input
                      type="file"
                      accept=".pdf,image/png,image/jpeg,image/webp"
                      onChange={handleFileChange}
                      className="hidden"
                    />
                  </label>
                </div>

                <div className="md:col-span-4 space-y-1">
                  <label className="block text-xs font-bold text-slate-300">
                    Link Oficial (Accredible / Credly)
                  </label>
                  <input
                    type="url"
                    value={credentialUrl}
                    onChange={(e) => setCredentialUrl(e.target.value)}
                    placeholder="https://www.credential.net/..."
                    className="w-full rounded-xl border border-slate-700 bg-slate-900 px-3 py-2.5 text-xs text-white placeholder:text-slate-500 focus:border-emerald-400 focus:outline-none"
                  />
                </div>

                <div className="md:col-span-3 flex items-center gap-2">
                  <div className="flex-1 space-y-1">
                    <label className="block text-xs font-bold text-slate-300">Data</label>
                    <input
                      type="date"
                      value={examPassDate}
                      onChange={(e) => setExamPassDate(e.target.value)}
                      className="w-full rounded-xl border border-slate-700 bg-slate-900 px-2.5 py-2 text-xs text-white focus:border-emerald-400 focus:outline-none"
                    />
                  </div>
                  <button
                    type="button"
                    onClick={handleSaveCredentialLinkOnly}
                    className="mt-5 rounded-xl bg-emerald-400 px-3.5 py-2.5 text-xs font-extrabold text-slate-950 hover:bg-emerald-300 shrink-0 cursor-pointer"
                  >
                    Salvar
                  </button>
                </div>
              </div>
            )}

            {uploadStatus && (
              <p className="text-xs font-bold text-emerald-300 bg-emerald-950/60 border border-emerald-500/40 rounded-xl px-4 py-2">
                ✓ {uploadStatus}
              </p>
            )}
            {uploadError && (
              <p className="text-xs font-bold text-rose-300 bg-rose-950/60 border border-rose-500/40 rounded-xl px-4 py-2">
                {uploadError}
              </p>
            )}
          </div>

          {/* Team Leaderboard Table */}
          <div className="space-y-3">
            <h3 className="font-display text-lg font-extrabold text-white">
              Ranking Geral da Equipe
            </h3>

            {members.length === 0 ? (
              <div className="rounded-2xl border border-slate-800 bg-slate-950 p-8 text-center space-y-2">
                <Sparkles className="h-8 w-8 text-amber-400 mx-auto" />
                <p className="font-display text-base font-bold text-white">
                  Nenhum Comandante listado ainda
                </p>
              </div>
            ) : (
              <div className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-950">
                <table className="w-full text-left border-collapse">
                  <thead>
                    <tr className="border-b border-slate-800 text-[11px] font-mono uppercase tracking-wider text-slate-400 bg-slate-900/70">
                      <th className="py-3 px-4">#</th>
                      <th className="py-3 px-4">Título & Nome</th>
                      <th className="py-3 px-4">Área</th>
                      <th className="py-3 px-4">Status</th>
                      <th className="py-3 px-4">Nota GAIL</th>
                      <th className="py-3 px-4">Progresso</th>
                      <th className="py-3 px-4">Certificado Oficial</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/80 text-xs sm:text-sm">
                    {members.map((member, index) => {
                      const isMe = member.playerId === playerProfile.playerId;
                      const safeCredUrl = sanitizeExternalUrl(
                        member.officialCertificate?.credentialUrl
                      );
                      return (
                        <tr
                          key={member.playerId}
                          className={isMe ? 'bg-amber-400/10' : 'hover:bg-slate-900/50'}
                        >
                          <td className="py-3 px-4 font-mono font-black text-amber-400">
                            #{index + 1}
                          </td>
                          <td className="py-3 px-4">
                            <div className="flex items-center gap-2.5">
                              <img
                                src={getCommanderAvatarOption(member.avatarId).imagePath}
                                alt={getCommanderAvatarOption(member.avatarId).name}
                                className="h-9 w-9 rounded-xl object-cover border shrink-0"
                                style={{
                                  borderColor: getCommanderAvatarOption(member.avatarId).accentHex,
                                }}
                              />
                              <div>
                                <div className="flex items-center gap-1.5">
                                  <span className="font-display font-extrabold text-white">
                                    {member.rankTitle}
                                  </span>
                                  {isMe && (
                                    <span className="rounded bg-amber-400 px-1.5 py-0.5 text-[10px] font-black text-slate-950">
                                      VOCÊ
                                    </span>
                                  )}
                                </div>
                                <p className="text-[11px] text-slate-400">
                                  {getCommanderAvatarOption(member.avatarId).name}
                                  {member.dailyStreak ? ` · 🔥 ${member.dailyStreak}d` : ''}
                                </p>
                              </div>
                            </div>
                          </td>
                          <td className="py-3 px-4 text-xs text-slate-300">
                            {member.teamRole || 'Equipe Google Cloud'}
                          </td>
                          <td className="py-3 px-4">
                            {member.isMestreGail ? (
                              <span className="inline-flex items-center gap-1 rounded-lg bg-amber-400/20 border border-amber-400/40 px-2.5 py-1 text-xs font-extrabold text-amber-300">
                                <Trophy className="h-3.5 w-3.5" />
                                Mestre GAIL
                              </span>
                            ) : (
                              <span className="inline-flex items-center gap-1 rounded-lg bg-sky-500/15 border border-sky-400/35 px-2.5 py-1 text-xs font-bold text-sky-300">
                                <Shield className="h-3.5 w-3.5" />
                                Em Missão
                              </span>
                            )}
                          </td>
                          <td className="py-3 px-4 font-mono font-extrabold tabular-nums">
                            <span
                              className={
                                member.highestWeightedScore >= 700
                                  ? 'text-emerald-400'
                                  : 'text-amber-300'
                              }
                            >
                              {member.highestWeightedScore}/1000
                            </span>
                          </td>
                          <td className="py-3 px-4 font-mono text-xs text-slate-300 tabular-nums">
                            {member.conqueredIslandsCount}/7 ilhas ·{' '}
                            <strong className="text-amber-400">
                              {member.bestXpScore.toLocaleString('pt-BR')} XP
                            </strong>
                          </td>
                          <td className="py-3 px-4">
                            {member.hasOfficialCertificate && member.officialCertificate ? (
                              <div className="flex flex-wrap items-center gap-2">
                                <button
                                  type="button"
                                  onClick={() => handleInspectCertificate(member)}
                                  className="inline-flex items-center gap-1 rounded-xl bg-emerald-400 px-3 py-1.5 text-xs font-black text-slate-950 hover:bg-emerald-300 cursor-pointer"
                                >
                                  <FileBadge className="h-3.5 w-3.5" />
                                  Ver
                                </button>
                                {safeCredUrl && (
                                  <a
                                    href={safeCredUrl}
                                    target="_blank"
                                    rel="noopener noreferrer"
                                    className="inline-flex items-center gap-1 text-xs font-bold text-sky-300 hover:underline"
                                  >
                                    Credencial
                                    <ExternalLink className="h-3 w-3" />
                                  </a>
                                )}
                              </div>
                            ) : (
                              <span className="text-xs text-slate-500 font-mono">Pendente</span>
                            )}
                          </td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>
            )}
          </div>

          {/* On-demand Certificate Viewer */}
          {viewingCertMember && (
            <div className="rounded-2xl border border-emerald-400/60 bg-slate-950 p-5 space-y-4">
              <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-3">
                <div>
                  <p className="text-xs font-extrabold uppercase tracking-wider text-emerald-400">
                    CERTIFICADO OFICIAL VERIFICADO
                  </p>
                  <h4 className="font-display text-lg font-extrabold text-white">
                    {viewingCertMember.rankTitle} · {loadedCertData?.fileName}
                  </h4>
                </div>
                <div className="flex items-center gap-2">
                  {loadedCertData?.fileDataUrl?.startsWith('data:') && (
                    <a
                      href={loadedCertData.fileDataUrl}
                      download={loadedCertData.fileName}
                      className="inline-flex items-center gap-1.5 rounded-xl bg-emerald-400 px-3 py-2 text-xs font-extrabold text-slate-950 hover:bg-emerald-300"
                    >
                      <FileText className="h-3.5 w-3.5" />
                      Baixar
                    </a>
                  )}
                  <button
                    type="button"
                    onClick={() => {
                      setViewingCertMember(null);
                      setLoadedCertData(null);
                    }}
                    className="rounded-xl border border-slate-700 bg-slate-800 px-3 py-2 text-xs font-bold text-slate-200 hover:bg-slate-700 cursor-pointer"
                  >
                    Fechar
                  </button>
                </div>
              </div>

              {loadingCert ? (
                <p className="text-xs text-slate-400 text-center py-6">
                  Carregando arquivo do certificado...
                </p>
              ) : loadedCertData?.fileDataUrl?.startsWith('data:image/') ? (
                <div className="flex justify-center bg-slate-900 rounded-xl p-4">
                  <img
                    src={loadedCertData.fileDataUrl}
                    alt={`Certificado de ${viewingCertMember.playerName}`}
                    className="max-h-[420px] w-auto rounded-lg border border-slate-700"
                  />
                </div>
              ) : loadedCertData?.fileDataUrl?.startsWith('data:application/pdf') ? (
                <iframe
                  src={loadedCertData.fileDataUrl}
                  title={`Certificado PDF de ${viewingCertMember.playerName}`}
                  className="w-full h-[420px] rounded-xl border border-slate-800 bg-white"
                />
              ) : (
                <div className="rounded-xl bg-slate-900 p-4 text-center space-y-2">
                  <p className="text-xs text-slate-300">Credencial externa registrada:</p>
                  {sanitizeExternalUrl(loadedCertData?.credentialUrl) && (
                    <a
                      href={sanitizeExternalUrl(loadedCertData?.credentialUrl)}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1.5 text-sm font-extrabold text-emerald-400 hover:underline"
                    >
                      Abrir Credencial Oficial
                      <ExternalLink className="h-4 w-4" />
                    </a>
                  )}
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
