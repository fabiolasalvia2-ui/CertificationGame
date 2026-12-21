import {
  BetaFeedbackEntry,
  CategoryId,
  CommanderAvatarId,
  DailyRaidEntry,
  OfficialCertificateAttachment,
  PlayerProfile,
  SavedGameState,
  TeamMemberRecord,
} from '../types/quiz';
import { INITIAL_WAR_ROOM_METERS } from './warRoomEngine';

const ACTIVE_RUN_KEY = 'academia_ia_active_run_v3';
const MISSED_IDS_KEY = 'academia_ia_missed_ids_v1';
const BEST_SCORE_KEY = 'academia_ia_best_score_v1';
const MUTED_KEY = 'academia_ia_muted_v1';
const AUTO_VOICE_HOOK_KEY = 'academia_ia_auto_voice_hook_v1';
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

export function sanitizeExternalUrl(raw?: string): string | undefined {
  if (!raw) return undefined;
  const trimmed = raw.trim();
  if (!trimmed) return undefined;
  try {
    const parsed = new URL(trimmed);
    if (parsed.protocol === 'https:' || parsed.protocol === 'http:') {
      return parsed.toString();
    }
    return undefined;
  } catch {
    return undefined;
  }
}

function generatePlayerId(): string {
  return `cmdr_${Date.now().toString(36)}_${Math.random().toString(36).slice(2, 7)}`;
}

/**
 * Strips heavy Base64 data URLs before persisting to localStorage
 * to prevent exceeding browser 5 MB storage quota.
 */
function stripHeavyCertForLocalStorage(
  cert?: OfficialCertificateAttachment | null
): OfficialCertificateAttachment | null {
  if (!cert) return null;
  return {
    fileName: cert.fileName,
    mimeType: cert.mimeType,
    hasFile: Boolean(cert.hasFile || (cert.fileDataUrl && cert.fileDataUrl.startsWith('data:'))),
    credentialUrl: sanitizeExternalUrl(cert.credentialUrl),
    examPassDate: cert.examPassDate,
    uploadedAt: cert.uploadedAt,
  };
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
          dailyStreak: typeof parsed.dailyStreak === 'number' ? parsed.dailyStreak : 0,
          lastDailyDate: typeof parsed.lastDailyDate === 'string' ? parsed.lastDailyDate : undefined,
          islandMedals: parsed.islandMedals ?? {},
          examHistory: Array.isArray(parsed.examHistory) ? parsed.examHistory : [],
          officialCertificate: stripHeavyCertForLocalStorage(parsed.officialCertificate),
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
    dailyStreak: 0,
    islandMedals: {},
    examHistory: [],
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
    const safeProfile: PlayerProfile = {
      ...profile,
      officialCertificate: stripHeavyCertForLocalStorage(profile.officialCertificate),
    };
    localStorage.setItem(PLAYER_PROFILE_KEY, JSON.stringify(safeProfile));
  } catch {
    // Ignore quota errors
  }
}

export function formatPlayerTitle(playerName?: string, isMestreGail?: boolean): string {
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
    localStorage.removeItem('academia_ia_active_run_v2');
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
    dailyStreak: 0,
    islandMedals: {},
    examHistory: [],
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
        dailyStreak: profile.dailyStreak || 0,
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
        officialCertificate: {
          ...certificate,
          credentialUrl: sanitizeExternalUrl(certificate.credentialUrl),
        },
      }),
    });
    if (!res.ok) return null;
    const data = (await res.json()) as { members?: TeamMemberRecord[] };
    return Array.isArray(data.members) ? data.members : null;
  } catch {
    return null;
  }
}

export async function fetchMemberCertificateData(
  playerId: string
): Promise<OfficialCertificateAttachment | null> {
  try {
    const res = await fetch(`/api/team/${encodeURIComponent(playerId)}/certificate`);
    if (!res.ok) return null;
    const data = (await res.json()) as { certificate?: OfficialCertificateAttachment | null };
    return data.certificate ?? null;
  } catch {
    return null;
  }
}

// Daily Raid API helpers
export async function fetchDailyRaidBoard(dateKey: string): Promise<DailyRaidEntry[]> {
  try {
    const res = await fetch(`/api/daily?date=${encodeURIComponent(dateKey)}`);
    if (!res.ok) return [];
    const data = (await res.json()) as { entries?: DailyRaidEntry[] };
    return Array.isArray(data.entries) ? data.entries : [];
  } catch {
    return [];
  }
}

export async function submitDailyRaidResult(
  entry: Omit<DailyRaidEntry, 'submittedAt'>
): Promise<DailyRaidEntry[] | null> {
  try {
    const res = await fetch('/api/daily/submit', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(entry),
    });
    if (!res.ok) return null;
    const data = (await res.json()) as { entries?: DailyRaidEntry[] };
    return Array.isArray(data.entries) ? data.entries : null;
  } catch {
    return null;
  }
}

const LOCAL_BETA_FEEDBACK_KEY = 'gail_quest_beta_feedback_local_v1';
const LOCAL_TELEMETRY_KEY = 'gail_quest_beta_telemetry_local_v1';

