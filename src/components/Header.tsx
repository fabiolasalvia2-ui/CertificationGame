import { MessageSquarePlus, RotateCcw, Trophy, Users } from 'lucide-react';
import { GameScreen, PlayerProfile } from '../types/quiz';
import { formatPlayerTitle } from '../utils/storage';
import { getCommanderAvatarOption } from './BossIllustration';

interface HeaderProps {
  screen: GameScreen;
  missedCount: number;
  conqueredCount: number;
  playerProfile: PlayerProfile;
  onNavigateHome: () => void;
  onStartFullGame: () => void;
  onStartReview: () => void;
  onScrollToSection: (sectionId: string) => void;
  onOpenTeamDashboard: () => void;
  onOpenProfileModal: () => void;
  onOpenBetaFeedback: () => void;
}

export function Header({
  screen,
  missedCount,
  conqueredCount,
  playerProfile,
  onNavigateHome,
  onStartFullGame,
  onStartReview,
  onScrollToSection,
  onOpenTeamDashboard,
  onOpenProfileModal,
  onOpenBetaFeedback,
}: HeaderProps) {
  const displayTitle = formatPlayerTitle(
    playerProfile.playerName,
    playerProfile.isMestreGail
  );
  const avatarOption = getCommanderAvatarOption(playerProfile.avatarId);

  return (
    <header className="sticky top-0 z-30 border-b border-slate-800/90 bg-slate-950/90 backdrop-blur-md">
      <div className="mx-auto flex max-w-[1240px] items-center justify-between gap-3 px-4 sm:px-6 py-2.5">
        {/* Zone 1: Brand wordmark */}
        <button
          type="button"
          onClick={onNavigateHome}
          className="inline-flex items-center gap-2 font-display text-lg sm:text-xl font-extrabold tracking-tight text-amber-400 whitespace-nowrap shrink-0 cursor-pointer hover:text-amber-300 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amber-400 rounded"
        >
          <span>GAIL Quest</span>
          <span className="hidden sm:inline-block rounded-md border border-sky-400/35 bg-sky-500/10 px-1.5 py-0.5 font-mono text-[10px] font-extrabold text-sky-300 tracking-wider">
            WAR ROOM
          </span>
        </button>

        {/* Zone 2: Clean single-line navigation links */}
        <nav
          aria-label="Navegação principal"
          className="hidden lg:flex items-center gap-5 text-xs sm:text-sm font-medium text-slate-300"
        >
          <button
            type="button"
            onClick={onNavigateHome}
            className={`whitespace-nowrap shrink-0 cursor-pointer transition-colors hover:text-white ${
              screen === 'home' ? 'text-amber-400 font-bold' : ''
            }`}
          >
            War Room ({conqueredCount}/7)
          </button>
          <button
            type="button"
            onClick={missedCount > 0 ? onStartReview : () => onScrollToSection('revisao')}
            className="whitespace-nowrap shrink-0 cursor-pointer transition-colors hover:text-white"
          >
            Revanche{missedCount > 0 ? ` (${missedCount})` : ''}
          </button>
          <button
            type="button"
            onClick={() => onScrollToSection('ancoras')}
            className="whitespace-nowrap shrink-0 cursor-pointer transition-colors hover:text-white"
          >
            Grimório & Rádio
          </button>
          <button
            type="button"
            onClick={onOpenTeamDashboard}
            className="whitespace-nowrap shrink-0 cursor-pointer transition-colors hover:text-emerald-300"
          >
            Equipe & Daily Raid
          </button>
        </nav>

        {/* Zone 3: Beta Feedback + Team + Player Profile + CTA */}
        <div className="flex items-center gap-2 shrink-0">
          <button
            type="button"
            onClick={onOpenBetaFeedback}
            className="inline-flex items-center gap-1.5 rounded-xl border border-amber-400/40 bg-amber-500/10 px-2.5 py-2 text-xs font-bold text-amber-300 hover:bg-amber-500/20 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
            title="Enviar sugestão ou reportar bug do Playtest Beta"
          >
            <MessageSquarePlus className="h-3.5 w-3.5" />
            <span className="hidden md:inline">Feedback Beta</span>
          </button>

          <button
            type="button"
            onClick={onOpenTeamDashboard}
            className="lg:hidden inline-flex items-center gap-1.5 rounded-xl border border-emerald-400/45 bg-emerald-500/15 px-2.5 py-2 text-xs font-extrabold text-emerald-300 hover:bg-emerald-500/25 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
            title="Painel da Equipe e Daily Raid"
          >
            <Users className="h-3.5 w-3.5" />
          </button>

          <button
            type="button"
            onClick={onOpenProfileModal}
            className={`inline-flex items-center gap-2 rounded-xl border px-2.5 py-1.5 text-xs font-extrabold transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              playerProfile.isMestreGail
                ? 'border-amber-400 bg-amber-400/20 text-amber-300 hover:bg-amber-400/30'
                : 'border-sky-400/45 bg-sky-500/15 text-sky-300 hover:bg-sky-500/25'
            }`}
            title="Trocar Avatar, editar nome de Comandante ou Zerar Perfil"
          >
            <img
              src={avatarOption.imagePath}
              alt={avatarOption.name}
              referrerPolicy="no-referrer"
              className="h-6 w-6 rounded-lg object-cover border border-amber-300/70 shrink-0"
            />
            {playerProfile.isMestreGail && (
              <Trophy className="h-3.5 w-3.5 text-amber-400 shrink-0" />
            )}
            <span className="max-w-[145px] truncate">
              {playerProfile.playerName ? displayTitle : 'Identificar-se'}
            </span>
            <RotateCcw className="h-3 w-3 opacity-70 shrink-0" />
          </button>

          <button
            type="button"
            onClick={screen === 'home' ? onStartFullGame : onNavigateHome}
            className="hidden sm:inline-flex rounded-xl bg-amber-400 px-3.5 py-2 text-xs font-extrabold text-slate-950 transition-colors hover:bg-amber-300 whitespace-nowrap shrink-0 cursor-pointer"
          >
            {screen === 'home' ? 'Iniciar War Room' : 'Voltar ao Hub'}
          </button>
        </div>
      </div>
    </header>
  );
}
