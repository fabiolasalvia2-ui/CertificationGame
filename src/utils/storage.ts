import {
  CategoryId,
  CommanderAvatarId,
  OfficialCertificateAttachment,
  PlayerProfile,
  SavedGameState,
  TeamMemberRecord,
} from '../types/quiz';

const ACTIVE_RUN_KEY = 'academia_ia_active_run_v2';
const MISSED_IDS_KEY = 'academia_ia_missed_ids_v1';
const BEST_SCORE_KEY = 'academia_ia_best_score_v1';
const MUTED_KEY = 'academia_ia_muted_v1';
const MASTERED_Q_KEY = 'academia_ia_mastered_questions_v1';
const CONQUERED_ISLANDS_KEY = 'academia_ia_conquered_islands_v1';
const PLAYER_PROFILE_KEY = 'gail_quest_player_profile_v1';

const VALID_AVATAR_IDS: CommanderAvatarId[] = [
  'paladino_neural',
  'arquiteta_quantica',
  'mago_prompts',
  'estrategista_vertex',
  'guardia_saif',
  'engenheiro_tensor',
];

function sanitizeAvatarId(val?: unknown): CommanderAvatarId {
  if (typeof val === 'string' && VALID_AVATAR_IDS.includes(val as CommanderAvatarId)) {
    return val as CommanderAvatarId;
  }
  return 'paladino_neural';
}

function generatePlayerId(): string {
  return `cmdr_${Date.now().toString(36)}_${Math.random().toString(36).slice(2, 7)}`;
}

export function loadPlayerProfile(): PlayerProfile {
  try {
    const raw = localStorage.getItem(PLAYER_PROFILE_KEY);
    if (raw) {
      const parsed = JSON.parse(raw) as Partial<PlayerProfile>;
      if (parsed && typeof parsed.playerId === 'string') {
        return {
          playerId: parsed.playerId,
          playerName: typeof parsed.playerName === 'string' ? parsed.playerName.trim() : '',
          teamRole: typeof parsed.teamRole === 'string' ? parsed.teamRole.trim() : '',
          avatarId: sanitizeAvatarId(parsed.avatarId),
          isMestreGail: Boolean(parsed.isMestreGail),
          mestreGailAwardedAt: parsed.mestreGailAwardedAt,
          highestWeightedScore:
            typeof parsed.highestWeightedScore === 'number' ? parsed.highestWeightedScore : 0,
          bestXpScore: typeof parsed.bestXpScore === 'number' ? parsed.bestXpScore : 0,
          conqueredIslandsCount:
            typeof parsed.conqueredIslandsCount === 'number'
              ? parsed.conqueredIslandsCount
              : 0,
          masteredQuestionsCount:
            typeof parsed.masteredQuestionsCount === 'number'
              ? parsed.masteredQuestionsCount
              : 0,
          officialCertificate: parsed.officialCertificate ?? null,
          updatedAt: typeof parsed.updatedAt === 'number' ? parsed.updatedAt : Date.now(),
        };
      }
    }
  } catch {
    // Ignore parse errors
  }

  const fresh: PlayerProfile = {
    playerId: generatePlayerId(),
    playerName: '',
    teamRole: '',
    avatarId: 'paladino_neural',
    isMestreGail: false,
    highestWeightedScore: 0,
    bestXpScore: 0,
    conqueredIslandsCount: 0,
    masteredQuestionsCount: 0,
    officialCertificate: null,
    updatedAt: Date.now(),
  };

  try {
    localStorage.setItem(PLAYER_PROFILE_KEY, JSON.stringify(fresh));
  } catch {
    // Ignore
  }

  return fresh;
}

export function savePlayerProfile(profile: PlayerProfile): void {
  try {
    localStorage.setItem(PLAYER_PROFILE_KEY, JSON.stringify(profile));
  } catch {
    // Ignore quota errors
  }
}

export function formatPlayerTitle(
  playerName?: string,
  isMestreGail?: boolean
): string {
  const clean = (playerName || '').trim();
  if (!clean) {
    return isMestreGail ? 'Mestre GAIL' : 'Comandante';
  }
  return isMestreGail ? `Mestre GAIL ${clean}` : `Comandante ${clean}`;
}

export function formatCommanderTitle(playerName?: string): string {
  const clean = (playerName || '').trim();
  return clean ? `Comandante ${clean}` : 'Comandante';
}

export function resetAllPlayerStorage(): PlayerProfile {
  const oldProfile = loadPlayerProfile();
  try {
    localStorage.removeItem(ACTIVE_RUN_KEY);
    localStorage.removeItem(MISSED_IDS_KEY);
    localStorage.removeItem(BEST_SCORE_KEY);
    localStorage.removeItem(MASTERED_Q_KEY);
    localStorage.removeItem(CONQUERED_ISLANDS_KEY);
    localStorage.removeItem(PLAYER_PROFILE_KEY);
  } catch {
    // Ignore
  }

  if (oldProfile.playerId) {
    fetch(`/api/team/${encodeURIComponent(oldProfile.playerId)}`, {
      method: 'DELETE',
    }).catch(() => {});
  }

  const fresh: PlayerProfile = {
    playerId: generatePlayerId(),
    playerName: '',
    teamRole: '',
    avatarId: 'paladino_neural',
    isMestreGail: false,
    highestWeightedScore: 0,
    bestXpScore: 0,
    conqueredIslandsCount: 0,
    masteredQuestionsCount: 0,
    officialCertificate: null,
    updatedAt: Date.now(),
  };

  savePlayerProfile(fresh);
  return fresh;
}

