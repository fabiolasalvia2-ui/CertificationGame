import type { Express, Request, Response } from 'express';
import crypto from 'crypto';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');
const PACK_PATH = path.join(ROOT, 'content', 'gail-pack.json');
const MP_HISTORY_FILE = path.join(ROOT, '.data', 'mp_matches.json');

export type MpMode = 'pvp' | 'coop';
export type MpRoomStatus = 'waiting' | 'playing' | 'finished';

interface PackOption {
  id: string;
  t: string;
  ok: boolean;
  why?: string;
}

interface PackQuestion {
  id: string;
  terr: string;
  sectionNumber: number;
  requiredSelections?: number;
  opts: PackOption[];
}

interface ExamPack {
  packId: string;
  certCode: string;
  certName: string;
  examVersion: string;
  questions: PackQuestion[];
}

export interface MpWaveAnswer {
  waveIdx: number;
  qId: string;
  sectionNumber: number;
  selectedIds: string[];
  ok: boolean;
  overclock: boolean;
  elapsedMs: number;
  xpEarned: number;
  speedBonus: number;
  bossDmg: number;
  answeredAt: number;
}

export interface MpPlayer {
  id: string;
  token: string;
  name: string;
  avatar: string;
  isHost: boolean;
  xp: number;
  correctCount: number;
  answeredCount: number;
  streak: number;
  bestStreak: number;
  castleHp: number;
  totalTimeMs: number;
  answersByWave: Record<number, MpWaveAnswer>;
  joinedAt: number;
  lastSeenAt: number;
}

export interface MpFeedEvent {
  id: string;
  ts: number;
  kind: 'join' | 'start' | 'hit' | 'miss' | 'boss_down' | 'wave' | 'finish';
  text: string;
}

interface MpRoom {
  code: string;
  certId: string;
  certCode: string;
  examVersion: string;
  mode: MpMode;
  isPublic: boolean;
  status: MpRoomStatus;
  hostId: string;
  waveIds: string[];
  waveCount: number;
  timeLimitSec: number;
  currentWaveIdx: number;
  waveStartedAt: number | null;
  wavePhase: 'question' | 'review';
  bossHp: number;
  bossMaxHp: number;
  players: Map<string, MpPlayer>;
  feed: MpFeedEvent[];
  createdAt: number;
  updatedAt: number;
  sseClients: Set<Response>;
  waveTimer: ReturnType<typeof setTimeout> | null;
}

let cachedPack: ExamPack | null = null;
let cachedPackMtime = 0;

function loadPack(certId = 'gail'): ExamPack {
  const customPack = path.join(ROOT, 'content', 'packs', `${certId}-pack.json`);
  const target = certId !== 'gail' && fs.existsSync(customPack) ? customPack : PACK_PATH;
  const stat = fs.statSync(target);
  if (!cachedPack || stat.mtimeMs !== cachedPackMtime || target !== PACK_PATH) {
    const parsed = JSON.parse(fs.readFileSync(target, 'utf8')) as ExamPack;
    if (target === PACK_PATH) {
      cachedPack = parsed;
      cachedPackMtime = stat.mtimeMs;
    }
    return parsed;
  }
  return cachedPack;
}

const ROOM_ALPHABET = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
const rooms = new Map<string, MpRoom>();

function genRoomCode(certCode = 'GAIL'): string {
  const prefix = certCode.replace(/[^A-Z0-9]/gi, '').toUpperCase().slice(0, 4) || 'GAIL';
  for (let tries = 0; tries < 30; tries++) {
    let suffix = '';
    for (let i = 0; i < 4; i++) {
      suffix += ROOM_ALPHABET[crypto.randomInt(0, ROOM_ALPHABET.length)];
    }
    const code = `${prefix}-${suffix}`;
    if (!rooms.has(code)) return code;
  }
  return `${prefix}-${Date.now().toString(36).slice(-4).toUpperCase()}`;
}

