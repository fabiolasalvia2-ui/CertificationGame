import { ChangeEvent, useEffect, useState } from 'react';
import {
  Award,
  CheckCircle2,
  ExternalLink,
  FileBadge,
  FileText,
  RefreshCw,
  Shield,
  Sparkles,
  Trophy,
  Upload,
  Users,
  X,
} from 'lucide-react';
import {
  OfficialCertificateAttachment,
  PlayerProfile,
  TeamMemberRecord,
} from '../types/quiz';
import {
  fetchTeamLeaderboard,
  formatPlayerTitle,
  syncProfileToTeamServer,
  uploadOfficialCertificateToServer,
} from '../utils/storage';
import { getCommanderAvatarOption } from './BossIllustration';

interface TeamDashboardModalProps {
  isOpen: boolean;
  playerProfile: PlayerProfile;
  onUpdateCertificate: (cert: OfficialCertificateAttachment) => void;
  onOpenProfileModal: () => void;
  onClose: () => void;
}

export function TeamDashboardModal({
  isOpen,
  playerProfile,
  onUpdateCertificate,
  onOpenProfileModal,
  onClose,
}: TeamDashboardModalProps) {
  const [members, setMembers] = useState<TeamMemberRecord[]>([]);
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
  const [viewingCertMember, setViewingCertMember] =
    useState<TeamMemberRecord | null>(null);

  const loadBoard = async () => {
    setLoading(true);
    if (playerProfile.playerName.trim()) {
      const synced = await syncProfileToTeamServer(playerProfile);
      if (synced) {
        setMembers(synced);
        setLoading(false);
        return;
      }
    }
    const list = await fetchTeamLeaderboard();
    setMembers(list);
    setLoading(false);
  };

  useEffect(() => {
    if (isOpen) {
      setCredentialUrl(playerProfile.officialCertificate?.credentialUrl || '');
      loadBoard();
    }
  }, [isOpen, playerProfile]);

  if (!isOpen) return null;

  const handleFileChange = (e: ChangeEvent<HTMLInputElement>) => {
    setUploadError(null);
    setUploadStatus(null);
    const file = e.target.files?.[0];
    if (!file) return;

    if (file.size > 10 * 1024 * 1024) {
      setUploadError('O arquivo deve ter no máximo 10 MB (PDF, PNG ou JPG).');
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
        credentialUrl: credentialUrl.trim() || undefined,
        examPassDate: examPassDate || undefined,
        uploadedAt: Date.now(),
      };

      onUpdateCertificate(cert);
      const updatedList = await uploadOfficialCertificateToServer(
        playerProfile.playerId,
        cert
      );
      if (updatedList) {
        setMembers(updatedList);
      }
      setUploadStatus(
        'Certificado Oficial Google Cloud anexado e publicado no Painel Geral da Equipe!'
      );
    };
    reader.readAsDataURL(file);
  };

  const handleSaveCredentialLinkOnly = async () => {
    if (!playerProfile.officialCertificate && !credentialUrl.trim()) {
      setUploadError(
        'Selecione o arquivo (PDF/Imagem) do certificado oficial ou informe o link oficial da credencial.'
      );
      return;
    }

    const cert: OfficialCertificateAttachment = {
      fileName:
        playerProfile.officialCertificate?.fileName || 'Credencial Oficial Google Cloud',
      mimeType: playerProfile.officialCertificate?.mimeType || 'text/uri-list',
      fileDataUrl:
        playerProfile.officialCertificate?.fileDataUrl || credentialUrl.trim(),
      credentialUrl: credentialUrl.trim() || undefined,
      examPassDate: examPassDate || undefined,
      uploadedAt: Date.now(),
    };

    onUpdateCertificate(cert);
    const updatedList = await uploadOfficialCertificateToServer(
      playerProfile.playerId,
      cert
    );
    if (updatedList) {
      setMembers(updatedList);
    }
    setUploadError(null);
    setUploadStatus('Credencial oficial atualizada no Painel Geral da Equipe!');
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
    >
      <div className="relative my-auto w-full max-w-5xl rounded-3xl border-2 border-amber-400/60 bg-slate-900 text-white shadow-2xl overflow-hidden max-h-[92vh] flex flex-col">
        {/* Top Modal Header */}
        <div className="flex flex-wrap items-center justify-between gap-4 border-b border-slate-800 bg-slate-950 px-6 py-4">
          <div className="flex items-center gap-3">
            <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-amber-400 text-slate-950 shadow">
              <Users className="h-6 w-6" />
            </div>
            <div>
              <p className="text-xs font-extrabold uppercase tracking-wider text-amber-400">
                HALL DA FAMA COMPARTILHADO · GOOGLE CLOUD
              </p>
              <h2 className="font-display text-xl sm:text-2xl font-extrabold text-white">
                Painel Geral da Equipe & Certificados Oficiais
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
              Atualizar Painel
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

        {/* Scrollable Content */}
        <div className="overflow-y-auto p-6 space-y-6">
          {/* Team Summary KPIs */}
          <div className="grid gap-3.5 sm:grid-cols-2 lg:grid-cols-4">
            <div className="rounded-2xl border border-slate-800 bg-slate-950 p-4">
              <div className="flex items-center gap-1.5 text-xs text-slate-400">
                <Users className="h-4 w-4 text-sky-400" />
                <span>Comandantes na Equipe</span>
              </div>
              <p className="mt-1 font-mono text-2xl font-black text-white tabular-nums">
                {totalMembers}
              </p>
              <p className="text-[11px] text-slate-400 mt-0.5">
                Participantes registrados no servidor
              </p>
            </div>

            <div className="rounded-2xl border border-amber-400/40 bg-slate-950 p-4">
              <div className="flex items-center gap-1.5 text-xs text-amber-300">
                <Trophy className="h-4 w-4 text-amber-400" />
                <span>Graduados Mestre GAIL</span>
              </div>
              <p className="mt-1 font-mono text-2xl font-black text-amber-400 tabular-nums">
                {totalMestresGail}
              </p>
              <p className="text-[11px] text-slate-400 mt-0.5">
                Concluíram o jogo com título Mestre GAIL
              </p>
            </div>

            <div className="rounded-2xl border border-emerald-400/40 bg-slate-950 p-4">
              <div className="flex items-center gap-1.5 text-xs text-emerald-300">
                <FileBadge className="h-4 w-4 text-emerald-400" />
                <span>Certificados Oficiais Google</span>
              </div>
              <p className="mt-1 font-mono text-2xl font-black text-emerald-400 tabular-nums">
                {totalOfficialCerts}
              </p>
              <p className="text-[11px] text-slate-400 mt-0.5">
                Aprovados na prova oficial Google Cloud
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
              <p className="text-[11px] text-slate-400 mt-0.5">
                Meta de referência oficial: 700 pts
              </p>
            </div>
          </div>

          {/* Official Google Cloud Certificate Upload Box (After passing the real official exam) */}
          <div className="rounded-2xl border-2 border-emerald-400/50 bg-gradient-to-br from-emerald-950/35 via-slate-950 to-slate-950 p-5 sm:p-6 space-y-4">
            <div className="flex flex-wrap items-start justify-between gap-4">
              <div className="space-y-1 max-w-2xl">
                <div className="inline-flex items-center gap-1.5 text-xs font-extrabold uppercase tracking-wider text-emerald-300">
                  <FileBadge className="h-4 w-4" />
                  <span>ENVIO DO CERTIFICADO OFICIAL GOOGLE CLOUD (PÓS-PROVA OFICIAL)</span>
                </div>
                <h3 className="font-display text-lg sm:text-xl font-extrabold text-white">
                  Passou na prova oficial do Google Cloud? Suba seu Certificado Oficial aqui!
                </h3>
                <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
                  Após concluir o jogo como{' '}
                  <strong className="text-amber-300">
                    {formatPlayerTitle(playerProfile.playerName, playerProfile.isMestreGail)}
                  </strong>{' '}
                  e realizar o exame oficial do Google Cloud (fora do jogo), anexe aqui o seu
                  certificado oficial (PDF, PNG ou JPG) ou link da credencial para registrar sua
                  conquista junto à equipe.
                </p>
              </div>

              {playerProfile.officialCertificate && (
                <span className="inline-flex items-center gap-1.5 rounded-xl bg-emerald-400 px-3.5 py-1.5 text-xs font-black text-slate-950 shadow">
                  <CheckCircle2 className="h-4 w-4" />
                  CERTIFICADO OFICIAL ANEXADO
                </span>
              )}
            </div>

            {!playerProfile.playerName.trim() ? (
              <div className="rounded-xl border border-amber-400/50 bg-amber-950/30 p-4 flex flex-wrap items-center justify-between gap-3">
                <p className="text-xs sm:text-sm text-amber-200">
                  Antes de subir seu certificado oficial, registre seu nome de Comandante para
                  identificar seu perfil no painel da equipe.
                </p>
                <button
                  type="button"
                  onClick={onOpenProfileModal}
                  className="rounded-xl bg-amber-400 px-4 py-2 text-xs font-extrabold text-slate-950 hover:bg-amber-300 cursor-pointer"
                >
                  Registrar Nome de Comandante
                </button>
              </div>
            ) : (
              <div className="grid gap-4 md:grid-cols-12 items-end">
                <div className="md:col-span-5 space-y-1.5">
                  <label className="block text-xs font-bold text-slate-300">
                    Arquivo do Certificado Oficial (PDF, PNG ou JPG)
                  </label>
                  <label className="flex items-center justify-center gap-2 rounded-xl border-2 border-dashed border-emerald-400/50 bg-slate-900/90 px-4 py-2.5 text-xs font-extrabold text-emerald-300 hover:bg-emerald-950/40 transition-colors cursor-pointer">
                    <Upload className="h-4 w-4 shrink-0" />
                    <span className="truncate">
                      {playerProfile.officialCertificate?.fileName
                        ? `Substituir: ${playerProfile.officialCertificate.fileName}`
                        : 'Selecionar Certificado Oficial...'}
                    </span>
                    <input
                      type="file"
                      accept=".pdf,image/png,image/jpeg,image/webp"
                      onChange={handleFileChange}
                      className="hidden"
                    />
                  </label>
                </div>

                <div className="md:col-span-4 space-y-1.5">
                  <label className="block text-xs font-bold text-slate-300">
                    Link Oficial da Credencial (Accredible / Credly - Opcional)
                  </label>
                  <input
                    type="url"
                    value={credentialUrl}
                    onChange={(e) => setCredentialUrl(e.target.value)}
                    placeholder="https://www.credential.net/..."
                    className="w-full rounded-xl border border-slate-700 bg-slate-900 px-3.5 py-2.5 text-xs text-white placeholder:text-slate-500 focus:border-emerald-400 focus:outline-none"
                  />
                </div>

                <div className="md:col-span-3 flex items-center gap-2">
                  <div className="flex-1 space-y-1.5">
                    <label className="block text-xs font-bold text-slate-300">
                      Data da Prova Oficial
                    </label>
                    <input
                      type="date"
                      value={examPassDate}
                      onChange={(e) => setExamPassDate(e.target.value)}
                      className="w-full rounded-xl border border-slate-700 bg-slate-900 px-3 py-2 text-xs text-white focus:border-emerald-400 focus:outline-none"
                    />
                  </div>

                  <button
                    type="button"
                    onClick={handleSaveCredentialLinkOnly}
                    className="mt-5 rounded-xl bg-emerald-400 px-4 py-2.5 text-xs font-extrabold text-slate-950 hover:bg-emerald-300 transition-colors shrink-0 cursor-pointer"
                  >
                    Salvar
                  </button>
                </div>
              </div>
            )}

            {uploadStatus && (
              <p className="text-xs font-bold text-emerald-300 bg-emerald-950/60 border border-emerald-500/40 rounded-xl px-4 py-2.5">
                ✓ {uploadStatus}
              </p>
            )}
            {uploadError && (
              <p className="text-xs font-bold text-rose-300 bg-rose-950/60 border border-rose-500/40 rounded-xl px-4 py-2.5">
                {uploadError}
              </p>
            )}
          </div>

          {/* Shared Team Leaderboard Table */}
          <div className="space-y-3">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h3 className="font-display text-lg font-extrabold text-white">
                Ranking e Status de Certificação da Equipe
              </h3>
              <span className="text-xs text-slate-400">
                Sincronizado automaticamente para todos que acessam o link da equipe
              </span>
            </div>

            {members.length === 0 ? (
              <div className="rounded-2xl border border-slate-800 bg-slate-950 p-8 text-center space-y-2">
                <Sparkles className="h-8 w-8 text-amber-400 mx-auto" />
                <p className="font-display text-base font-bold text-white">
                  Nenhum Comandante listado ainda
                </p>
                <p className="text-xs text-slate-400">
                  Assim que você ou sua equipe registrarem o nome de Comandante e iniciarem a
                  campanha, todos aparecerão aqui!
                </p>
              </div>
            ) : (
              <div className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-950">
                <table className="w-full text-left border-collapse">
                  <thead>
                    <tr className="border-b border-slate-800 text-[11px] font-mono uppercase tracking-wider text-slate-400 bg-slate-900/70">
                      <th className="py-3 px-4">#</th>
                      <th className="py-3 px-4">Título & Nome</th>
                      <th className="py-3 px-4">Equipe / Área</th>
                      <th className="py-3 px-4">Status no Jogo</th>
                      <th className="py-3 px-4">Nota Ponderada</th>
                      <th className="py-3 px-4">Ilhas & XP</th>
                      <th className="py-3 px-4">Certificado Oficial (Prova Google)</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/80 text-xs sm:text-sm">
                    {members.map((member, index) => {
                      const isMe = member.playerId === playerProfile.playerId;
                      return (
                        <tr
                          key={member.playerId}
                          className={`transition-colors ${
                            isMe ? 'bg-amber-400/10' : 'hover:bg-slate-900/50'
                          }`}
                        >
                          <td className="py-3.5 px-4 font-mono font-black text-amber-400">
                            #{index + 1}
                          </td>

                          <td className="py-3.5 px-4">
                            <div className="flex items-center gap-2.5">
                              <img
                                src={getCommanderAvatarOption(member.avatarId).imagePath}
                                alt={getCommanderAvatarOption(member.avatarId).name}
                                referrerPolicy="no-referrer"
                                className="h-9 w-9 rounded-xl object-cover border shrink-0"
                                style={{
                                  borderColor: getCommanderAvatarOption(member.avatarId)
                                    .accentHex,
                                }}
                              />
                              <div>
                                <div className="flex items-center gap-2">
                                  <span className="font-display font-extrabold text-white">
                                    {member.rankTitle}
                                  </span>
                                  {isMe && (
                                    <span className="rounded-md bg-amber-400 px-2 py-0.5 text-[10px] font-black text-slate-950">
                                      VOCÊ
                                    </span>
                                  )}
                                </div>
                                <p className="text-[11px] text-slate-400">
                                  {getCommanderAvatarOption(member.avatarId).name}
                                </p>
                              </div>
                            </div>
                          </td>

                          <td className="py-3.5 px-4 text-xs text-slate-300">
                            {member.teamRole || 'Equipe Google Cloud'}
                          </td>

                          <td className="py-3.5 px-4">
                            {member.isMestreGail ? (
                              <span className="inline-flex items-center gap-1 rounded-lg bg-amber-400/20 border border-amber-400/50 px-2.5 py-1 text-xs font-extrabold text-amber-300">
                                <Trophy className="h-3.5 w-3.5" />
                                Mestre GAIL
                              </span>
                            ) : (
                              <span className="inline-flex items-center gap-1 rounded-lg bg-sky-500/15 border border-sky-400/40 px-2.5 py-1 text-xs font-bold text-sky-300">
                                <Shield className="h-3.5 w-3.5" />
                                Comandante em Missão
                              </span>
                            )}
                          </td>

                          <td className="py-3.5 px-4 font-mono font-extrabold tabular-nums">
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

                          <td className="py-3.5 px-4 font-mono text-xs text-slate-300 tabular-nums">
                            {member.conqueredIslandsCount}/7 ilhas ·{' '}
                            <strong className="text-amber-400">
                              {member.bestXpScore.toLocaleString('pt-BR')} XP
                            </strong>
                          </td>

                          <td className="py-3.5 px-4">
                            {member.hasOfficialCertificate && member.officialCertificate ? (
                              <div className="flex flex-wrap items-center gap-2">
                                <button
                                  type="button"
                                  onClick={() => setViewingCertMember(member)}
                                  className="inline-flex items-center gap-1.5 rounded-xl bg-emerald-400 px-3 py-1.5 text-xs font-black text-slate-950 hover:bg-emerald-300 transition-colors cursor-pointer"
                                >
                                  <FileBadge className="h-3.5 w-3.5" />
                                  Ver Certificado Oficial
                                </button>
                                {member.officialCertificate.credentialUrl && (
                                  <a
                                    href={member.officialCertificate.credentialUrl}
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
                              <span className="text-xs text-slate-500 font-mono">
                                Aguardando prova oficial
                              </span>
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

          {/* Inline Certificate Preview Viewer if a team member's official certificate is clicked */}
          {viewingCertMember && viewingCertMember.officialCertificate && (
            <div className="rounded-2xl border-2 border-emerald-400 bg-slate-950 p-5 space-y-4">
              <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-3">
                <div>
                  <p className="text-xs font-extrabold uppercase tracking-wider text-emerald-400">
                    CERTIFICADO OFICIAL GOOGLE CLOUD VERIFICADO PELA EQUIPE
                  </p>
                  <h4 className="font-display text-lg font-extrabold text-white">
                    {viewingCertMember.rankTitle} ·{' '}
                    {viewingCertMember.officialCertificate.fileName}
                  </h4>
                  {viewingCertMember.officialCertificate.examPassDate && (
                    <p className="text-xs text-slate-400">
                      Data da Prova Oficial: {viewingCertMember.officialCertificate.examPassDate}
                    </p>
                  )}
                </div>

                <div className="flex items-center gap-2">
                  {viewingCertMember.officialCertificate.fileDataUrl.startsWith('data:') && (
                    <a
                      href={viewingCertMember.officialCertificate.fileDataUrl}
                      download={viewingCertMember.officialCertificate.fileName}
                      className="inline-flex items-center gap-1.5 rounded-xl bg-emerald-400 px-3.5 py-2 text-xs font-extrabold text-slate-950 hover:bg-emerald-300"
                    >
                      <FileText className="h-3.5 w-3.5" />
                      Baixar Arquivo
                    </a>
                  )}
                  <button
                    type="button"
                    onClick={() => setViewingCertMember(null)}
                    className="rounded-xl border border-slate-700 bg-slate-800 px-3 py-2 text-xs font-bold text-slate-200 hover:bg-slate-700 cursor-pointer"
                  >
                    Fechar Visualização
                  </button>
                </div>
              </div>

              {viewingCertMember.officialCertificate.fileDataUrl.startsWith(
                'data:image/'
              ) ? (
                <div className="flex justify-center bg-slate-900 rounded-xl p-4">
                  <img
                    src={viewingCertMember.officialCertificate.fileDataUrl}
                    alt={`Certificado Oficial de ${viewingCertMember.playerName}`}
                    className="max-h-[420px] w-auto rounded-lg border border-slate-700 shadow-lg"
                  />
                </div>
              ) : viewingCertMember.officialCertificate.fileDataUrl.startsWith(
                  'data:application/pdf'
                ) ? (
                <iframe
                  src={viewingCertMember.officialCertificate.fileDataUrl}
                  title={`Certificado PDF de ${viewingCertMember.playerName}`}
                  className="w-full h-[440px] rounded-xl border border-slate-800 bg-white"
                />
              ) : (
                <div className="rounded-xl bg-slate-900 p-4 text-center space-y-2">
                  <p className="text-xs text-slate-300">
                    Credencial oficial registrada pelo membro da equipe:
                  </p>
                  {viewingCertMember.officialCertificate.credentialUrl && (
                    <a
                      href={viewingCertMember.officialCertificate.credentialUrl}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1.5 text-sm font-extrabold text-emerald-400 hover:underline"
                    >
                      Abrir Credencial Oficial Google Cloud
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
