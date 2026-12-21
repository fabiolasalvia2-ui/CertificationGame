// Official Voice Engine for Mestre Orion (pt-BR) + Exam Memory Audio Pills
// Uses Web Audio API + /api/tts/master (pre-warmed Schedar MP3s or neural pt-BR TTS)
// with automatic graceful fallback to browser SpeechSynthesis (pt-BR) when offline.

import { MnemonicSoundSignature, playMnemonicJingle } from './sound';

let masterAudioCtx: AudioContext | null = null;
let activeSourceNode: AudioBufferSourceNode | null = null;
let currentAnimationFrame: number | null = null;
let activePlayGeneration = 0;

interface CachedMasterAudio {
  rawBytes: Uint8Array;
  audioBuffer: AudioBuffer | null;
  blobUrl: string;
  engineLabel: string;
}

const clientAudioCache = new Map<string, CachedMasterAudio>();
const inflightRequests = new Map<string, Promise<CachedMasterAudio>>();

export function getMasterAudioContext(): AudioContext | null {
  if (typeof window === 'undefined') return null;
  if (!masterAudioCtx) {
    const AudioContextClass =
      window.AudioContext ||
      (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
    if (AudioContextClass) {
      masterAudioCtx = new AudioContextClass();
    }
  }
  return masterAudioCtx;
}

export function unlockMasterAudioContext(): void {
  const ctx = getMasterAudioContext();
  if (ctx && ctx.state === 'suspended') {
    ctx.resume().catch(() => {});
  }
}

if (typeof window !== 'undefined') {
  const handleFirstInteraction = () => {
    unlockMasterAudioContext();
  };
  window.addEventListener('pointerdown', handleFirstInteraction, { passive: true });
  window.addEventListener('keydown', handleFirstInteraction, { passive: true });
}

export function extractSlideIdFromKey(cacheKey: string): string {
  const parts = cacheKey.split(':');
  return parts[parts.length - 1] || cacheKey;
}

export function buildStaticMasterMp3Url(slideId: string): string {
  return `/audio/schedar/${encodeURIComponent(slideId)}.mp3`;
}

function base64ToUint8Array(base64: string): Uint8Array {
  const binaryString = window.atob(base64);
  const len = binaryString.length;
  const bytes = new Uint8Array(len);
  for (let i = 0; i < len; i += 1) {
    bytes[i] = binaryString.charCodeAt(i);
  }
  return bytes;
}

async function fetchAndDecodeSlideAudio(
  text: string,
  cacheKey: string,
  slideId?: string
): Promise<CachedMasterAudio> {
  const resolvedSlideId = slideId || extractSlideIdFromKey(cacheKey);
  const cacheId = slideId ? resolvedSlideId : cacheKey;

  const existing = clientAudioCache.get(cacheId);
  if (existing) {
    if (!existing.audioBuffer) {
      const ctx = getMasterAudioContext();
      if (ctx) {
        try {
          const copyBuf = existing.rawBytes.buffer.slice(
            existing.rawBytes.byteOffset,
            existing.rawBytes.byteOffset + existing.rawBytes.byteLength
          ) as ArrayBuffer;
          existing.audioBuffer = await ctx.decodeAudioData(copyBuf);
        } catch {
          // Keep rawBytes/blobUrl
        }
      }
    }
    return existing;
  }

  const pending = inflightRequests.get(cacheId);
  if (pending) {
    return pending;
  }

  const loadPromise = (async (): Promise<CachedMasterAudio> => {
    let rawBytes: Uint8Array | null = null;
    let mimeType = 'audio/mpeg';
    let engineLabel = 'Voz do Mestre Orion (pt-BR)';

    try {
      const controller = new AbortController();
      const timer = window.setTimeout(() => controller.abort(), 7000);
      const response = await fetch('/api/tts/master', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        signal: controller.signal,
        body: JSON.stringify({
          slideId: slideId || '',
          cacheKey,
          text: text.trim(),
        }),
      });
      window.clearTimeout(timer);

      if (response.ok) {
        const data = (await response.json()) as {
          audioBase64?: string;
          mimeType?: string;
          engineLabel?: string;
        };
        if (data.audioBase64) {
          rawBytes = base64ToUint8Array(data.audioBase64);
          mimeType = data.mimeType || 'audio/mpeg';
          engineLabel = data.engineLabel || engineLabel;
        }
      }
    } catch {
      // Fallback below
    }

    if (!rawBytes && slideId) {
      try {
        const staticRes = await fetch(buildStaticMasterMp3Url(slideId));
        if (staticRes.ok) {
          const arrBuf = await staticRes.arrayBuffer();
          rawBytes = new Uint8Array(arrBuf);
          mimeType = 'audio/mpeg';
        }
      } catch {
        // Ignore
      }
    }

    if (!rawBytes || rawBytes.byteLength === 0) {
      throw new Error('Não foi possível carregar o áudio neural.');
    }

    const blobBuffer = rawBytes.buffer.slice(
      rawBytes.byteOffset,
      rawBytes.byteOffset + rawBytes.byteLength
    ) as ArrayBuffer;
    const blob = new Blob([blobBuffer], { type: mimeType });
    const blobUrl = URL.createObjectURL(blob);

    let decodedBuffer: AudioBuffer | null = null;
    const ctx = getMasterAudioContext();
    if (ctx) {
      try {
        const copyBuf = rawBytes.buffer.slice(
          rawBytes.byteOffset,
          rawBytes.byteOffset + rawBytes.byteLength
        ) as ArrayBuffer;
        decodedBuffer = await ctx.decodeAudioData(copyBuf);
      } catch {
        // Keep blobUrl fallback
      }
    }

    const cachedEntry: CachedMasterAudio = {
      rawBytes,
      audioBuffer: decodedBuffer,
      blobUrl,
      engineLabel,
    };

    clientAudioCache.set(cacheId, cachedEntry);
    return cachedEntry;
  })();

  inflightRequests.set(cacheId, loadPromise);
  try {
    return await loadPromise;
  } finally {
    inflightRequests.delete(cacheId);
  }
}

