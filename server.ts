import 'dotenv/config';
import express from 'express';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { createServer as createViteServer } from 'vite';
import { GoogleGenAI } from '@google/genai';
import { MsEdgeTTS, OUTPUT_FORMAT } from 'msedge-tts';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Official selected voice from Google Cloud Chirp 3 HD / Gemini TTS catalog (kept internal, not shown in UI)
const OFFICIAL_MASTER_VOICE = 'Schedar';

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

// Team Leaderboard & Official Certificates persistent store
interface OfficialCertificateData {
  fileName: string;
  mimeType: string;
  fileDataUrl: string;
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
  hasOfficialCertificate: boolean;
  officialCertificate?: OfficialCertificateData | null;
  updatedAt: number;
}

const TEAM_DATA_DIR = path.join(__dirname, 'data');
const TEAM_DATA_FILE = path.join(TEAM_DATA_DIR, 'team_leaderboard.json');

function loadTeamMembersFromDisk(): TeamMemberEntry[] {
  try {
    if (!fs.existsSync(TEAM_DATA_FILE)) {
      return [];
    }
    const raw = fs.readFileSync(TEAM_DATA_FILE, 'utf-8');
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

function saveTeamMembersToDisk(members: TeamMemberEntry[]): void {
  try {
    if (!fs.existsSync(TEAM_DATA_DIR)) {
      fs.mkdirSync(TEAM_DATA_DIR, { recursive: true });
    }
    fs.writeFileSync(TEAM_DATA_FILE, JSON.stringify(members, null, 2), 'utf-8');
  } catch {
    // Ignore disk write errors
  }
}

function getSortedTeamMembers(members: TeamMemberEntry[]): TeamMemberEntry[] {
  return [...members].sort((a, b) => {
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
    }, 10000);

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

  // 1. Instant 0ms pre-warmed 24kHz neural audio from RAM (addresses all players universally as "Comandante")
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

  // 2. Secondary: Google Chirp 3 HD / Gemini TTS if GEMINI_API_KEY is configured for custom text
  const client = getTtsAiClient();
  if (client) {
    try {
      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash-lite-tts',
        contents: [
          {
            role: 'user',
            parts: [
              {
                text: text.trim(),
                speechMetadata: {
                  style:
                    'Balanced, warm, articulate and wise RPG Grand Master mentor speaking natural Brazilian Portuguese with clear cadence',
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

  // 3. Fast live synthesis fallback for any custom text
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
  const PORT = 3000;

  app.use(express.json({ limit: '15mb' }));

  // Direct synchronous GET audio stream endpoint with byte-range support for HTMLAudioElement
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

  // Team Leaderboard & Official Certificate Endpoints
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
        officialCertificate,
      } = req.body as Partial<TeamMemberEntry>;

      if (!playerId || !playerName || !playerName.trim()) {
        res.status(400).json({ error: 'playerId e playerName são obrigatórios.' });
        return;
      }

      const cleanName = playerName.trim();
      const members = loadTeamMembersFromDisk();
      const existingIdx = members.findIndex((m) => m.playerId === playerId);
      const existing = existingIdx >= 0 ? members[existingIdx] : null;

      const mergedIsMestre = Boolean(isMestreGail || existing?.isMestreGail);
      const mergedCert =
        officialCertificate !== undefined
          ? officialCertificate
          : existing?.officialCertificate ?? null;

      const record: TeamMemberEntry = {
        playerId,
        playerName: cleanName,
        teamRole: (teamRole || existing?.teamRole || 'Equipe Google Cloud').trim(),
        avatarId: avatarId || existing?.avatarId || 'paladino_neural',
        rankTitle: mergedIsMestre
          ? `Mestre GAIL ${cleanName}`
          : `Comandante ${cleanName}`,
        isMestreGail: mergedIsMestre,
        highestWeightedScore: Math.max(
          Number(highestWeightedScore || 0),
          existing?.highestWeightedScore || 0
        ),
        bestXpScore: Math.max(
          Number(bestXpScore || 0),
          existing?.bestXpScore || 0
        ),
        conqueredIslandsCount: Math.max(
          Number(conqueredIslandsCount || 0),
          existing?.conqueredIslandsCount || 0
        ),
        masteredQuestionsCount: Math.max(
          Number(masteredQuestionsCount || 0),
          existing?.masteredQuestionsCount || 0
        ),
        hasOfficialCertificate: Boolean(mergedCert && mergedCert.fileDataUrl),
        officialCertificate: mergedCert,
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

      const members = loadTeamMembersFromDisk();
      const idx = members.findIndex((m) => m.playerId === playerId);
      if (idx >= 0) {
        members[idx] = {
          ...members[idx],
          hasOfficialCertificate: Boolean(officialCertificate.fileDataUrl),
          officialCertificate,
          updatedAt: Date.now(),
        };
        saveTeamMembersToDisk(members);
      }

      res.json({ members: getSortedTeamMembers(members) });
    } catch {
      res.status(500).json({ error: 'Erro ao salvar certificado oficial.' });
    }
  });

  app.delete('/api/team/:playerId', (req, res) => {
    try {
      const { playerId } = req.params;
      const members = loadTeamMembersFromDisk().filter(
        (m) => m.playerId !== playerId
      );
      saveTeamMembersToDisk(members);
      res.json({ members: getSortedTeamMembers(members) });
    } catch {
      res.status(500).json({ error: 'Erro ao remover perfil.' });
    }
  });

  if (process.env.NODE_ENV !== 'production') {
    const vite = await createViteServer({
      server: { middlewareMode: true },
      appType: 'spa',
    });
    app.use(vite.middlewares);
  } else {
    const distPath = path.join(__dirname, 'dist');
    app.use(express.static(distPath));
    app.get('*', (_req, res) => {
      res.sendFile(path.join(distPath, 'index.html'));
    });
  }

  app.listen(PORT, '0.0.0.0', () => {
    console.log(`GAIL Quest server running on http://localhost:${PORT}`);
  });
}

startServer();
