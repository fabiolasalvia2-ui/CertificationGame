import 'dotenv/config';
import express from 'express';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { createServer as createViteServer } from 'vite';
import { GoogleGenAI } from '@google/genai';
import { MsEdgeTTS, OUTPUT_FORMAT } from 'msedge-tts';
import { mountMultiplayerRoutes } from './server/multiplayerRooms';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Official selected voice from Google Gemini 3.8 Flash TTS catalog (kept internal, not shown in UI)
const OFFICIAL_MASTER_VOICE = 'Orus';

let cachedApiKey: string | undefined;
let ttsAiClient: GoogleGenAI | null = null;

function getTtsAiClient(): GoogleGenAI | null {
  const currentKey = process.env.GEMINI_API_KEY?.trim();
  if (!currentKey || currentKey === 'MY_GEMINI_API_KEY') {
    return null;
  }
  if (!ttsAiClient || cachedApiKey !== currentKey) {
    cachedApiKey = currentKey;
    ttsAiClient = new GoogleGenAI({
      apiKey: currentKey,
      apiVersion: 'v1beta',
      httpOptions: {
        headers: {
          'User-Agent': 'aistudio-build',
        },
      },
    });
  }
  return ttsAiClient;
}

const ttsCache = new Map<
  string,
  { audioBuffer: Buffer; mimeType: string; engineLabel: string }
>();

// Load pre-generated 24kHz high-definition slide narrations from disk into RAM at startup
const prewarmedSlideAudio = new Map<string, Buffer>();

function loadPrewarmedSlideAudio(): void {
  const audioDir = path.join(__dirname, 'public', 'audio', 'schedar');
  if (!fs.existsSync(audioDir)) return;
  try {
    const files = fs.readdirSync(audioDir);
    for (const file of files) {
      if (file.endsWith('.mp3')) {
        const slideId = file.replace(/\.mp3$/, '');
        const buf = fs.readFileSync(path.join(audioDir, file));
        if (buf.length > 0) {
          prewarmedSlideAudio.set(slideId, buf);
        }
      }
    }
    console.log(
      `Loaded ${prewarmedSlideAudio.size} pre-warmed Mestre Orion briefings into memory.`
    );
  } catch {
    // Ignore read errors
  }
}

loadPrewarmedSlideAudio();

// Persistent Playtest Data Stores (atomic writes + separated heavy certificate files)
interface OfficialCertificateData {
  fileName: string;
  mimeType: string;
  fileDataUrl?: string;
  hasFile?: boolean;
  credentialUrl?: string;
  examPassDate?: string;
  uploadedAt: number;
}

interface TeamMemberEntry {
  playerId: string;
  playerName: string;
  teamRole: string;
  avatarId?: string;
  rankTitle: string;
  isMestreGail: boolean;
  highestWeightedScore: number;
  bestXpScore: number;
  conqueredIslandsCount: number;
  masteredQuestionsCount: number;
  dailyStreak?: number;
  hasOfficialCertificate: boolean;
  officialCertificate?: OfficialCertificateData | null;
  updatedAt: number;
}

interface DailyRaidRecord {
  playerId: string;
  playerName: string;
  avatarId?: string;
  dateKey: string;
  correctCount: number;
  totalCount: number;
  score: number;
  warRoomAvg: number;
  totalTimeSec: number;
  submittedAt: number;
}

interface BetaFeedbackRecord {
  id: string;
  playerId: string;
  playerName: string;
  category: 'bug' | 'jogabilidade' | 'ui_audio' | 'conteudo';
  message: string;
  screen: string;
  mode?: string;
  questionId?: string;
  createdAt: number;
}

interface QuestionTelemetryRecord {
  questionId: string;
  category: string;
  attempts: number;
  misses: number;
  totalTimeMs: number;
}

const DATA_DIR = path.join(__dirname, 'data');
const CERT_DIR = path.join(DATA_DIR, 'certificates');
const TEAM_DATA_FILE = path.join(DATA_DIR, 'team_leaderboard.json');
const DAILY_DATA_FILE = path.join(DATA_DIR, 'daily_raid.json');
const FEEDBACK_DATA_FILE = path.join(DATA_DIR, 'beta_feedback.json');
const TELEMETRY_DATA_FILE = path.join(DATA_DIR, 'beta_telemetry.json');

