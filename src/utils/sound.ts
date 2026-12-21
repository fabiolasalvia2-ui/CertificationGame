let audioCtx: AudioContext | null = null;

export type MnemonicSoundSignature =
  | 'anchor_lock'
  | 'mirage_glitch'
  | 'shield_bell'
  | 'agent_pulse'
  | 'prism_shimmer'
  | 'cloud_reactor'
  | 'neural_spark';

function getAudioContext(): AudioContext | null {
  if (typeof window === 'undefined') return null;
  if (!audioCtx) {
    const AudioContextClass =
      window.AudioContext ||
      (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
    if (AudioContextClass) {
      audioCtx = new AudioContextClass();
    }
  }
  if (audioCtx && audioCtx.state === 'suspended') {
    audioCtx.resume().catch(() => {});
  }
  return audioCtx;
}

function playTone(
  ctx: AudioContext,
  opts: {
    freq: number;
    endFreq?: number;
    startOffset: number;
    duration: number;
    type?: OscillatorType;
    gainPeak?: number;
  }
) {
  const now = ctx.currentTime + opts.startOffset;
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  osc.type = opts.type ?? 'sine';
  osc.frequency.setValueAtTime(opts.freq, now);
  if (opts.endFreq && opts.endFreq !== opts.freq) {
    osc.frequency.exponentialRampToValueAtTime(Math.max(30, opts.endFreq), now + opts.duration);
  }
  const peak = opts.gainPeak ?? 0.08;
  gain.gain.setValueAtTime(0.0008, now);
  gain.gain.exponentialRampToValueAtTime(peak, now + Math.min(0.02, opts.duration * 0.25));
  gain.gain.exponentialRampToValueAtTime(0.0008, now + opts.duration);
  osc.connect(gain);
  gain.connect(ctx.destination);
  osc.start(now);
  osc.stop(now + opts.duration + 0.02);
}

/**
 * Tactile console click when selecting a decision card.
 */
export function playCardSelectSound(muted: boolean): void {
  if (muted) return;
  const ctx = getAudioContext();
  if (!ctx) return;
  playTone(ctx, { freq: 620, endFreq: 860, startOffset: 0, duration: 0.055, type: 'triangle', gainPeak: 0.04 });
}

/**
 * Executive Overclock (2x Risk) charge-up sound.
 */
export function playOverclockToggleSound(active: boolean, muted: boolean): void {
  if (muted) return;
  const ctx = getAudioContext();
  if (!ctx) return;
  if (active) {
    playTone(ctx, { freq: 240, endFreq: 520, startOffset: 0, duration: 0.16, type: 'sawtooth', gainPeak: 0.045 });
    playTone(ctx, { freq: 523.25, endFreq: 783.99, startOffset: 0.08, duration: 0.14, type: 'triangle', gainPeak: 0.06 });
  } else {
    playTone(ctx, { freq: 440, endFreq: 260, startOffset: 0, duration: 0.11, type: 'triangle', gainPeak: 0.04 });
  }
}

/**
 * Distinct Pavlovian sound motifs associated with each exam concept family.
 * Played right before the spoken Exam Memory Pill to anchor recall during the real exam.
 */
export function playMnemonicJingle(signature: MnemonicSoundSignature, muted: boolean): void {
  if (muted) return;
  const ctx = getAudioContext();
  if (!ctx) return;

  switch (signature) {
    case 'anchor_lock':
      // Deep solid anchor drop + bright lock chime (RAG / Grounding / NotebookLM)
      playTone(ctx, { freq: 196, endFreq: 130.81, startOffset: 0, duration: 0.22, type: 'triangle', gainPeak: 0.09 });
      playTone(ctx, { freq: 523.25, startOffset: 0.1, duration: 0.22, type: 'sine', gainPeak: 0.06 });
      playTone(ctx, { freq: 783.99, startOffset: 0.18, duration: 0.28, type: 'sine', gainPeak: 0.065 });
      break;

    case 'mirage_glitch':
      // Shimmering warble dissolving a mirage (Hallucination)
      playTone(ctx, { freq: 740, endFreq: 493.88, startOffset: 0, duration: 0.18, type: 'sine', gainPeak: 0.06 });
      playTone(ctx, { freq: 698.46, endFreq: 392, startOffset: 0.1, duration: 0.22, type: 'triangle', gainPeak: 0.055 });
      break;

    case 'shield_bell':
      // Noble crystalline shield resonance (SAIF / Explainable AI / HITL / Fairness)
      playTone(ctx, { freq: 587.33, startOffset: 0, duration: 0.34, type: 'sine', gainPeak: 0.07 });
      playTone(ctx, { freq: 880, startOffset: 0.05, duration: 0.36, type: 'triangle', gainPeak: 0.05 });
      playTone(ctx, { freq: 1174.66, startOffset: 0.12, duration: 0.32, type: 'sine', gainPeak: 0.04 });
      break;

    case 'agent_pulse':
      // 3-step loop arpeggio: Observe -> Think -> Act! (Agents / Code Assist)
      playTone(ctx, { freq: 392, startOffset: 0, duration: 0.1, type: 'triangle', gainPeak: 0.065 });
      playTone(ctx, { freq: 493.88, startOffset: 0.09, duration: 0.1, type: 'triangle', gainPeak: 0.065 });
      playTone(ctx, { freq: 659.25, startOffset: 0.18, duration: 0.18, type: 'sine', gainPeak: 0.07 });
      break;

    case 'prism_shimmer':
      // Bright creative chord cascade (Imagen / Veo / Prompts / Gems)
      [523.25, 659.25, 783.99, 1046.5].forEach((freq, idx) => {
        playTone(ctx, { freq, startOffset: idx * 0.045, duration: 0.24, type: 'sine', gainPeak: 0.05 });
      });
      break;

    case 'cloud_reactor':
      // Power-up harmonic pulse (Vertex AI / TPUs / MLOps / CCaaS)
      playTone(ctx, { freq: 146.83, endFreq: 220, startOffset: 0, duration: 0.25, type: 'sawtooth', gainPeak: 0.045 });
      playTone(ctx, { freq: 440, endFreq: 659.25, startOffset: 0.08, duration: 0.22, type: 'triangle', gainPeak: 0.06 });
      break;

    case 'neural_spark':
    default:
      // Clean rising discovery ping (ML Foundations / RL / Temperature)
      playTone(ctx, { freq: 440, startOffset: 0, duration: 0.12, type: 'sine', gainPeak: 0.06 });
      playTone(ctx, { freq: 659.25, startOffset: 0.09, duration: 0.22, type: 'sine', gainPeak: 0.065 });
      break;
  }
}

export function playFeedbackSound(
  type: 'correct' | 'overclock_crit' | 'wrong' | 'crisis_alert' | 'shield' | 'complete',
  muted: boolean,
  streak = 1
): void {
  if (muted) return;
  const ctx = getAudioContext();
  if (!ctx) return;

  // Semitone escalation based on streak so combos feel audibly rewarding
  const streakSemitones = Math.min(7, Math.max(0, streak - 1));
  const pitchFactor = Math.pow(2, streakSemitones / 12);

  if (type === 'correct') {
    const notes = [523.25, 659.25, 783.99].map((f) => f * pitchFactor);
    notes.forEach((freq, idx) => {
      playTone(ctx, {
        freq,
        startOffset: idx * 0.055,
        duration: 0.22,
        type: 'sine',
        gainPeak: 0.075,
      });
    });
    // Subtle warm harmonic bass pulse
    playTone(ctx, {
      freq: 196 * Math.min(1.35, pitchFactor),
      startOffset: 0,
      duration: 0.18,
      type: 'triangle',
      gainPeak: 0.055,
    });
  } else if (type === 'overclock_crit') {
    // Impactful critical strike boom + shimmering golden fanfare
    playTone(ctx, { freq: 150, endFreq: 55, startOffset: 0, duration: 0.28, type: 'sawtooth', gainPeak: 0.085 });
    const chord = [523.25, 659.25, 783.99, 1046.5, 1318.5].map((f) => f * Math.min(1.25, pitchFactor));
    chord.forEach((freq, idx) => {
      playTone(ctx, {
        freq,
        startOffset: 0.03 + idx * 0.045,
        duration: 0.34,
        type: idx % 2 === 0 ? 'triangle' : 'sine',
        gainPeak: 0.07,
      });
    });
  } else if (type === 'shield') {
    // Metallic crystalline shield deflection
    playTone(ctx, { freq: 440, endFreq: 660, startOffset: 0, duration: 0.18, type: 'triangle', gainPeak: 0.08 });
    playTone(ctx, { freq: 880, endFreq: 1174.66, startOffset: 0.06, duration: 0.26, type: 'sine', gainPeak: 0.065 });
  } else if (type === 'wrong') {
    playTone(ctx, { freq: 220, endFreq: 138, startOffset: 0, duration: 0.26, type: 'sawtooth', gainPeak: 0.065 });
    playTone(ctx, { freq: 164.81, endFreq: 110, startOffset: 0.08, duration: 0.24, type: 'triangle', gainPeak: 0.055 });
  } else if (type === 'crisis_alert') {
    // Urgent War Room two-pulse alert when a KPI meter drops into danger zone
    playTone(ctx, { freq: 280, endFreq: 170, startOffset: 0, duration: 0.2, type: 'sawtooth', gainPeak: 0.07 });
    playTone(ctx, { freq: 392, endFreq: 260, startOffset: 0.16, duration: 0.22, type: 'sawtooth', gainPeak: 0.065 });
    playTone(ctx, { freq: 140, endFreq: 90, startOffset: 0.04, duration: 0.35, type: 'triangle', gainPeak: 0.075 });
  } else if (type === 'complete') {
    // Celebratory boss defeat / mission victory chord
    const notes = [523.25, 659.25, 783.99, 1046.5, 1318.51];
    notes.forEach((freq, idx) => {
      playTone(ctx, {
        freq,
        startOffset: idx * 0.08,
        duration: 0.42,
        type: idx === notes.length - 1 ? 'triangle' : 'sine',
        gainPeak: 0.08,
      });
    });
    playTone(ctx, { freq: 261.63, startOffset: 0.08, duration: 0.55, type: 'triangle', gainPeak: 0.06 });
  }
}
