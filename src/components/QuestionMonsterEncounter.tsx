import { useEffect, useState } from 'react';
import { motion } from 'motion/react';
import { Flame, Shield, Skull, Sparkles, Swords } from 'lucide-react';
import { QuestionMonster } from '../utils/questionMonsters';

interface QuestionMonsterEncounterProps {
  monster: QuestionMonster;
  state: 'alive' | 'destroying' | 'countering' | 'parried';
  pointsEarned: number;
  departmentTag?: string;
  urgencyLevel?: 'ALTA' | 'CRÍTICA' | 'ESTRATÉGICA';
  incidentCode?: string;
  compact?: boolean;
}

const SHARD_CONFIGS = [
  { clip: 'polygon(0% 0%, 55% 0%, 45% 52%, 0% 45%)', tx: -48, ty: -38, rot: -26 },
  { clip: 'polygon(55% 0%, 100% 0%, 100% 48%, 45% 52%)', tx: 52, ty: -34, rot: 30 },
  { clip: 'polygon(0% 45%, 45% 52%, 38% 100%, 0% 100%)', tx: -44, ty: 42, rot: -22 },
  { clip: 'polygon(45% 52%, 100% 48%, 100% 100%, 38% 100%)', tx: 50, ty: 40, rot: 25 },
];