function ensureDir(dirPath: string): void {
  if (!fs.existsSync(dirPath)) {
    fs.mkdirSync(dirPath, { recursive: true });
  }
}

function readJsonFile<T>(filePath: string, fallback: T): T {
  try {
    if (!fs.existsSync(filePath)) return fallback;
    const raw = fs.readFileSync(filePath, 'utf-8');
    return JSON.parse(raw) as T;
  } catch {
    return fallback;
  }
}

function writeJsonAtomic(filePath: string, data: unknown): void {
  try {
    ensureDir(path.dirname(filePath));
    const tmpPath = `${filePath}.${process.pid}.${Date.now()}.tmp`;
    fs.writeFileSync(tmpPath, JSON.stringify(data, null, 2), 'utf-8');
    fs.renameSync(tmpPath, filePath);
  } catch {
    // Ignore disk write errors
  }
}

function safePlayerFileName(playerId: string): string {
  return playerId.replace(/[^a-zA-Z0-9_-]/g, '_').slice(0, 80);
}

function sanitizeUrl(raw?: string): string | undefined {
  if (!raw || typeof raw !== 'string') return undefined;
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

function stripCertBinary(
  cert?: OfficialCertificateData | null
): OfficialCertificateData | null {
  if (!cert) return null;
  return {
    fileName: cert.fileName,
    mimeType: cert.mimeType,
    hasFile: Boolean(cert.hasFile || (cert.fileDataUrl && cert.fileDataUrl.startsWith('data:'))),
    credentialUrl: sanitizeUrl(cert.credentialUrl),
    examPassDate: cert.examPassDate,
    uploadedAt: cert.uploadedAt,
  };
}

function loadTeamMembersFromDisk(): TeamMemberEntry[] {
  const parsed = readJsonFile<TeamMemberEntry[]>(TEAM_DATA_FILE, []);
  return Array.isArray(parsed) ? parsed : [];
}

function saveTeamMembersToDisk(members: TeamMemberEntry[]): void {
  const lightMembers = members.map((m) => ({
    ...m,
    officialCertificate: stripCertBinary(m.officialCertificate),
  }));
  writeJsonAtomic(TEAM_DATA_FILE, lightMembers);
}

function getSortedTeamMembers(members: TeamMemberEntry[]): TeamMemberEntry[] {
  return [...members]
    .map((m) => ({
      ...m,
      officialCertificate: stripCertBinary(m.officialCertificate),
    }))
    .sort((a, b) => {
      if (b.hasOfficialCertificate !== a.hasOfficialCertificate) {
        return b.hasOfficialCertificate ? 1 : -1;
      }
      if (b.isMestreGail !== a.isMestreGail) {
        return b.isMestreGail ? 1 : -1;
      }
      if (b.highestWeightedScore !== a.highestWeightedScore) {
        return b.highestWeightedScore - a.highestWeightedScore;
      }
      return b.bestXpScore - a.bestXpScore;
    });
}

function ensureWavBuffer(base64Data: string): Buffer {
  const buf = Buffer.from(base64Data, 'base64');
  if (
    buf.length >= 4 &&
    buf[0] === 0x52 &&
    buf[1] === 0x49 &&
    buf[2] === 0x46 &&
    buf[3] === 0x46
  ) {
    return buf;
  }

  const sampleRate = 24000;
  const numChannels = 1;
  const bitsPerSample = 16;
  const byteRate = (sampleRate * numChannels * bitsPerSample) / 8;
  const blockAlign = (numChannels * bitsPerSample) / 8;
  const dataSize = buf.length;
  const header = Buffer.alloc(44);

  header.write('RIFF', 0);
  header.writeUInt32LE(36 + dataSize, 4);
  header.write('WAVE', 8);
  header.write('fmt ', 12);
  header.writeUInt32LE(16, 16);
  header.writeUInt16LE(1, 20);
  header.writeUInt16LE(numChannels, 22);
  header.writeUInt32LE(sampleRate, 24);
  header.writeUInt32LE(byteRate, 28);
  header.writeUInt16LE(blockAlign, 32);
  header.writeUInt16LE(bitsPerSample, 34);
  header.write('data', 36);
  header.writeUInt32LE(dataSize, 40);

  return Buffer.concat([header, buf]);
}

async function synthesizeFastPtBrNeuralMp3(text: string): Promise<Buffer> {
  const tts = new MsEdgeTTS();
  await tts.setMetadata(
    'pt-BR-AntonioNeural',
    OUTPUT_FORMAT.AUDIO_24KHZ_48KBITRATE_MONO_MP3
  );

  return new Promise<Buffer>((resolve, reject) => {
    const chunks: Buffer[] = [];
    let settled = false;

    const timeout = setTimeout(() => {
      if (!settled) {
        settled = true;
        try {
          tts.close();
        } catch {
          // Ignore
        }
        reject(new Error('Tempo limite excedido na síntese neural.'));
      }
    }, 8000);

    try {
      const { audioStream } = tts.toStream(text);

      audioStream.on('data', (chunk: Buffer) => {
        chunks.push(Buffer.from(chunk));
      });

      audioStream.on('end', () => {
        if (settled) return;
        settled = true;
        clearTimeout(timeout);
        try {
          tts.close();
        } catch {
          // Ignore
        }
        const total = Buffer.concat(chunks);
        if (total.length === 0) {
          reject(new Error('Stream neural retornou vazio.'));
        } else {
          resolve(total);
        }
      });

      audioStream.on('error', (err: Error) => {
        if (settled) return;
        settled = true;
        clearTimeout(timeout);
        try {
          tts.close();
        } catch {
          // Ignore
        }
        reject(err);
      });
    } catch (err) {
      if (!settled) {
        settled = true;
        clearTimeout(timeout);
        reject(err);
      }
    }
  });
}

function extractSlideId(cacheKey?: string, explicitSlideId?: string): string {
  if (explicitSlideId && prewarmedSlideAudio.has(explicitSlideId)) {
    return explicitSlideId;
  }
  if (cacheKey) {
    if (prewarmedSlideAudio.has(cacheKey)) {
      return cacheKey;
    }
    const parts = cacheKey.split(':');
    const candidate = parts[parts.length - 1];
    if (candidate && prewarmedSlideAudio.has(candidate)) {
      return candidate;
    }
  }
  return '';
}

async function generateMasterAudio(
  text: string,
  cacheKey?: string,
  slideId?: string
): Promise<{ audioBuffer: Buffer; mimeType: string; engineLabel: string }> {
  const resolvedSlideId = extractSlideId(cacheKey, slideId);
  const fullCacheKey = `master_voice:${resolvedSlideId || cacheKey || text.slice(0, 140)}`;
  const cached = ttsCache.get(fullCacheKey);
  if (cached) {
    return cached;
  }

  // 1. Instant 0ms pre-warmed 24kHz neural audio from RAM
  if (resolvedSlideId && prewarmedSlideAudio.has(resolvedSlideId)) {
    const prewarmedBuf = prewarmedSlideAudio.get(resolvedSlideId)!;
    const payload = {
      audioBuffer: prewarmedBuf,
      mimeType: 'audio/mpeg',
      engineLabel: 'Voz do Mestre Orion (pt-BR)',
    };
    ttsCache.set(fullCacheKey, payload);
    return payload;
  }

  // 2. Secondary: Google Chirp 3 HD / Gemini TTS if GEMINI_API_KEY is configured
  const client = getTtsAiClient();
  if (client) {
    try {
      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash-tts',
        contents: [
          {
            role: 'user',
            parts: [
              {
                text: text.trim(),
                speechMetadata: {
                  style:
                    'Narrador épico de jogo de estratégia medieval como Age of Empires falando português do Brasil natural e expressivo, voz grave, calorosa e cinematográfica, com pausas dramáticas curtas',
                },
              },
            ],
          },
        ],
        config: {
          responseModalities: ['AUDIO'],
          speechConfig: {
            voiceConfig: {
              prebuiltVoiceConfig: { voiceName: OFFICIAL_MASTER_VOICE },
            },
          },
        },
      });

      const rawBase64 =
        response.candidates?.[0]?.content?.parts?.[0]?.inlineData?.data;
      if (rawBase64) {
        const wavBuf = ensureWavBuffer(rawBase64);
        const payload = {
          audioBuffer: wavBuf,
          mimeType: 'audio/wav',
          engineLabel: 'Voz do Mestre Orion (pt-BR)',
        };
        ttsCache.set(fullCacheKey, payload);
        return payload;
      }
    } catch {
      // Fall through to live neural synthesis
    }
  }

  // 3. Fast live neural synthesis fallback for spoken Exam Memory Pills
  const mp3Buffer = await synthesizeFastPtBrNeuralMp3(text.trim());
  const payload = {
    audioBuffer: mp3Buffer,
    mimeType: 'audio/mpeg',
    engineLabel: 'Voz do Mestre Orion (pt-BR)',
  };
  ttsCache.set(fullCacheKey, payload);
  return payload;
}