function speakWithBrowserFallback(
  text: string,
  myGeneration: number,
  playbackRate: number,
  onStart?: (engineLabel: string, blobUrl: string) => void,
  onEnd?: () => void,
  onError?: (msg: string) => void
): boolean {
  if (typeof window === 'undefined' || !('speechSynthesis' in window)) {
    return false;
  }
  try {
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(text);
    utter.lang = 'pt-BR';
    utter.rate = Math.min(1.25, Math.max(0.9, playbackRate * 1.04));
    const voices = window.speechSynthesis.getVoices();
    const ptVoice =
      voices.find((v) => v.lang.toLowerCase().startsWith('pt-br')) ||
      voices.find((v) => v.lang.toLowerCase().startsWith('pt'));
    if (ptVoice) utter.voice = ptVoice;

    utter.onstart = () => {
      if (myGeneration !== activePlayGeneration) return;
      onStart?.('Voz Local pt-BR (Navegador)', '');
    };
    utter.onend = () => {
      if (myGeneration !== activePlayGeneration) return;
      onEnd?.();
    };
    utter.onerror = () => {
      if (myGeneration !== activePlayGeneration) return;
      onError?.('Clique novamente para ouvir a pílula de áudio.');
    };
    window.speechSynthesis.speak(utter);
    return true;
  } catch {
    return false;
  }
}

export function playMasterHologramChime(muted: boolean): void {
  if (muted || typeof window === 'undefined') return;
  try {
    const ctx = getMasterAudioContext();
    if (!ctx) return;
    if (ctx.state === 'suspended') {
      ctx.resume().catch(() => {});
    }

    const now = ctx.currentTime;
    const notes = [440, 554.37, 659.25, 880];
    notes.forEach((freq, idx) => {
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(freq, now + idx * 0.08);
      gain.gain.setValueAtTime(0.04, now + idx * 0.08);
      gain.gain.exponentialRampToValueAtTime(0.001, now + idx * 0.08 + 0.35);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start(now + idx * 0.08);
      osc.stop(now + idx * 0.08 + 0.36);
    });
  } catch {
    // Ignore
  }
}

export function stopMasterSpeech(): void {
  activePlayGeneration += 1;
  if (currentAnimationFrame !== null) {
    cancelAnimationFrame(currentAnimationFrame);
    currentAnimationFrame = null;
  }
  if (activeSourceNode) {
    try {
      activeSourceNode.onended = null;
      activeSourceNode.stop();
      activeSourceNode.disconnect();
    } catch {
      // Ignore
    }
    activeSourceNode = null;
  }
  if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
    try {
      window.speechSynthesis.cancel();
    } catch {
      // Ignore
    }
  }
}

export async function preloadMasterNarration(
  text: string,
  cacheKey: string,
  slideId?: string
): Promise<string | null> {
  try {
    const entry = await fetchAndDecodeSlideAudio(text, cacheKey, slideId);
    return entry.blobUrl;
  } catch {
    return null;
  }
}

export interface SpeakMasterOptions {
  text: string;
  cacheKey: string;
  slideId?: string;
  playbackRate?: number;
  onLoading?: () => void;
  onStart?: (engineLabel: string, blobUrl: string) => void;
  onProgress?: (progressPercent: number) => void;
  onSpectrumUpdate?: (bars: number[]) => void;
  onEnd?: () => void;
  onError?: (errorMessage: string) => void;
}

