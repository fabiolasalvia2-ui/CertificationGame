import { useState } from 'react';
import { motion } from 'motion/react';
import { Square, Volume2 } from 'lucide-react';
import { speakExamMnemonic, stopMasterSpeech } from '../utils/masterVoice';
import { VisualMnemonic } from '../utils/visualMnemonics';

interface VisualMemoryAnchorProps {
  mnemonic: VisualMnemonic;
  isSuccess: boolean;
  mutedFx?: boolean;
}

export function VisualMemoryAnchor({
  mnemonic,
  isSuccess,
  mutedFx = false,
}: VisualMemoryAnchorProps) {
  const [isPlayingPill, setIsPlayingPill] = useState(false);

  const handlePlayPill = () => {
    if (isPlayingPill) {
      stopMasterSpeech();
      setIsPlayingPill(false);
      return;
    }
    setIsPlayingPill(true);
    speakExamMnemonic({
      mnemonicId: mnemonic.id,
      audioHook: mnemonic.audioHook,
      soundSignature: mnemonic.soundSignature,
      mutedFx,
      onStart: () => setIsPlayingPill(true),
      onEnd: () => setIsPlayingPill(false),
    });
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 12 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      className="relative overflow-hidden rounded-2xl border border-amber-400/45 bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950 p-5 text-white shadow-xl"
    >
      <div
        className="pointer-events-none absolute -right-10 -top-10 h-36 w-36 rounded-full opacity-20 blur-2xl"
        style={{ backgroundColor: mnemonic.accentColor }}
      />

      <div className="relative z-10 flex flex-col sm:flex-row items-start sm:items-center gap-5">
        {/* Animated Emblem */}
        <motion.div
          animate={isPlayingPill ? { scale: [1, 1.08, 1] } : { scale: 1 }}
          transition={isPlayingPill ? { duration: 0.9, repeat: Infinity } : undefined}
          className="flex h-20 w-20 shrink-0 items-center justify-center rounded-2xl border-2 bg-slate-900/90 p-3 shadow-inner"
          style={{ borderColor: mnemonic.accentColor }}
        >
          <MnemonicSvgGlyph glyphType={mnemonic.glyphType} color={mnemonic.accentColor} />
        </motion.div>

        {/* Visual & Audio Memory Content */}
        <div className="flex-1 space-y-2.5 w-full">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <span className="text-xs font-extrabold tracking-wide text-amber-400">
              ★ ÂNCORA VISUAL & SONORA PARA A PROVA GAIL
            </span>
            <button
              type="button"
              onClick={handlePlayPill}
              className={`inline-flex items-center gap-1.5 rounded-xl px-3.5 py-1.5 text-xs font-extrabold transition-all cursor-pointer shrink-0 ${
                isPlayingPill
                  ? 'bg-rose-500 text-white shadow-md'
                  : 'bg-amber-400 text-slate-950 hover:bg-amber-300 shadow'
              }`}
            >
              {isPlayingPill ? (
                <>
                  <Square className="h-3.5 w-3.5 fill-current" />
                  Parar Pílula de Áudio
                </>
              ) : (
                <>
                  <Volume2 className="h-3.5 w-3.5" />
                  Ouvir Lembrete de Prova
                </>
              )}
            </button>
          </div>

          <div className="flex flex-wrap items-baseline gap-2">
            <h3 className="font-display text-lg font-bold text-white leading-snug">
              {mnemonic.title}
            </h3>
            <span className="text-[11px] font-semibold text-slate-400">
              · {isSuccess ? 'Conceito Selado no Grimório' : 'Ouça e grave para não errar mais'}
            </span>
          </div>

          <p className="text-sm text-sky-200/95 font-medium leading-relaxed">
            {mnemonic.mentalImage}
          </p>

          <div className="grid gap-2 sm:grid-cols-2 pt-1">
            <p className="rounded-xl bg-slate-950/90 border border-slate-800 px-3 py-2 text-xs font-mono text-amber-300">
              <strong className="text-slate-400 block text-[10px] uppercase mb-0.5">
                Gatilho de Prova
              </strong>
              {mnemonic.examTrigger}
            </p>
            <p className="rounded-xl bg-slate-950/90 border border-sky-500/30 px-3 py-2 text-xs text-sky-200 italic">
              <strong className="text-sky-400 not-italic block text-[10px] font-mono uppercase mb-0.5">
                Pílula Sonora (Mestre Orion)
              </strong>
              “{mnemonic.audioHook}”
            </p>
          </div>
        </div>
      </div>
    </motion.div>
  );
}

