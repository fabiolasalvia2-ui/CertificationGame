import { FormEvent, useEffect, useState } from 'react';
import {
  AlertTriangle,
  CheckCircle2,
  RotateCcw,
  Shield,
  Sparkles,
  Swords,
  Trash2,
  Trophy,
  UserCheck,
  X,
} from 'lucide-react';
import { CommanderAvatarId, PlayerProfile } from '../types/quiz';
import { formatPlayerTitle } from '../utils/storage';
import {
  COMMANDER_AVATARS,
  ExplorerAvatar,
  getCommanderAvatarOption,
} from './BossIllustration';

interface CommanderProfileModalProps {
  isOpen: boolean;
  playerProfile: PlayerProfile;
  isFirstTimeOnboarding: boolean;
  onSaveProfile: (name: string, teamRole: string, avatarId: CommanderAvatarId) => void;
  onResetProfile: () => void;
  onClose: () => void;
}

export function CommanderProfileModal({
  isOpen,
  playerProfile,
  isFirstTimeOnboarding,
  onSaveProfile,
  onResetProfile,
  onClose,
}: CommanderProfileModalProps) {
  const [nameInput, setNameInput] = useState<string>(playerProfile.playerName || '');
  const [roleInput, setRoleInput] = useState<string>(
    playerProfile.teamRole || 'Equipe Google Cloud'
  );
  const [selectedAvatarId, setSelectedAvatarId] = useState<CommanderAvatarId>(
    playerProfile.avatarId || 'paladino_neural'
  );
  const [confirmingReset, setConfirmingReset] = useState<boolean>(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  useEffect(() => {
    if (isOpen) {
      setNameInput(playerProfile.playerName || '');
      setRoleInput(playerProfile.teamRole || 'Equipe Google Cloud');
      setSelectedAvatarId(playerProfile.avatarId || 'paladino_neural');
      setConfirmingReset(false);
      setErrorMsg(null);
    }
  }, [isOpen, playerProfile]);

  useEffect(() => {
    if (!isOpen || isFirstTimeOnboarding) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [isOpen, isFirstTimeOnboarding, onClose]);

  if (!isOpen) return null;

  const previewCleanName = nameInput.trim();
  const previewTitle = formatPlayerTitle(
    previewCleanName || 'Seu Nome',
    playerProfile.isMestreGail
  );
  const activeAvatarOption = getCommanderAvatarOption(selectedAvatarId);

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    if (!previewCleanName) {
      setErrorMsg('Por favor, digite seu nome para ser chamado de Comandante.');
      return;
    }
    onSaveProfile(
      previewCleanName,
      roleInput.trim() || 'Equipe Google Cloud',
      selectedAvatarId
    );
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/85 p-4 backdrop-blur-md overflow-y-auto"
      role="dialog"
      aria-modal="true"
      aria-label="Identificação e Avatar do Comandante"
      onClick={(e) => {
        if (!isFirstTimeOnboarding && e.target === e.currentTarget) {
          onClose();
        }
      }}
    >
      <div className="relative my-auto w-full max-w-2xl rounded-3xl border-2 border-amber-400/70 bg-slate-900 p-6 sm:p-7 text-white shadow-2xl space-y-5 max-h-[92vh] overflow-y-auto">
        {!isFirstTimeOnboarding && (
          <button
            type="button"
            onClick={onClose}
            className="absolute top-5 right-5 rounded-xl border border-slate-700 bg-slate-800 p-2 text-slate-300 hover:bg-slate-700 hover:text-white cursor-pointer"
            aria-label="Fechar"
          >
            <X className="h-4 w-4" />
          </button>
        )}

        {/* Header */}
        <div className="flex items-center gap-4">
          <ExplorerAvatar
            avatarId={selectedAvatarId}
            className="w-20 h-20 shrink-0"
          />
          <div className="space-y-1">
            <span className="inline-flex items-center gap-1.5 rounded-lg bg-amber-400/20 border border-amber-400/40 px-2.5 py-0.5 text-[11px] font-extrabold text-amber-300">
              {playerProfile.isMestreGail ? (
                <>
                  <Trophy className="h-3.5 w-3.5" />
                  TÍTULO CONQUISTADO: MESTRE GAIL
                </>
              ) : (
                <>
                  <Sparkles className="h-3.5 w-3.5" />
                  REGISTRO OFICIAL & AVATAR DO COMANDANTE
                </>
              )}
            </span>
            <h2 className="font-display text-2xl font-extrabold text-white">
              {isFirstTimeOnboarding
                ? 'Escolha seu Avatar e Identifique-se!'
                : 'Perfil & Avatar do Comandante'}
            </h2>
            <p className="text-xs text-slate-300 leading-relaxed">
              Você será chamado de{' '}
              <strong className="text-sky-300">
                Comandante {previewCleanName || '...'}
              </strong>{' '}
              com a classe{' '}
              <strong style={{ color: activeAvatarOption.accentHex }}>
                {activeAvatarOption.name}
              </strong>
              . Ao finalizar o jogo e obter a nota, receberá o título de{' '}
              <strong className="text-amber-300">
                Mestre GAIL {previewCleanName || '...'}
              </strong>
              !
            </p>
          </div>
        </div>

        {/* Form */}
        <form onSubmit={handleSubmit} className="space-y-5">
          {/* Avatar Selection Grid */}
          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <label className="block text-xs font-extrabold uppercase tracking-wider text-amber-300">
                Escolha o Avatar do seu Jogador (6 Classes RPG)
              </label>
              <span
                className="text-xs font-mono font-bold"
                style={{ color: activeAvatarOption.accentHex }}
              >
                Selecionado: {activeAvatarOption.name}
              </span>
            </div>

            <div
              className="grid grid-cols-1 sm:grid-cols-2 gap-2.5"
              role="radiogroup"
              aria-label="Escolha o avatar do seu jogador"
            >
              {COMMANDER_AVATARS.map((av) => {
                const isSelected = av.id === selectedAvatarId;
                return (
                  <button
                    key={av.id}
                    type="button"
                    role="radio"
                    aria-checked={isSelected}
                    onClick={() => setSelectedAvatarId(av.id)}
                    className={`group relative flex items-center gap-3 rounded-2xl border-2 p-2.5 text-left transition-all cursor-pointer ${
                      isSelected
                        ? 'bg-slate-950 shadow-lg -translate-y-0.5'
                        : 'border-slate-800 bg-slate-950/60 hover:border-slate-700 hover:bg-slate-950'
                    }`}
                    style={
                      isSelected
                        ? {
                            borderColor: av.accentHex,
                            boxShadow: `0 0 18px -4px ${av.accentHex}55`,
                          }
                        : undefined
                    }
                  >
                    <div
                      className="relative h-14 w-14 shrink-0 overflow-hidden rounded-xl border-2"
                      style={{
                        borderColor: isSelected ? av.accentHex : '#334155',
                      }}
                    >
                      <img
                        src={av.imagePath}
                        alt={av.name}
                        referrerPolicy="no-referrer"
                        className="h-full w-full object-cover group-hover:scale-105 transition-transform"
                      />
                    </div>
                    <div className="min-w-0 flex-1">
                      <div className="flex items-center justify-between gap-1">
                        <p className="font-display text-xs sm:text-sm font-extrabold text-white truncate">
                          {av.name}
                        </p>
                        {isSelected && (
                          <CheckCircle2
                            className="h-4 w-4 shrink-0"
                            style={{ color: av.accentHex }}
                          />
                        )}
                      </div>
                      <p className="text-[11px] text-slate-400 line-clamp-2 leading-tight mt-0.5">
                        {av.archetype}
                      </p>
                    </div>
                  </button>
                );
              })}
            </div>
          </div>

          <div className="grid gap-3.5 sm:grid-cols-2">
            <div className="space-y-1.5">
              <label
                htmlFor="commander-name-input"
                className="block text-xs font-extrabold uppercase tracking-wider text-amber-300"
              >
                Seu Nome de Jogador *
              </label>
              <input
                id="commander-name-input"
                type="text"
                autoFocus
                maxLength={40}
                value={nameInput}
                onChange={(e) => {
                  setNameInput(e.target.value);
                  setErrorMsg(null);
                }}
                placeholder="Ex: Lucas, Ana, Rafael..."
                className="w-full rounded-xl border-2 border-slate-700 bg-slate-950 px-4 py-2.5 text-sm sm:text-base font-bold text-white placeholder:text-slate-500 focus:border-amber-400 focus:outline-none"
              />
            </div>

            <div className="space-y-1.5">
              <label
                htmlFor="commander-role-input"
                className="block text-xs font-bold uppercase tracking-wider text-slate-300"
              >
                Sua Equipe / Área (Painel da Equipe)
              </label>
              <input
                id="commander-role-input"
                type="text"
                maxLength={45}
                value={roleInput}
                onChange={(e) => setRoleInput(e.target.value)}
                placeholder="Ex: Cloud & AI, Engenharia, Vendas..."
                className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-2.5 text-sm text-white placeholder:text-slate-500 focus:border-sky-400 focus:outline-none"
              />
            </div>
          </div>

          {/* Live Title Preview Badge */}
          <div className="rounded-2xl border border-sky-400/40 bg-slate-950/90 p-3.5 flex items-center justify-between gap-3">
            <div className="flex items-center gap-3">
              <ExplorerAvatar
                avatarId={selectedAvatarId}
                className="w-11 h-11 shrink-0"
              />
              <div>
                <p className="text-[11px] font-mono text-slate-400">
                  COMO VOCÊ APARECERÁ NA BATALHA & NO PAINEL DA EQUIPE:
                </p>
                <p className="font-display text-base font-extrabold text-amber-300">
                  {previewTitle}{' '}
                  <span className="text-xs font-mono text-sky-300">
                    ({activeAvatarOption.name})
                  </span>
                </p>
              </div>
            </div>
            <span className="hidden sm:inline-flex items-center gap-1 rounded-lg bg-emerald-500/15 border border-emerald-400/40 px-2.5 py-1 text-[11px] font-mono font-bold text-emerald-300 shrink-0">
              <Shield className="h-3.5 w-3.5" />
              Meta Final: Mestre GAIL
            </span>
          </div>

          {errorMsg && (
            <p className="text-xs font-bold text-rose-300 bg-rose-950/50 border border-rose-500/40 rounded-xl px-3.5 py-2">
              {errorMsg}
            </p>
          )}

          <div className="pt-1 flex flex-wrap items-center justify-end gap-3">
            {!isFirstTimeOnboarding && (
              <button
                type="button"
                onClick={onClose}
                className="rounded-xl border border-slate-700 bg-slate-800 px-4 py-3 text-xs sm:text-sm font-bold text-slate-300 hover:bg-slate-700 cursor-pointer"
              >
                Cancelar
              </button>
            )}

            <button
              type="submit"
              className="inline-flex items-center gap-2 rounded-xl bg-gradient-to-r from-amber-400 to-orange-500 px-6 py-3 text-sm font-extrabold text-slate-950 hover:brightness-110 transition-all shadow-lg cursor-pointer"
            >
              {isFirstTimeOnboarding ? (
                <>
                  <Swords className="h-4 w-4" />
                  Confirmar Avatar e Entrar como Comandante {previewCleanName || ''}
                </>
              ) : (
                <>
                  <UserCheck className="h-4 w-4" />
                  Salvar Avatar e Perfil de Comandante
                </>
              )}
            </button>
          </div>
        </form>

        {/* Zerar Perfil Section */}
        {playerProfile.playerName && (
          <div className="pt-4 border-t border-slate-800">
            {!confirmingReset ? (
              <div className="flex items-center justify-between gap-3">
                <p className="text-xs text-slate-400">
                  Deseja reiniciar sua jornada, zerar pontuação, ilhas e começar com um
                  novo perfil?
                </p>
                <button
                  type="button"
                  onClick={() => setConfirmingReset(true)}
                  className="inline-flex items-center gap-1.5 rounded-xl border border-rose-500/50 bg-rose-500/10 px-3.5 py-2 text-xs font-extrabold text-rose-300 hover:bg-rose-500/20 transition-colors shrink-0 cursor-pointer"
                >
                  <RotateCcw className="h-3.5 w-3.5" />
                  Zerar Perfil
                </button>
              </div>
            ) : (
              <div className="rounded-2xl border-2 border-rose-500/70 bg-rose-950/40 p-4 space-y-3">
                <div className="flex items-start gap-2.5">
                  <AlertTriangle className="h-5 w-5 text-rose-400 shrink-0 mt-0.5" />
                  <div className="space-y-1">
                    <p className="text-xs font-extrabold uppercase tracking-wider text-rose-300">
                      CONFIRMAR REINÍCIO COMPLETO DO PERFIL
                    </p>
                    <p className="text-xs text-slate-200 leading-relaxed">
                      Isso apagará seu nome atual, progresso da campanha, recorde de XP,
                      ilhas conquistadas, título de Mestre GAIL e certificado anexado.
                    </p>
                  </div>
                </div>

                <div className="flex items-center justify-end gap-2">
                  <button
                    type="button"
                    onClick={() => setConfirmingReset(false)}
                    className="rounded-xl border border-slate-700 bg-slate-800 px-3.5 py-2 text-xs font-bold text-slate-200 hover:bg-slate-700 cursor-pointer"
                  >
                    Manter Meu Perfil
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      setConfirmingReset(false);
                      onResetProfile();
                    }}
                    className="inline-flex items-center gap-1.5 rounded-xl bg-rose-500 px-4 py-2 text-xs font-extrabold text-white hover:bg-rose-400 shadow cursor-pointer"
                  >
                    <Trash2 className="h-3.5 w-3.5" />
                    Sim, Zerar Meu Perfil Agora
                  </button>
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