async function startServer() {
  const app = express();
  const PORT = Number(process.env.PORT) || 3000;

  app.use(express.json({ limit: '15mb' }));

  // Serve project artwork and public assets reliably in both dev and production
  app.use('/src/assets', express.static(path.join(__dirname, 'src', 'assets')));
  app.use(express.static(path.join(__dirname, 'public')));
  app.get('/favicon.ico', (_req, res) => {
    const svgIcon = path.join(__dirname, 'public', 'favicon.svg');
    if (fs.existsSync(svgIcon)) {
      res.type('image/svg+xml').sendFile(svgIcon);
    } else {
      res.status(204).end();
    }
  });

  // Direct GET audio stream endpoint
  app.get('/api/tts/stream', async (req, res) => {
    try {
      const text = String(req.query.text || '').trim();
      const cacheKey = String(req.query.cacheKey || '');
      const slideId = String(req.query.slideId || '');

      if (!text && !slideId && !cacheKey) {
        res.status(400).send('Missing text or slideId');
        return;
      }

      const result = await generateMasterAudio(text, cacheKey, slideId);
      const total = result.audioBuffer.length;
      const range = req.headers.range;

      res.setHeader('Content-Type', result.mimeType);
      res.setHeader('Accept-Ranges', 'bytes');
      res.setHeader('Cache-Control', 'public, max-age=3600');

      if (range) {
        const parts = range.replace(/bytes=/, '').split('-');
        const start = parseInt(parts[0], 10);
        const end = parts[1] ? parseInt(parts[1], 10) : total - 1;
        if (!Number.isNaN(start) && !Number.isNaN(end) && start < total) {
          const chunksize = end - start + 1;
          res.status(206);
          res.setHeader('Content-Range', `bytes ${start}-${end}/${total}`);
          res.setHeader('Content-Length', String(chunksize));
          res.send(result.audioBuffer.subarray(start, end + 1));
          return;
        }
      }

      res.setHeader('Content-Length', String(total));
      res.status(200).send(result.audioBuffer);
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : 'TTS stream error';
      res.status(500).send(msg);
    }
  });

  app.post('/api/tts/master', async (req, res) => {
    try {
      const { text, cacheKey, slideId } = req.body as {
        text?: string;
        cacheKey?: string;
        slideId?: string;
      };

      if ((!text || typeof text !== 'string' || !text.trim()) && !slideId) {
        res.status(400).json({ error: 'Texto para narração é obrigatório.' });
        return;
      }

      const result = await generateMasterAudio(text || '', cacheKey, slideId);

      res.json({
        audioBase64: result.audioBuffer.toString('base64'),
        mimeType: result.mimeType,
        engineLabel: result.engineLabel,
      });
    } catch (error: unknown) {
      const errMessage =
        error instanceof Error ? error.message : 'Erro ao sintetizar voz do Mestre Orion';
      res.status(500).json({
        code: 'TTS_ERROR',
        error: errMessage,
      });
    }
  });

  // Team Leaderboard & On-Demand Certificates
  app.get('/api/team', (_req, res) => {
    const members = getSortedTeamMembers(loadTeamMembersFromDisk());
    res.json({ members });
  });

  app.post('/api/team/sync', (req, res) => {
    try {
      const {
        playerId,
        playerName,
        teamRole,
        avatarId,
        isMestreGail,
        highestWeightedScore,
        bestXpScore,
        conqueredIslandsCount,
        masteredQuestionsCount,
        dailyStreak,
      } = req.body as Partial<TeamMemberEntry>;

      if (!playerId || !playerName || !playerName.trim()) {
        res.status(400).json({ error: 'playerId e playerName são obrigatórios.' });
        return;
      }

      const cleanName = playerName.trim().slice(0, 40);
      const members = loadTeamMembersFromDisk();
      const existingIdx = members.findIndex((m) => m.playerId === playerId);
      const existing = existingIdx >= 0 ? members[existingIdx] : null;

      const mergedIsMestre = Boolean(isMestreGail || existing?.isMestreGail);
      const existingCert = existing?.officialCertificate ?? null;

      const record: TeamMemberEntry = {
        playerId,
        playerName: cleanName,
        teamRole: (teamRole || existing?.teamRole || 'Equipe Google Cloud')
          .trim()
          .slice(0, 45),
        avatarId: avatarId || existing?.avatarId || 'paladino_neural',
        rankTitle: mergedIsMestre
          ? `Mestre GAIL ${cleanName}`
          : `Comandante ${cleanName}`,
        isMestreGail: mergedIsMestre,
        highestWeightedScore: Math.max(
          Number(highestWeightedScore || 0),
          existing?.highestWeightedScore || 0
        ),
        bestXpScore: Math.max(Number(bestXpScore || 0), existing?.bestXpScore || 0),
        conqueredIslandsCount: Math.max(
          Number(conqueredIslandsCount || 0),
          existing?.conqueredIslandsCount || 0
        ),
        masteredQuestionsCount: Math.max(
          Number(masteredQuestionsCount || 0),
          existing?.masteredQuestionsCount || 0
        ),
        dailyStreak: Math.max(Number(dailyStreak || 0), existing?.dailyStreak || 0),
        hasOfficialCertificate: Boolean(
          existingCert && (existingCert.hasFile || existingCert.credentialUrl)
        ),
        officialCertificate: existingCert,
        updatedAt: Date.now(),
      };

      if (existingIdx >= 0) {
        members[existingIdx] = record;
      } else {
        members.push(record);
      }

      saveTeamMembersToDisk(members);
      res.json({ members: getSortedTeamMembers(members) });
    } catch {
      res.status(500).json({ error: 'Erro ao sincronizar perfil na equipe.' });
    }
  });

  app.post('/api/team/certificate', (req, res) => {
    try {
      const { playerId, officialCertificate } = req.body as {
        playerId?: string;
        officialCertificate?: OfficialCertificateData;
      };

      if (!playerId || !officialCertificate) {
        res.status(400).json({ error: 'Dados do certificado inválidos.' });
        return;
      }

      const safeUrl = sanitizeUrl(officialCertificate.credentialUrl);
      const certFilePath = path.join(CERT_DIR, `${safePlayerFileName(playerId)}.json`);

      // Store binary dataUrl separately so team_leaderboard.json stays tiny
      if (officialCertificate.fileDataUrl?.startsWith('data:')) {
        writeJsonAtomic(certFilePath, {
          fileName: officialCertificate.fileName,
          mimeType: officialCertificate.mimeType,
          fileDataUrl: officialCertificate.fileDataUrl,
          hasFile: true,
          credentialUrl: safeUrl,
          examPassDate: officialCertificate.examPassDate,
          uploadedAt: officialCertificate.uploadedAt || Date.now(),
        });
      }

      const lightCert = stripCertBinary({
        ...officialCertificate,
        credentialUrl: safeUrl,
        hasFile: Boolean(
          officialCertificate.hasFile ||
            officialCertificate.fileDataUrl?.startsWith('data:') ||
            fs.existsSync(certFilePath)
        ),
      });

      const members = loadTeamMembersFromDisk();
      const idx = members.findIndex((m) => m.playerId === playerId);
      if (idx >= 0) {
        members[idx] = {
          ...members[idx],
          hasOfficialCertificate: Boolean(lightCert && (lightCert.hasFile || lightCert.credentialUrl)),
          officialCertificate: lightCert,
          updatedAt: Date.now(),
        };
        saveTeamMembersToDisk(members);
      }

      res.json({ members: getSortedTeamMembers(members) });
    } catch {
      res.status(500).json({ error: 'Erro ao salvar certificado oficial.' });
    }
  });

  app.get('/api/team/:playerId/certificate', (req, res) => {
    try {
      const certFilePath = path.join(
        CERT_DIR,
        `${safePlayerFileName(req.params.playerId)}.json`
      );
      if (fs.existsSync(certFilePath)) {
        const cert = readJsonFile<OfficialCertificateData | null>(certFilePath, null);
        res.json({ certificate: cert });
        return;
      }
      const member = loadTeamMembersFromDisk().find(
        (m) => m.playerId === req.params.playerId
      );
      res.json({ certificate: member?.officialCertificate ?? null });
    } catch {
      res.status(500).json({ error: 'Erro ao carregar certificado.' });
    }
  });

  app.delete('/api/team/:playerId', (req, res) => {
    try {
      const { playerId } = req.params;
      const members = loadTeamMembersFromDisk().filter((m) => m.playerId !== playerId);
      saveTeamMembersToDisk(members);
      const certFilePath = path.join(CERT_DIR, `${safePlayerFileName(playerId)}.json`);
      if (fs.existsSync(certFilePath)) {
        fs.unlinkSync(certFilePath);
      }
      res.json({ members: getSortedTeamMembers(members) });
    } catch {
      res.status(500).json({ error: 'Erro ao remover perfil.' });
    }
  });

  // Daily Raid Leaderboard Endpoints
  app.get('/api/daily', (req, res) => {
    const dateKey = String(req.query.date || new Date().toISOString().slice(0, 10));
    const all = readJsonFile<DailyRaidRecord[]>(DAILY_DATA_FILE, []);
    const entries = all
      .filter((e) => e.dateKey === dateKey)
      .sort((a, b) => {
        if (b.correctCount !== a.correctCount) return b.correctCount - a.correctCount;
        if (b.score !== a.score) return b.score - a.score;
        return a.totalTimeSec - b.totalTimeSec;
      });
    res.json({ entries });
  });

  app.post('/api/daily/submit', (req, res) => {
    try {
      const body = req.body as Partial<DailyRaidRecord>;
      if (!body.playerId || !body.dateKey) {
        res.status(400).json({ error: 'playerId e dateKey obrigatórios.' });
        return;
      }

      const all = readJsonFile<DailyRaidRecord[]>(DAILY_DATA_FILE, []);
      const record: DailyRaidRecord = {
        playerId: body.playerId,
        playerName: (body.playerName || 'Comandante').trim().slice(0, 40),
        avatarId: body.avatarId || 'paladino_neural',
        dateKey: body.dateKey,
        correctCount: Number(body.correctCount || 0),
        totalCount: Number(body.totalCount || 5),
        score: Number(body.score || 0),
        warRoomAvg: Number(body.warRoomAvg || 0),
        totalTimeSec: Math.max(1, Number(body.totalTimeSec || 60)),
        submittedAt: Date.now(),
      };

      const existingIdx = all.findIndex(
        (e) => e.playerId === record.playerId && e.dateKey === record.dateKey
      );
      if (existingIdx >= 0) {
        // Keep best daily attempt
        const prev = all[existingIdx];
        if (
          record.correctCount > prev.correctCount ||
          (record.correctCount === prev.correctCount && record.score >= prev.score)
        ) {
          all[existingIdx] = record;
        }
      } else {
        all.push(record);
      }

      writeJsonAtomic(DAILY_DATA_FILE, all);
      const entries = all
        .filter((e) => e.dateKey === record.dateKey)
        .sort((a, b) => {
          if (b.correctCount !== a.correctCount) return b.correctCount - a.correctCount;
          if (b.score !== a.score) return b.score - a.score;
          return a.totalTimeSec - b.totalTimeSec;
        });
      res.json({ entries });
    } catch {
      res.status(500).json({ error: 'Erro ao salvar resultado da Crise do Dia.' });
    }
  });

  // Beta Playtest Feedback & Telemetry Endpoints
  app.get('/api/beta/feedback', (_req, res) => {
    const items = readJsonFile<BetaFeedbackRecord[]>(FEEDBACK_DATA_FILE, []);
    res.json({ items: [...items].sort((a, b) => b.createdAt - a.createdAt) });
  });

  app.post('/api/beta/feedback', (req, res) => {
    try {
      const body = req.body as Partial<BetaFeedbackRecord>;
      if (!body.message || !body.message.trim()) {
        res.status(400).json({ error: 'Mensagem de feedback é obrigatória.' });
        return;
      }
      const items = readJsonFile<BetaFeedbackRecord[]>(FEEDBACK_DATA_FILE, []);
      const entry: BetaFeedbackRecord = {
        id: `fb_${Date.now().toString(36)}_${Math.random().toString(36).slice(2, 6)}`,
        playerId: body.playerId || 'anon',
        playerName: (body.playerName || 'Testador Beta').trim().slice(0, 40),
        category: body.category || 'jogabilidade',
        message: body.message.trim().slice(0, 1200),
        screen: body.screen || 'home',
        mode: body.mode,
        questionId: body.questionId,
        createdAt: Date.now(),
      };
      items.push(entry);
      writeJsonAtomic(FEEDBACK_DATA_FILE, items);
      res.json({ items: [...items].sort((a, b) => b.createdAt - a.createdAt) });
    } catch {
      res.status(500).json({ error: 'Erro ao registrar feedback.' });
    }
  });

  app.post('/api/beta/telemetry', (req, res) => {
    try {
      const { questionId, category, isCorrect, responseTimeMs } = req.body as {
        questionId?: string;
        category?: string;
        isCorrect?: boolean;
        responseTimeMs?: number;
      };
      if (!questionId || !category) {
        res.status(400).json({ ok: false });
        return;
      }
      const store = readJsonFile<Record<string, QuestionTelemetryRecord>>(
        TELEMETRY_DATA_FILE,
        {}
      );
      const current = store[questionId] ?? {
        questionId,
        category,
        attempts: 0,
        misses: 0,
        totalTimeMs: 0,
      };
      current.attempts += 1;
      if (!isCorrect) current.misses += 1;
      current.totalTimeMs += Math.min(180000, Math.max(200, Number(responseTimeMs || 0)));
      store[questionId] = current;
      writeJsonAtomic(TELEMETRY_DATA_FILE, store);
      res.json({ ok: true });
    } catch {
      res.status(500).json({ ok: false });
    }
  });

  app.get('/api/beta/telemetry', (_req, res) => {
    const store = readJsonFile<Record<string, QuestionTelemetryRecord>>(
      TELEMETRY_DATA_FILE,
      {}
    );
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

    const byCat = new Map<string, { attempts: number; misses: number }>();
    for (const r of list) {
      const prev = byCat.get(r.category) ?? { attempts: 0, misses: 0 };
      prev.attempts += r.attempts;
      prev.misses += r.misses;
      byCat.set(r.category, prev);
    }
    const categoryErrorRates = Array.from(byCat.entries()).map(([category, v]) => ({
      category,
      attempts: v.attempts,
      misses: v.misses,
      errorRate: v.attempts > 0 ? Math.round((v.misses / v.attempts) * 100) : 0,
    }));

    res.json({ totalAnswers, hardestQuestions, categoryErrorRates });
  });

  // Real-time Multiplayer Rooms (PvP & Co-op via REST + SSE), Intro Video & Certification Game portal
  mountMultiplayerRoutes(app);
  app.use('/video', express.static(path.join(__dirname, 'artifacts', 'video')));
  app.get(['/empires', '/empires/'], (_req, res) => {
    const empiresFile = path.join(__dirname, 'artifacts', 'gail_empires_aoe_preview.html');
    if (fs.existsSync(empiresFile)) {
      res.sendFile(empiresFile);
      return;
    }
    res.status(404).send('Build artifacts/gail_empires_aoe_preview.html not found.');
  });

  if (process.env.NODE_ENV !== 'production') {
    const vite = await createViteServer({
      server: { middlewareMode: true },
      appType: 'spa',
    });
    app.use(vite.middlewares);
  } else {
    const distPath = path.join(__dirname, 'dist');
    if (fs.existsSync(path.join(distPath, 'index.html'))) {
      app.use(express.static(distPath));
      app.get('*', (_req, res) => {
        res.sendFile(path.join(distPath, 'index.html'));
      });
    } else {
      app.get('/', (_req, res) => res.redirect('/empires'));
    }
  }

  app.listen(PORT, '0.0.0.0', () => {
    console.log(`GAIL Empires & War Room server running on http://localhost:${PORT} (Empires Multiplayer: /empires)`);
  });
}

startServer();