function MnemonicSvgGlyph({
  glyphType,
  color,
}: {
  glyphType: VisualMnemonic['glyphType'];
  color: string;
}) {
  switch (glyphType) {
    case 'anchor_rag':
      return (
        <svg viewBox="0 0 64 64" className="w-full h-full" fill="none">
          <circle cx="32" cy="14" r="6" stroke={color} strokeWidth="3.5" />
          <path d="M32 20 V52" stroke={color} strokeWidth="4" strokeLinecap="round" />
          <path d="M22 30 H42" stroke="#FBBF24" strokeWidth="3.5" strokeLinecap="round" />
          <path
            d="M14 40 C14 50 24 54 32 54 C40 54 50 50 50 40"
            stroke={color}
            strokeWidth="4"
            strokeLinecap="round"
          />
          <polygon points="14,36 10,44 18,44" fill="#FBBF24" />
          <polygon points="50,36 46,44 54,44" fill="#FBBF24" />
        </svg>
      );

    case 'mirage_hallucination':
      return (
        <svg viewBox="0 0 64 64" className="w-full h-full" fill="none">
          <path
            d="M12 44 Q22 34 32 44 T52 44"
            stroke={color}
            strokeWidth="3.5"
            strokeDasharray="4 3"
          />
          <polygon
            points="32,10 48,36 16,36"
            fill={color}
            fillOpacity="0.25"
            stroke="#F43F5E"
            strokeWidth="3"
          />
          <circle cx="32" cy="26" r="5" fill="#FBBF24" />
          <path d="M18 52 H46" stroke="#94A3B8" strokeWidth="3" strokeLinecap="round" />
        </svg>
      );

    case 'prism_imagen':
      return (
        <svg viewBox="0 0 64 64" className="w-full h-full" fill="none">
          <polygon
            points="32,10 54,50 10,50"
            fill={color}
            fillOpacity="0.2"
            stroke={color}
            strokeWidth="3.5"
          />
          <path d="M8 28 L24 32" stroke="#FFF" strokeWidth="3" strokeLinecap="round" />
          <path d="M40 30 L58 22" stroke="#F43F5E" strokeWidth="3" strokeLinecap="round" />
          <path d="M42 35 L58 34" stroke="#FBBF24" strokeWidth="3" strokeLinecap="round" />
          <path d="M43 40 L58 46" stroke="#38BDF8" strokeWidth="3" strokeLinecap="round" />
        </svg>
      );

    case 'film_veo':
      return (
        <svg viewBox="0 0 64 64" className="w-full h-full" fill="none">
          <rect
            x="10"
            y="16"
            width="44"
            height="34"
            rx="6"
            fill="#1E293B"
            stroke={color}
            strokeWidth="3.5"
          />
          <polygon points="27,25 41,33 27,41" fill="#FBBF24" />
          <path d="M14 16 L22 10 H46 L52 16" stroke={color} strokeWidth="3" />
        </svg>
      );

    case 'gamepad_rl':
      return (
        <svg viewBox="0 0 64 64" className="w-full h-full" fill="none">
          <rect
            x="10"
            y="18"
            width="44"
            height="28"
            rx="12"
            fill="#0F172A"
            stroke={color}
            strokeWidth="3.5"
          />
          <path d="M22 27 V37 M17 32 H27" stroke="#38BDF8" strokeWidth="3.5" strokeLinecap="round" />
          <circle cx="41" cy="29" r="3.5" fill="#10B981" />
          <circle cx="47" cy="35" r="3.5" fill="#F43F5E" />
          <polygon points="32,8 35,14 29,14" fill="#FBBF24" />
        </svg>
      );

    case 'thermometer_temp':
      return (
        <svg viewBox="0 0 64 64" className="w-full h-full" fill="none">
          <path
            d="M26 14 A6 6 0 0 1 38 14 V36 A12 12 0 1 1 26 36 Z"
            fill="#1E293B"
            stroke={color}
            strokeWidth="3.5"
          />
          <circle cx="32" cy="44" r="6" fill="#F43F5E" />
          <path d="M32 22 V40" stroke="#F43F5E" strokeWidth="4" strokeLinecap="round" />
        </svg>
      );

    case 'mask_persona':
      return (
        <svg viewBox="0 0 64 64" className="w-full h-full" fill="none">
          <path
            d="M14 16 H50 V34 C50 46 42 54 32 54 C22 54 14 46 14 34 Z"
            fill={color}
            fillOpacity="0.2"
            stroke={color}
            strokeWidth="3.5"
          />
          <circle cx="24" cy="28" r="4" fill="#FBBF24" />
          <circle cx="40" cy="28" r="4" fill="#FBBF24" />
          <path d="M24 41 Q32 47 40 41" stroke="#FFF" strokeWidth="3.5" strokeLinecap="round" />
        </svg>
      );

    case 'loop_agent':
      return (
        <svg viewBox="0 0 64 64" className="w-full h-full" fill="none">
          <circle
            cx="32"
            cy="32"
            r="20"
            stroke={color}
            strokeWidth="3.5"
            strokeDasharray="10 6"
          />
          <circle cx="32" cy="32" r="8" fill="#FBBF24" />
          <circle cx="32" cy="12" r="4" fill="#38BDF8" />
          <circle cx="52" cy="32" r="4" fill="#10B981" />
          <circle cx="12" cy="32" r="4" fill="#F43F5E" />
        </svg>
      );

    case 'shield_saif':
    case 'glass_explainable':
      return (
        <svg viewBox="0 0 64 64" className="w-full h-full" fill="none">
          <path
            d="M32 10 L52 18 V32 C52 45 43 53 32 57 C21 53 12 45 12 32 V18 L32 10 Z"
            fill={color}
            fillOpacity="0.2"
            stroke={color}
            strokeWidth="3.5"
          />
          <circle cx="32" cy="32" r="9" stroke="#FBBF24" strokeWidth="3" />
          <path d="M28 32 L31 35 L37 29" stroke="#FFF" strokeWidth="3" strokeLinecap="round" />
        </svg>
      );

    case 'scale_fairness':
      return (
        <svg viewBox="0 0 64 64" className="w-full h-full" fill="none">
          <path d="M32 12 V52 M20 52 H44 M14 22 H50" stroke={color} strokeWidth="3.5" strokeLinecap="round" />
          <polygon points="14,24 20,38 8,38" fill="#FBBF24" />
          <polygon points="50,24 56,38 44,38" fill="#FBBF24" />
        </svg>
      );

    case 'gem_crystal':
      return (
        <svg viewBox="0 0 64 64" className="w-full h-full" fill="none">
          <polygon
            points="20,14 44,14 54,26 32,54 10,26"
            fill={color}
            fillOpacity="0.25"
            stroke={color}
            strokeWidth="3.5"
          />
          <path d="M10 26 H54 M20 14 L32 54 L44 14" stroke="#FBBF24" strokeWidth="2" />
        </svg>
      );

    default:
      return (
        <svg viewBox="0 0 64 64" className="w-full h-full" fill="none">
          <polygon
            points="32,8 54,20 54,44 32,56 10,44 10,20"
            fill={color}
            fillOpacity="0.2"
            stroke={color}
            strokeWidth="3.5"
          />
          <circle cx="32" cy="32" r="10" fill="#FBBF24" />
        </svg>
      );
  }
}