export function QuestionMonsterEncounter({
  monster,
  state,
  pointsEarned,
  departmentTag,
  urgencyLevel,
  incidentCode,
  compact = false,
}: QuestionMonsterEncounterProps) {
  const [imgError, setImgError] = useState(false);

  useEffect(() => {
    setImgError(false);
  }, [monster.imagePath]);

  const isDestroyed = state === 'destroying';
  const isCountering = state === 'countering';
  const isParried = state === 'parried';

  return (
    <motion.div
      layout
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.28, ease: 'easeOut' }}
      className={`relative overflow-hidden rounded-2xl border transition-colors duration-300 ${
        compact ? 'p-3.5 sm:p-4' : 'p-4 sm:p-5'
      } ${
        isDestroyed
          ? 'border-emerald-400/70 bg-gradient-to-r from-emerald-950/75 via-slate-900 to-slate-950'
          : isCountering
          ? 'border-rose-500/80 bg-gradient-to-r from-rose-950/75 via-slate-900 to-slate-950'
          : isParried
          ? 'border-sky-400/70 bg-gradient-to-r from-sky-950/75 via-slate-900 to-slate-950'
          : 'border-slate-700/80 bg-gradient-to-r from-slate-950 via-slate-900/95 to-slate-950'
      }`}
    >
      {/* Background Finisher Glow */}
      {isDestroyed && (
        <motion.div
          initial={{ scale: 0.4, opacity: 0.9 }}
          animate={{ scale: 1.8, opacity: 0.25 }}
          transition={{ duration: 0.7 }}
          className="pointer-events-none absolute left-16 top-1/2 -translate-y-1/2 h-44 w-44 rounded-full blur-3xl"
          style={{ backgroundColor: monster.accentHex }}
        />
      )}

      <div className="relative z-10 flex flex-col sm:flex-row items-center gap-4">
        {/* Monster Sprite Stage with Physics Shatter Disintegration */}
        <div
          className={`relative shrink-0 flex items-center justify-center ${
            compact ? 'h-20 w-20 sm:h-24 sm:w-24' : 'h-28 w-28 sm:h-32 sm:w-32'
          }`}
        >
          {!isDestroyed && (
            <motion.div
              animate={
                isCountering
                  ? { scale: [1, 1.14, 1.06], x: [0, -10, 6, 0] }
                  : isParried
                  ? { scale: [1, 0.92, 1], x: [0, 8, 0] }
                  : { y: [0, -4, 0] }
              }
              transition={
                isCountering || isParried
                  ? { duration: 0.42 }
                  : { duration: 3.1, repeat: Infinity, ease: 'easeInOut' }
              }
              className={`relative h-full w-full overflow-hidden rounded-2xl border-2 shadow-xl ${
                isCountering
                  ? 'border-rose-500 ring-4 ring-rose-500/35'
                  : isParried
                  ? 'border-sky-400'
                  : 'border-amber-400/60'
              }`}
            >
              {!imgError ? (
                <img
                  src={monster.imagePath}
                  alt={monster.name}
                  referrerPolicy="no-referrer"
                  onError={() => setImgError(true)}
                  className="h-full w-full object-cover"
                />
              ) : (
                <div className="flex h-full w-full items-center justify-center bg-slate-950">
                  <Skull className="h-10 w-10 text-amber-400" />
                </div>
              )}

              <span className="absolute bottom-1 right-1 rounded-md bg-slate-950/90 border border-amber-400/50 px-1.5 py-0.5 font-mono text-[10px] font-black text-amber-300">
                {incidentCode || monster.numberLabel}
              </span>
            </motion.div>
          )}

          {/* Physics 4-Shard Shatter Burst when Destroyed */}
          {isDestroyed && (
            <div className="relative h-full w-full">
              {SHARD_CONFIGS.map((shard, idx) => (
                <motion.div
                  key={idx}
                  initial={{ x: 0, y: 0, rotate: 0, scale: 1, opacity: 1 }}
                  animate={{
                    x: shard.tx * (compact ? 0.72 : 1),
                    y: shard.ty * (compact ? 0.72 : 1),
                    rotate: shard.rot,
                    scale: 0.68,
                    opacity: 0.25,
                  }}
                  transition={{ type: 'spring', stiffness: 130, damping: 14 }}
                  className="absolute inset-0 overflow-hidden rounded-xl border border-emerald-300/60"
                  style={{
                    clipPath: shard.clip,
                    filter: 'grayscale(45%) contrast(135%)',
                  }}
                >
                  {!imgError && (
                    <img
                      src={monster.imagePath}
                      alt=""
                      referrerPolicy="no-referrer"
                      className="h-full w-full object-cover"
                    />
                  )}
                </motion.div>
              ))}

              <FinisherWeaponSvg type={monster.finisherType} color={monster.accentHex} />

              <motion.div
                initial={{ scale: 0.4, opacity: 0 }}
                animate={{ scale: 1, opacity: 1 }}
                transition={{ type: 'spring', stiffness: 320, damping: 18 }}
                className="absolute inset-0 flex flex-col items-center justify-center"
              >
                <span className="rounded-lg bg-emerald-400 px-2.5 py-0.5 font-display text-[11px] font-black uppercase tracking-wider text-slate-950 shadow-xl ring-2 ring-white">
                  CONTIDO!
                </span>
                {pointsEarned > 0 && (
                  <span className="mt-1 rounded-md bg-amber-400 px-2 py-0.5 font-mono text-[11px] font-black text-slate-950 shadow">
                    +{pointsEarned} XP
                  </span>
                )}
              </motion.div>
            </div>
          )}
        </div>

        {/* Monster Identity, War Room Crisis Metadata & Resolution Quote */}
        <div className="flex-1 min-w-0 space-y-1.5 text-center sm:text-left w-full">
          <div className="flex flex-wrap items-center justify-center sm:justify-between gap-2">
            <div className="flex flex-wrap items-center gap-1.5 text-[11px] font-extrabold uppercase tracking-wider">
              <span className="inline-flex items-center gap-1 text-amber-400">
                <Swords className="h-3.5 w-3.5" />
                {isDestroyed
                  ? `NEUTRALIZADO · ${monster.finisherMoveName}`
                  : `${departmentTag || 'AMEAÇA ATIVA'}`}
              </span>
              {!isDestroyed && urgencyLevel && (
                <span
                  className={`rounded-md px-1.5 py-0.5 font-mono text-[10px] font-black ${
                    urgencyLevel === 'CRÍTICA'
                      ? 'bg-rose-500/25 text-rose-300 border border-rose-500/50'
                      : urgencyLevel === 'ESTRATÉGICA'
                      ? 'bg-amber-400/20 text-amber-300 border border-amber-400/40'
                      : 'bg-sky-500/20 text-sky-300 border border-sky-400/40'
                  }`}
                >
                  PRIORIDADE {urgencyLevel}
                </span>
              )}
            </div>

            <span
              className={`font-mono text-[11px] font-black tabular-nums ${
                isDestroyed ? 'text-emerald-400' : 'text-rose-400'
              }`}
            >
              {isDestroyed ? 'AMEAÇA: 0%' : 'AMEAÇA ATIVA: 100%'}
            </span>
          </div>

          <div className="flex flex-wrap items-baseline justify-center sm:justify-start gap-x-2.5 gap-y-0.5">
            <h2
              className={`font-display text-base sm:text-lg font-black leading-tight ${
                isDestroyed
                  ? 'text-emerald-300 line-through decoration-rose-500 decoration-2'
                  : 'text-white'
              }`}
            >
              {monster.name}
            </h2>
            <span className="text-xs font-medium text-sky-300/90">{monster.epithet}</span>
          </div>

          {/* Context Line: Threat OR Death Cry */}
          {isDestroyed ? (
            <div className="rounded-xl border border-emerald-400/35 bg-emerald-950/45 px-3 py-1.5 text-xs font-bold text-emerald-200 flex items-center justify-center sm:justify-start gap-2">
              <Sparkles className="h-3.5 w-3.5 text-amber-300 shrink-0" />
              <span>{monster.deathQuote}</span>
            </div>
          ) : isCountering ? (
            <div className="rounded-xl border border-rose-500/40 bg-rose-950/45 px-3 py-1.5 text-xs font-bold text-rose-200 flex items-center justify-center sm:justify-start gap-2">
              <Flame className="h-3.5 w-3.5 text-rose-400 shrink-0" />
              <span>
                “Sua decisão deixou a brecha aberta! Ouça a pílula de memória abaixo para travar esse conceito!”
              </span>
            </div>
          ) : isParried ? (
            <div className="rounded-xl border border-sky-400/40 bg-sky-950/45 px-3 py-1.5 text-xs font-bold text-sky-200 flex items-center justify-center sm:justify-start gap-2">
              <Shield className="h-3.5 w-3.5 text-sky-400 shrink-0" />
              <span>
                Escudo Aegis absorveu o impacto de {monster.name} — KPIs preservados!
              </span>
            </div>
          ) : (
            <p className="text-xs text-slate-300 leading-snug">
              <span className="font-bold text-amber-300">Risco Corporativo: </span>
              {monster.problemPersonified}
            </p>
          )}
        </div>
      </div>
    </motion.div>
  );
}

function FinisherWeaponSvg({
  type,
  color,
}: {
  type: QuestionMonster['finisherType'];
  color: string;
}) {
  return (
    <motion.svg
      initial={{ scale: 0.5, opacity: 0, rotate: -25 }}
      animate={{ scale: 1.05, opacity: 1, rotate: 0 }}
      transition={{ duration: 0.35, ease: 'easeOut' }}
      viewBox="0 0 120 120"
      className="pointer-events-none absolute inset-0 h-full w-full"
      fill="none"
    >
      <circle cx="60" cy="60" r="46" stroke={color} strokeWidth="3" strokeDasharray="8 6" />
      <path
        d="M 15 15 L 105 105 M 105 15 L 15 105"
        stroke="#FBBF24"
        strokeWidth="5"
        strokeLinecap="round"
      />
      {type === 'golden_anchor' && (
        <circle cx="60" cy="60" r="24" fill="#10B981" fillOpacity="0.35" stroke="#FBBF24" strokeWidth="4" />
      )}
      {type === 'thunder_tensor' && (
        <polygon points="65,10 35,62 60,62 48,110 88,52 62,52" fill="#38BDF8" fillOpacity="0.7" />
      )}
    </motion.svg>
  );
}