export function speakMasterNarration({
  text,
  cacheKey,
  slideId,
  playbackRate = 1.0,
  onLoading,
  onStart,
  onProgress,
  onSpectrumUpdate,
  onEnd,
  onError,
}: SpeakMasterOptions): void {
  stopMasterSpeech();
  const myGeneration = activePlayGeneration;

  unlockMasterAudioContext();
  onLoading?.();

  fetchAndDecodeSlideAudio(text, cacheKey, slideId)
    .then(async (cached) => {
      if (myGeneration !== activePlayGeneration) return;

      const ctx = getMasterAudioContext();
      if (!ctx) {
        onError?.('Contexto de áudio indisponível neste navegador.');
        return;
      }

      if (ctx.state === 'suspended') {
        try {
          await ctx.resume();
        } catch {
          // Will check state below
        }
      }

      if (myGeneration !== activePlayGeneration) return;

      if (!cached.audioBuffer) {
        const copyBuf = cached.rawBytes.buffer.slice(
          cached.rawBytes.byteOffset,
          cached.rawBytes.byteOffset + cached.rawBytes.byteLength
        ) as ArrayBuffer;
        cached.audioBuffer = await ctx.decodeAudioData(copyBuf);
      }

      if (myGeneration !== activePlayGeneration || !cached.audioBuffer) return;

      if (ctx.state !== 'running') {
        onError?.('Clique no botão "Ouvir Mestre Orion" para iniciar a voz.');
        return;
      }

      const source = ctx.createBufferSource();
      source.buffer = cached.audioBuffer;
      source.playbackRate.value = playbackRate;

      const analyser = ctx.createAnalyser();
      analyser.fftSize = 64;
      analyser.smoothingTimeConstant = 0.75;

      const gainNode = ctx.createGain();
      gainNode.gain.value = 1.0;

      source.connect(analyser);
      analyser.connect(gainNode);
      gainNode.connect(ctx.destination);

      activeSourceNode = source;
      const startTime = ctx.currentTime;
      const totalDuration = cached.audioBuffer.duration;
      const freqData = new Uint8Array(analyser.frequencyBinCount);

      onStart?.(cached.engineLabel, cached.blobUrl);

      const updateLoop = () => {
        if (myGeneration !== activePlayGeneration || !activeSourceNode) return;

        const elapsed = (ctx.currentTime - startTime) * playbackRate;
        if (totalDuration > 0) {
          const pct = Math.min(100, Math.round((elapsed / totalDuration) * 100));
          onProgress?.(pct);
        }

        if (onSpectrumUpdate) {
          analyser.getByteFrequencyData(freqData);
          const bars = Array.from({ length: 16 }, (_, i) => {
            const bin = freqData[i % freqData.length] || 0;
            return Math.max(18, Math.min(98, Math.round((bin / 255) * 95)));
          });
          onSpectrumUpdate(bars);
        }

        currentAnimationFrame = requestAnimationFrame(updateLoop);
      };

      currentAnimationFrame = requestAnimationFrame(updateLoop);

      source.onended = () => {
        if (myGeneration !== activePlayGeneration) return;
        if (currentAnimationFrame !== null) {
          cancelAnimationFrame(currentAnimationFrame);
          currentAnimationFrame = null;
        }
        activeSourceNode = null;
        onProgress?.(100);
        onEnd?.();
      };

      source.start(0);
    })
    .catch(() => {
      if (myGeneration !== activePlayGeneration) return;
      const spoke = speakWithBrowserFallback(
        text,
        myGeneration,
        playbackRate,
        onStart,
        onEnd,
        onError
      );
      if (!spoke) {
        onError?.('Clique em "Ouvir Mestre Orion" para reproduzir a narração.');
      }
    });
}

/**
 * Plays a distinct Pavlovian musical motif for the exam concept,
 * immediately followed by Mestre Orion's short spoken Exam Memory Pill!
 */
export function speakExamMnemonic(params: {
  mnemonicId: string;
  audioHook: string;
  soundSignature: MnemonicSoundSignature;
  mutedFx: boolean;
  onStart?: () => void;
  onEnd?: () => void;
}): void {
  const { mnemonicId, audioHook, soundSignature, mutedFx, onStart, onEnd } = params;
  stopMasterSpeech();
  const capturedGen = activePlayGeneration;

  // 1. Play the unique musical signature immediately so the brain pairs sound + concept
  playMnemonicJingle(soundSignature, mutedFx);

  // 2. After the 260ms motif chime, play the spoken exam memory cue
  window.setTimeout(() => {
    if (capturedGen !== activePlayGeneration) return;
    speakMasterNarration({
      text: audioHook,
      cacheKey: `mnemonic_pill:${mnemonicId}`,
      playbackRate: 1.05,
      onStart: () => onStart?.(),
      onEnd: () => onEnd?.(),
      onError: () => onEnd?.(),
    });
  }, 260);
}