function loadLocalFeedback(): BetaFeedbackEntry[] {
  try {
    const raw = localStorage.getItem(LOCAL_BETA_FEEDBACK_KEY);
    const parsed = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

function saveLocalFeedback(items: BetaFeedbackEntry[]): void {
  try {
    localStorage.setItem(LOCAL_BETA_FEEDBACK_KEY, JSON.stringify(items.slice(0, 100)));
  } catch {
    // Ignore
  }
}

// Beta Playtest Feedback & Telemetry helpers (with resilient localStorage fallback)
export async function submitBetaFeedback(
  payload: Omit<BetaFeedbackEntry, 'id' | 'createdAt'>
): Promise<BetaFeedbackEntry[]> {
  const localEntry: BetaFeedbackEntry = {
    ...payload,
    id: `fb_local_${Date.now().toString(36)}`,
    createdAt: Date.now(),
  };

  try {
    const res = await fetch('/api/beta/feedback', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });
    if (res.ok) {
      const data = (await res.json()) as { items?: BetaFeedbackEntry[] };
      if (Array.isArray(data.items)) {
        saveLocalFeedback(data.items);
        return data.items;
      }
    }
  } catch {
    // Fallback to localStorage below
  }

  const merged = [localEntry, ...loadLocalFeedback()];
  saveLocalFeedback(merged);
  return merged;
}

export async function fetchBetaFeedback(): Promise<BetaFeedbackEntry[]> {
  try {
    const res = await fetch('/api/beta/feedback');
    if (res.ok) {
      const data = (await res.json()) as { items?: BetaFeedbackEntry[] };
      if (Array.isArray(data.items)) {
        saveLocalFeedback(data.items);
        return data.items;
      }
    }
  } catch {
    // Fallback below
  }
  return loadLocalFeedback();
}

interface LocalTelemetryItem {
  questionId: string;
  category: CategoryId;
  attempts: number;
  misses: number;
  totalTimeMs: number;
}

function updateLocalTelemetry(payload: {
  questionId: string;
  category: CategoryId;
  isCorrect: boolean;
  responseTimeMs: number;
}): void {
  try {
    const raw = localStorage.getItem(LOCAL_TELEMETRY_KEY);
    const store: Record<string, LocalTelemetryItem> = raw ? JSON.parse(raw) : {};
    const cur = store[payload.questionId] ?? {
      questionId: payload.questionId,
      category: payload.category,
      attempts: 0,
      misses: 0,
      totalTimeMs: 0,
    };
    cur.attempts += 1;
    if (!payload.isCorrect) cur.misses += 1;
    cur.totalTimeMs += Math.min(180000, Math.max(200, payload.responseTimeMs));
    store[payload.questionId] = cur;
    localStorage.setItem(LOCAL_TELEMETRY_KEY, JSON.stringify(store));
  } catch {
    // Ignore
  }
}

function buildLocalTelemetryStats(): TelemetryStatsResponse {
  try {
    const raw = localStorage.getItem(LOCAL_TELEMETRY_KEY);
    const store: Record<string, LocalTelemetryItem> = raw ? JSON.parse(raw) : {};
    const list = Object.values(store);
    const totalAnswers = list.reduce((sum, r) => sum + r.attempts, 0);
    const hardestQuestions = list
      .filter((r) => r.attempts > 0 && r.misses > 0)
      .map((r) => ({
        questionId: r.questionId,
        category: r.category,
        attempts: r.attempts,
        misses: r.misses,
        errorRate: Math.round((r.misses / r.attempts) * 100),
        avgTimeMs: Math.round(r.totalTimeMs / r.attempts),
      }))
      .sort((a, b) => b.errorRate - a.errorRate || b.misses - a.misses)
      .slice(0, 10);
    return { totalAnswers, hardestQuestions, categoryErrorRates: [] };
  } catch {
    return { totalAnswers: 0, hardestQuestions: [], categoryErrorRates: [] };
  }
}

export function reportAnswerTelemetry(payload: {
  questionId: string;
  category: CategoryId;
  isCorrect: boolean;
  responseTimeMs: number;
  stance: string;
}): void {
  updateLocalTelemetry(payload);
  fetch('/api/beta/telemetry', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  }).catch(() => {});
}

export interface TelemetryStatsResponse {
  totalAnswers: number;
  hardestQuestions: Array<{
    questionId: string;
    category: CategoryId;
    attempts: number;
    misses: number;
    errorRate: number;
    avgTimeMs: number;
  }>;
  categoryErrorRates: Array<{
    category: CategoryId;
    attempts: number;
    misses: number;
    errorRate: number;
  }>;
}

export async function fetchBetaTelemetry(): Promise<TelemetryStatsResponse | null> {
  try {
    const res = await fetch('/api/beta/telemetry');
    if (res.ok) {
      return (await res.json()) as TelemetryStatsResponse;
    }
  } catch {
    // Fallback below
  }
  return buildLocalTelemetryStats();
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
      warRoomMeters: parsed.warRoomMeters ?? { ...INITIAL_WAR_ROOM_METERS },
      boardroomLog: Array.isArray(parsed.boardroomLog) ? parsed.boardroomLog : [],
      flaggedQuestionIds: Array.isArray(parsed.flaggedQuestionIds)
        ? parsed.flaggedQuestionIds
        : [],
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

export function loadAutoVoiceHook(): boolean {
  try {
    const raw = localStorage.getItem(AUTO_VOICE_HOOK_KEY);
    // Enabled by default so players hear unforgettable audio mnemonics after each answer
    return raw === null ? true : raw === 'true';
  } catch {
    return true;
  }
}

export function saveAutoVoiceHook(enabled: boolean): void {
  try {
    localStorage.setItem(AUTO_VOICE_HOOK_KEY, String(enabled));
  } catch {
    // Ignore
  }
}