export async function syncProfileToTeamServer(
  profile: PlayerProfile
): Promise<TeamMemberRecord[] | null> {
  if (!profile.playerName.trim()) return null;
  try {
    const res = await fetch('/api/team/sync', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        playerId: profile.playerId,
        playerName: profile.playerName.trim(),
        teamRole: profile.teamRole?.trim() || 'Equipe Google Cloud',
        avatarId: profile.avatarId || 'paladino_neural',
        isMestreGail: profile.isMestreGail,
        highestWeightedScore: profile.highestWeightedScore,
        bestXpScore: profile.bestXpScore,
        conqueredIslandsCount: profile.conqueredIslandsCount,
        masteredQuestionsCount: profile.masteredQuestionsCount,
        officialCertificate: profile.officialCertificate ?? null,
      }),
    });
    if (!res.ok) return null;
    const data = (await res.json()) as { members?: TeamMemberRecord[] };
    return Array.isArray(data.members) ? data.members : null;
  } catch {
    return null;
  }
}

export async function fetchTeamLeaderboard(): Promise<TeamMemberRecord[]> {
  try {
    const res = await fetch('/api/team');
    if (!res.ok) return [];
    const data = (await res.json()) as { members?: TeamMemberRecord[] };
    return Array.isArray(data.members) ? data.members : [];
  } catch {
    return [];
  }
}

export async function uploadOfficialCertificateToServer(
  playerId: string,
  certificate: OfficialCertificateAttachment
): Promise<TeamMemberRecord[] | null> {
  try {
    const res = await fetch('/api/team/certificate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        playerId,
        officialCertificate: certificate,
      }),
    });
    if (!res.ok) return null;
    const data = (await res.json()) as { members?: TeamMemberRecord[] };
    return Array.isArray(data.members) ? data.members : null;
  } catch {
    return null;
  }
}

export function loadActiveRun(): SavedGameState | null {
  try {
    const raw = localStorage.getItem(ACTIVE_RUN_KEY);
    if (!raw) return null;
    const parsed = JSON.parse(raw) as SavedGameState;
    if (!Array.isArray(parsed.questionIds) || parsed.questionIds.length === 0) {
      return null;
    }
    return {
      ...parsed,
      hearts: typeof parsed.hearts === 'number' ? parsed.hearts : 3,
      shields: typeof parsed.shields === 'number' ? parsed.shields : 1,
      rechargesUsed: typeof parsed.rechargesUsed === 'number' ? parsed.rechargesUsed : 0,
    };
  } catch {
    return null;
  }
}

export function saveActiveRun(state: SavedGameState | null): void {
  try {
    if (!state) {
      localStorage.removeItem(ACTIVE_RUN_KEY);
    } else {
      localStorage.setItem(ACTIVE_RUN_KEY, JSON.stringify(state));
    }
  } catch {
    // Ignore storage quota errors
  }
}

export function loadMissedIds(): string[] {
  try {
    const raw = localStorage.getItem(MISSED_IDS_KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

export function saveMissedIds(ids: string[]): void {
  try {
    localStorage.setItem(MISSED_IDS_KEY, JSON.stringify(Array.from(new Set(ids))));
  } catch {
    // Ignore
  }
}

export function loadMasteredIds(): string[] {
  try {
    const raw = localStorage.getItem(MASTERED_Q_KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

export function saveMasteredIds(ids: string[]): void {
  try {
    localStorage.setItem(MASTERED_Q_KEY, JSON.stringify(Array.from(new Set(ids))));
  } catch {
    // Ignore
  }
}

export function loadConqueredIslands(): CategoryId[] {
  try {
    const raw = localStorage.getItem(CONQUERED_ISLANDS_KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

export function saveConqueredIslands(islands: CategoryId[]): void {
  try {
    localStorage.setItem(CONQUERED_ISLANDS_KEY, JSON.stringify(Array.from(new Set(islands))));
  } catch {
    // Ignore
  }
}

export function loadBestScore(): number {
  try {
    const raw = localStorage.getItem(BEST_SCORE_KEY);
    const num = raw ? Number(raw) : 0;
    return Number.isFinite(num) ? num : 0;
  } catch {
    return 0;
  }
}

export function saveBestScore(score: number): void {
  try {
    const current = loadBestScore();
    if (score > current) {
      localStorage.setItem(BEST_SCORE_KEY, String(score));
    }
  } catch {
    // Ignore
  }
}

export function loadMuted(): boolean {
  try {
    return localStorage.getItem(MUTED_KEY) === 'true';
  } catch {
    return false;
  }
}

export function saveMuted(muted: boolean): void {
  try {
    localStorage.setItem(MUTED_KEY, String(muted));
  } catch {
    // Ignore
  }
}