function shuffle<T>(arr: T[]): T[] {
  const copy = [...arr];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = crypto.randomInt(0, i + 1);
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

function pickBalancedWaveIds(pack: ExamPack, count: number, excludeIds?: Set<string>): string[] {
  const all = pack.questions;
  const fresh = excludeIds ? all.filter((q) => !excludeIds.has(q.id)) : all;
  const pool = fresh.length >= count ? fresh : all;

  // Official GAIL section weights: 30% / 35% / 20% / 15%
  const targets: Record<number, number> = {
    1: Math.max(1, Math.round(count * 0.3)),
    2: Math.max(1, Math.round(count * 0.35)),
    3: Math.max(1, Math.round(count * 0.2)),
    4: Math.max(1, count - Math.round(count * 0.3) - Math.round(count * 0.35) - Math.round(count * 0.2)),
  };

  const chosen: PackQuestion[] = [];
  const used = new Set<string>();
  for (const sec of [1, 2, 3, 4]) {
    const candidates = shuffle(pool.filter((q) => q.sectionNumber === sec));
    for (const q of candidates.slice(0, targets[sec])) {
      chosen.push(q);
      used.add(q.id);
    }
  }
  if (chosen.length < count) {
    for (const q of shuffle(pool)) {
      if (chosen.length >= count) break;
      if (!used.has(q.id)) {
        chosen.push(q);
        used.add(q.id);
      }
    }
  }
  return shuffle(chosen).slice(0, count).map((q) => q.id);
}

function pushFeed(room: MpRoom, kind: MpFeedEvent['kind'], text: string): void {
  room.feed.unshift({
    id: `ev_${Date.now().toString(36)}_${crypto.randomInt(100, 999)}`,
    ts: Date.now(),
    kind,
    text,
  });
  if (room.feed.length > 30) room.feed.length = 30;
}

function sortLeaderboard(room: MpRoom): MpPlayer[] {
  return Array.from(room.players.values()).sort((a, b) => {
    if (b.xp !== a.xp) return b.xp - a.xp;
    if (b.correctCount !== a.correctCount) return b.correctCount - a.correctCount;
    return a.totalTimeMs - b.totalTimeMs;
  });
}

function serializeRoom(room: MpRoom) {
  const leaderboard = sortLeaderboard(room).map((p, idx) => {
    const curAns = p.answersByWave[room.currentWaveIdx];
    const secStats: Record<number, { ok: number; total: number }> = {
      1: { ok: 0, total: 0 },
      2: { ok: 0, total: 0 },
      3: { ok: 0, total: 0 },
      4: { ok: 0, total: 0 },
    };
    for (const a of Object.values(p.answersByWave)) {
      const bucket = secStats[a.sectionNumber] || (secStats[a.sectionNumber] = { ok: 0, total: 0 });
      bucket.total += 1;
      if (a.ok) bucket.ok += 1;
    }
    return {
      rank: idx + 1,
      id: p.id,
      name: p.name,
      avatar: p.avatar,
      isHost: p.isHost,
      xp: p.xp,
      correctCount: p.correctCount,
      answeredCount: p.answeredCount,
      streak: p.streak,
      bestStreak: p.bestStreak,
      castleHp: p.castleHp,
      avgTimeSec: p.answeredCount > 0 ? Number((p.totalTimeMs / p.answeredCount / 1000).toFixed(1)) : 0,
      answeredCurrentWave: Boolean(curAns),
      currentWaveOk: room.wavePhase === 'review' || room.status === 'finished' ? curAns?.ok ?? null : null,
      currentWaveXp: curAns?.xpEarned ?? 0,
      secStats,
    };
  });

  const answeredThisWave = leaderboard.filter((p) => p.answeredCurrentWave).length;
  const totalPlayers = leaderboard.length;
  const currentQId =
    room.status === 'playing' && room.currentWaveIdx < room.waveIds.length
      ? room.waveIds[room.currentWaveIdx]
      : null;

  return {
    code: room.code,
    certId: room.certId,
    certCode: room.certCode,
    examVersion: room.examVersion,
    mode: room.mode,
    isPublic: room.isPublic,
    status: room.status,
    hostId: room.hostId,
    waveCount: room.waveCount,
    timeLimitSec: room.timeLimitSec,
    currentWaveIdx: room.currentWaveIdx,
    currentQId,
    waveStartedAt: room.waveStartedAt,
    serverNow: Date.now(),
    wavePhase: room.wavePhase,
    answeredThisWave,
    totalPlayers,
    allAnswered: totalPlayers > 0 && answeredThisWave >= totalPlayers,
    bossHp: room.bossHp,
    bossMaxHp: room.bossMaxHp,
    bossHpPct: room.bossMaxHp > 0 ? Math.max(0, Math.round((room.bossHp / room.bossMaxHp) * 100)) : 0,
    players: leaderboard,
    feed: room.feed.slice(0, 12),
    createdAt: room.createdAt,
    updatedAt: room.updatedAt,
  };
}

function broadcastRoom(room: MpRoom, eventName = 'room_state'): void {
  room.updatedAt = Date.now();
  const payload = `event: ${eventName}\ndata: ${JSON.stringify(serializeRoom(room))}\n\n`;
  for (const res of room.sseClients) {
    try {
      res.write(payload);
    } catch {
      room.sseClients.delete(res);
    }
  }
}

function clearWaveTimer(room: MpRoom): void {
  if (room.waveTimer) {
    clearTimeout(room.waveTimer);
    room.waveTimer = null;
  }
}

function saveFinishedMatch(room: MpRoom): void {
  try {
    const dir = path.dirname(MP_HISTORY_FILE);
    fs.mkdirSync(dir, { recursive: true });
    let history: unknown[] = [];
    if (fs.existsSync(MP_HISTORY_FILE)) {
      try {
        history = JSON.parse(fs.readFileSync(MP_HISTORY_FILE, 'utf8'));
      } catch {
        history = [];
      }
    }
    const snap = serializeRoom(room);
    history.unshift({
      code: snap.code,
      certCode: snap.certCode,
      mode: snap.mode,
      waveCount: snap.waveCount,
      finishedAt: Date.now(),
      podium: snap.players.slice(0, 5).map((p) => ({
        name: p.name,
        xp: p.xp,
        correctCount: p.correctCount,
        avgTimeSec: p.avgTimeSec,
      })),
    });
    if (history.length > 100) history.length = 100;
    fs.writeFileSync(MP_HISTORY_FILE, JSON.stringify(history, null, 2), 'utf8');
  } catch {
    // Non-fatal persistence failure
  }
}

function scheduleWaveTimeout(room: MpRoom): void {
  clearWaveTimer(room);
  if (room.status !== 'playing' || room.wavePhase !== 'question') return;
  const ms = (room.timeLimitSec + 2) * 1000;
  room.waveTimer = setTimeout(() => {
    if (room.status !== 'playing' || room.wavePhase !== 'question') return;
    room.wavePhase = 'review';
    pushFeed(room, 'wave', `⏱️ Tempo esgotado na Onda ${room.currentWaveIdx + 1}/${room.waveCount}!`);
    broadcastRoom(room);
  }, ms);
}

function advanceWave(room: MpRoom): void {
  clearWaveTimer(room);
  if (room.status !== 'playing') return;
  if (room.currentWaveIdx + 1 >= room.waveIds.length) {
    room.status = 'finished';
    room.wavePhase = 'review';
    const top = sortLeaderboard(room)[0];
    pushFeed(
      room,
      'finish',
      room.mode === 'coop'
        ? room.bossHp <= 0
          ? `🏆 VITÓRIA DA ALIANÇA! Chefe Imperial derrotado!`
          : `🛡️ Cerco encerrado! Equipe reduziu o Chefe para ${Math.max(0, Math.round((room.bossHp / room.bossMaxHp) * 100))}% HP.`
        : `🏆 Fim do Duelo! Campeão: ${top ? `${top.name} (${top.xp} XP)` : '—'}`
    );
    saveFinishedMatch(room);
    broadcastRoom(room);
    return;
  }

  room.currentWaveIdx += 1;
  room.wavePhase = 'question';
  room.waveStartedAt = Date.now();
  pushFeed(room, 'wave', `⚔️ Onda ${room.currentWaveIdx + 1}/${room.waveCount} liberada!`);
  scheduleWaveTimeout(room);
  broadcastRoom(room);
}

function gcStaleRooms(): void {
  const now = Date.now();
  const MAX_IDLE_MS = 2 * 60 * 60 * 1000; // 2 hours
  for (const [code, room] of rooms.entries()) {
    if (now - room.updatedAt > MAX_IDLE_MS && room.sseClients.size === 0) {
      clearWaveTimer(room);
      rooms.delete(code);
    }
  }
}

export function mountMultiplayerRoutes(app: Express): void {
  // Periodic stale room cleanup
  setInterval(gcStaleRooms, 15 * 60 * 1000).unref();

  // CORS for /api/mp/* so standalone HTML or LAN clients can connect cleanly
  app.use('/api/mp', (req: Request, res: Response, next) => {
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type, X-Player-Token');
    if (req.method === 'OPTIONS') {
      res.status(204).end();
      return;
    }
    next();
  });

  app.get('/api/mp/health', (_req, res) => {
    const pack = loadPack('gail');
    let totalPlayers = 0;
    for (const r of rooms.values()) totalPlayers += r.players.size;
    res.json({
      ok: true,
      engine: 'gail-empires-mp-sse',
      activeRooms: rooms.size,
      totalPlayers,
      defaultCert: pack.certCode,
      examVersion: pack.examVersion,
      questionCount: pack.questions.length,
    });
  });

  app.get('/api/mp/rooms', (_req, res) => {
    const list = Array.from(rooms.values())
      .filter((r) => r.isPublic && r.status !== 'finished')
      .sort((a, b) => b.updatedAt - a.updatedAt)
      .slice(0, 20)
      .map((r) => {
        const host = r.players.get(r.hostId);
        return {
          code: r.code,
          certCode: r.certCode,
          mode: r.mode,
          status: r.status,
          hostName: host?.name || 'Comandante',
          playerCount: r.players.size,
          waveCount: r.waveCount,
          timeLimitSec: r.timeLimitSec,
          createdAt: r.createdAt,
        };
      });
    res.json({ rooms: list });
  });

  app.post('/api/mp/rooms', (req, res) => {
    try {
      const body = req.body as {
        hostName?: string;
        avatar?: string;
        mode?: MpMode;
        waveCount?: number;
        timeLimitSec?: number;
        certId?: string;
        isPublic?: boolean;
      };
      const hostName = (body.hostName || 'Comandante').trim().slice(0, 28) || 'Comandante';
      const avatar = (body.avatar || '🛡️').slice(0, 8);
      const mode: MpMode = body.mode === 'coop' ? 'coop' : 'pvp';
      const certId = (body.certId || 'gail').toLowerCase();
      const pack = loadPack(certId);
      const rawWaves = Number(body.waveCount || 10);
      const waveCount = Math.min(pack.questions.length, Math.max(5, rawWaves));
      const timeLimitSec = Math.min(90, Math.max(15, Number(body.timeLimitSec || 45)));
      const code = genRoomCode(pack.certCode);
      const playerId = `p_${crypto.randomBytes(4).toString('hex')}`;
      const playerToken = crypto.randomBytes(12).toString('hex');

      const host: MpPlayer = {
        id: playerId,
        token: playerToken,
        name: hostName,
        avatar,
        isHost: true,
        xp: 0,
        correctCount: 0,
        answeredCount: 0,
        streak: 0,
        bestStreak: 0,
        castleHp: 100,
        totalTimeMs: 0,
        answersByWave: {},
        joinedAt: Date.now(),
        lastSeenAt: Date.now(),
      };

      const waveIds = pickBalancedWaveIds(pack, waveCount);
      const bossMaxHp = waveCount * 100;
      const room: MpRoom = {
        code,
        certId,
        certCode: pack.certCode,
        examVersion: pack.examVersion,
        mode,
        isPublic: body.isPublic !== false,
        status: 'waiting',
        hostId: playerId,
        waveIds,
        waveCount: waveIds.length,
        timeLimitSec,
        currentWaveIdx: 0,
        waveStartedAt: null,
        wavePhase: 'question',
        bossHp: bossMaxHp,
        bossMaxHp,
        players: new Map([[playerId, host]]),
        feed: [],
        createdAt: Date.now(),
        updatedAt: Date.now(),
        sseClients: new Set(),
        waveTimer: null,
      };

      pushFeed(
        room,
        'join',
        `🏰 ${hostName} fundou a sala ${code} (${mode === 'coop' ? 'Co-op Cerco em Equipe' : 'PvP Duelo de Castelos'} · ${waveCount} ondas).`
      );
      rooms.set(code, room);
      res.status(201).json({ room: serializeRoom(room), playerId, playerToken });
    } catch (err) {
      console.error('MP create room error:', err);
      res.status(500).json({ error: 'Falha ao criar sala multiplayer.' });
    }
  });

  app.post('/api/mp/rooms/:code/join', (req, res) => {
    const code = req.params.code.trim().toUpperCase();
    const room = rooms.get(code);
    if (!room) {
      res.status(404).json({ error: `Sala ${code} não encontrada.` });
      return;
    }
    if (room.players.size >= 30) {
      res.status(409).json({ error: 'Sala lotada (máximo 30 comandantes).' });
      return;
    }
    if (room.status === 'finished') {
      res.status(409).json({ error: 'Esta partida já foi encerrada. Peça revanche ao anfitrião!' });
      return;
    }

    const body = req.body as { playerName?: string; avatar?: string };
    const playerName = (body.playerName || 'Aliado').trim().slice(0, 28) || 'Aliado';
    const avatar = (body.avatar || '⚔️').slice(0, 8);
    const playerId = `p_${crypto.randomBytes(4).toString('hex')}`;
    const playerToken = crypto.randomBytes(12).toString('hex');

    const player: MpPlayer = {
      id: playerId,
      token: playerToken,
      name: playerName,
      avatar,
      isHost: false,
      xp: 0,
      correctCount: 0,
      answeredCount: 0,
      streak: 0,
      bestStreak: 0,
      castleHp: 100,
      totalTimeMs: 0,
      answersByWave: {},
      joinedAt: Date.now(),
      lastSeenAt: Date.now(),
    };

    room.players.set(playerId, player);
    if (room.mode === 'coop' && room.status === 'waiting') {
      room.bossMaxHp = room.waveCount * 100 * Math.max(1, room.players.size);
      room.bossHp = room.bossMaxHp;
    }
    pushFeed(room, 'join', `🎺 ${avatar} ${playerName} entrou na sala!`);
    broadcastRoom(room);
    res.json({ room: serializeRoom(room), playerId, playerToken });
  });

  app.get('/api/mp/rooms/:code', (req, res) => {
    const code = req.params.code.trim().toUpperCase();
    const room = rooms.get(code);
    if (!room) {
      res.status(404).json({ error: `Sala ${code} não encontrada.` });
      return;
    }
    res.json({ room: serializeRoom(room) });
  });

  app.get('/api/mp/rooms/:code/stream', (req, res) => {
    const code = req.params.code.trim().toUpperCase();
    const room = rooms.get(code);
    if (!room) {
      res.status(404).json({ error: `Sala ${code} não encontrada.` });
      return;
    }

    res.setHeader('Content-Type', 'text/event-stream; charset=utf-8');
    res.setHeader('Cache-Control', 'no-cache, no-transform');
    res.setHeader('Connection', 'keep-alive');
    res.setHeader('X-Accel-Buffering', 'no');
    res.flushHeaders?.();

    room.sseClients.add(res);
    res.write(`event: room_state\ndata: ${JSON.stringify(serializeRoom(room))}\n\n`);

    const hb = setInterval(() => {
      try {
        res.write(': ping\n\n');
      } catch {
        clearInterval(hb);
        room.sseClients.delete(res);
      }
    }, 20000);

    req.on('close', () => {
      clearInterval(hb);
      room.sseClients.delete(res);
    });
  });

  app.post('/api/mp/rooms/:code/start', (req, res) => {
    const code = req.params.code.trim().toUpperCase();
    const room = rooms.get(code);
    if (!room) {
      res.status(404).json({ error: `Sala ${code} não encontrada.` });
      return;
    }
    const { playerId, playerToken } = req.body as { playerId?: string; playerToken?: string };
    const host = room.players.get(room.hostId);
    if (!host || host.id !== playerId || (playerToken && host.token !== playerToken)) {
      res.status(403).json({ error: 'Apenas o anfitrião pode iniciar a batalha.' });
      return;
    }
    if (room.status !== 'waiting') {
      res.json({ room: serializeRoom(room) });
      return;
    }

    room.status = 'playing';
    room.currentWaveIdx = 0;
    room.wavePhase = 'question';
    room.waveStartedAt = Date.now();
    if (room.mode === 'coop') {
      room.bossMaxHp = room.waveCount * 100 * Math.max(1, room.players.size);
      room.bossHp = room.bossMaxHp;
    }
    pushFeed(room, 'start', `⚔️ BATALHA INICIADA! ${room.players.size} comandante(s) em campo — Onda 1/${room.waveCount}!`);
    scheduleWaveTimeout(room);
    broadcastRoom(room);
    res.json({ room: serializeRoom(room) });
  });

  app.post('/api/mp/rooms/:code/answer', (req, res) => {
    const code = req.params.code.trim().toUpperCase();
    const room = rooms.get(code);
    if (!room) {
      res.status(404).json({ error: `Sala ${code} não encontrada.` });
      return;
    }
    if (room.status !== 'playing') {
      res.status(409).json({ error: 'A partida não está em andamento.' });
      return;
    }

    const { playerId, playerToken, selectedIds, overclock } = req.body as {
      playerId?: string;
      playerToken?: string;
      selectedIds?: string[];
      overclock?: boolean;
    };
    const player = playerId ? room.players.get(playerId) : undefined;
    if (!player || (playerToken && player.token !== playerToken)) {
      res.status(403).json({ error: 'Jogador inválido nesta sala.' });
      return;
    }

    const waveIdx = room.currentWaveIdx;
    if (player.answersByWave[waveIdx]) {
      res.json({ answer: player.answersByWave[waveIdx], room: serializeRoom(room) });
      return;
    }

    const pack = loadPack(room.certId);
    const qId = room.waveIds[waveIdx];
    const q = pack.questions.find((item) => item.id === qId);
    if (!q) {
      res.status(500).json({ error: `Questão ${qId} não encontrada no pacote.` });
      return;
    }

    const chosen = Array.isArray(selectedIds) ? [...new Set(selectedIds)].sort() : [];
    const correctIds = q.opts.filter((o) => o.ok).map((o) => o.id).sort();
    const isOk =
      chosen.length === correctIds.length && chosen.every((id, i) => id === correctIds[i]);

    const now = Date.now();
    const elapsedMs = Math.max(400, now - (room.waveStartedAt || now));
    const elapsedSec = elapsedMs / 1000;
    const speedRatio = Math.max(0, 1 - elapsedSec / room.timeLimitSec);
    const speedBonus = isOk ? Math.round(120 * speedRatio) : 0;
    const isOver = Boolean(overclock);

    let xpEarned = 0;
    let bossDmg = 0;
    if (isOk) {
      player.correctCount += 1;
      player.streak += 1;
      player.bestStreak = Math.max(player.bestStreak, player.streak);
      const baseXp = isOver ? 320 : 200;
      const streakBonus = Math.min(150, (player.streak - 1) * 30);
      xpEarned = baseXp + speedBonus + streakBonus;
      player.xp += xpEarned;
      player.castleHp = Math.min(100, player.castleHp + 4);
      if (room.mode === 'coop') {
        bossDmg = isOver ? 145 : 105;
        room.bossHp = Math.max(0, room.bossHp - bossDmg);
      }
      pushFeed(
        room,
        'hit',
        room.mode === 'coop'
          ? `⚔️ ${player.avatar} ${player.name} acertou em ${elapsedSec.toFixed(1)}s (+${xpEarned} XP · -${bossDmg} HP no Chefe)!`
          : `⚔️ ${player.avatar} ${player.name} acertou em ${elapsedSec.toFixed(1)}s (+${xpEarned} XP · 🔥${player.streak}x)!`
      );
    } else {
      player.streak = 0;
      const dmg = isOver ? 26 : 14;
      player.castleHp = Math.max(0, player.castleHp - dmg);
      pushFeed(room, 'miss', `🛡️ ${player.avatar} ${player.name} sofreu cerco na Onda ${waveIdx + 1} (-${dmg} Muralha).`);
    }

    player.answeredCount += 1;
    player.totalTimeMs += elapsedMs;
    player.lastSeenAt = now;

    const record: MpWaveAnswer = {
      waveIdx,
      qId,
      sectionNumber: q.sectionNumber,
      selectedIds: chosen,
      ok: isOk,
      overclock: isOver,
      elapsedMs,
      xpEarned,
      speedBonus,
      bossDmg,
      answeredAt: now,
    };
    player.answersByWave[waveIdx] = record;

    // Check if every player answered this wave -> move to review phase immediately!
    const allDone = Array.from(room.players.values()).every((p) => Boolean(p.answersByWave[waveIdx]));
    if (allDone && room.wavePhase === 'question') {
      clearWaveTimer(room);
      room.wavePhase = 'review';
    }

    broadcastRoom(room);
    res.json({ answer: record, room: serializeRoom(room) });
  });

  app.post('/api/mp/rooms/:code/next', (req, res) => {
    const code = req.params.code.trim().toUpperCase();
    const room = rooms.get(code);
    if (!room) {
      res.status(404).json({ error: `Sala ${code} não encontrada.` });
      return;
    }
    const { playerId, playerToken } = req.body as { playerId?: string; playerToken?: string };
    const host = room.players.get(room.hostId);
    if (!host || host.id !== playerId || (playerToken && host.token !== playerToken)) {
      res.status(403).json({ error: 'Apenas o anfitrião pode avançar a onda.' });
      return;
    }
    advanceWave(room);
    res.json({ room: serializeRoom(room) });
  });

  app.post('/api/mp/rooms/:code/rematch', (req, res) => {
    const code = req.params.code.trim().toUpperCase();
    const room = rooms.get(code);
    if (!room) {
      res.status(404).json({ error: `Sala ${code} não encontrada.` });
      return;
    }
    const { playerId, playerToken } = req.body as { playerId?: string; playerToken?: string };
    const host = room.players.get(room.hostId);
    if (!host || host.id !== playerId || (playerToken && host.token !== playerToken)) {
      res.status(403).json({ error: 'Apenas o anfitrião pode iniciar a revanche.' });
      return;
    }
    const pack = loadPack(room.certId);
    const prevSet = new Set(room.waveIds);
    room.waveIds = pickBalancedWaveIds(pack, room.waveCount, prevSet);
    room.status = 'playing';
    room.currentWaveIdx = 0;
    room.wavePhase = 'question';
    room.waveStartedAt = Date.now();
    room.bossMaxHp = room.waveCount * 100 * Math.max(1, room.players.size);
    room.bossHp = room.bossMaxHp;
    for (const p of room.players.values()) {
      p.xp = 0;
      p.correctCount = 0;
      p.answeredCount = 0;
      p.streak = 0;
      p.bestStreak = 0;
      p.castleHp = 100;
      p.totalTimeMs = 0;
      p.answersByWave = {};
    }
    pushFeed(room, 'start', `🔁 REVANCHE INICIADA com ${room.waveCount} novas questões inéditas!`);
    scheduleWaveTimeout(room);
    broadcastRoom(room);
    res.json({ room: serializeRoom(room) });
  });
}
