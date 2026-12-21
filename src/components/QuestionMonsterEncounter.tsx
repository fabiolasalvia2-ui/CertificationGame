import { useState } from 'react';
import { Flame, Shield, Skull, Sparkles, Swords } from 'lucide-react';
import { QuestionMonster } from '../utils/questionMonsters';

interface QuestionMonsterEncounterProps {
  monster: QuestionMonster;
  state: 'alive' | 'destroying' | 'countering' | 'parried';
  pointsEarned: number;
}

const SHARD_CONFIGS = [
  { clip: 'polygon(0% 0%, 55% 0%, 45% 52%, 0% 45%)', tx: '-55px', ty: '-45px', rot: '-28deg' },
  { clip: 'polygon(55% 0%, 100% 0%, 100% 48%, 45% 52%)', tx: '60px', ty: '-40px', rot: '32deg' },
  { clip: 'polygon(0% 45%, 45% 52%, 38% 100%, 0% 100%)', tx: '-50px', ty: '50px', rot: '-24deg' },
  { clip: 'polygon(45% 52%, 100% 48%, 100% 100%, 38% 100%)', tx: '58px', ty: '48px', rot: '26deg' },
];

export function QuestionMonsterEncounter({
  monster,
  state,
  pointsEarned,
}: QuestionMonsterEncounterProps) {
  const [imgError, setImgError] = useState(false);

  const isDestroyed = state === 'destroying';
  const isCountering = state === 'countering';
  const isParried = state === 'parried';

  return (
    <div
      className={`relative overflow-hidden rounded-2xl border-2 p-4 sm:p-5 transition-all duration-300 ${
        isDestroyed
          ? 'border-emerald-400 bg-gradient-to-r from-emerald-950/90 via-slate-900 to-slate-950 shadow-2xl'
          : isCountering
          ? 'border-rose-500 bg-gradient-to-r from-rose-950/80 via-slate-900 to-slate-950'
          : isParried
          ? 'border-sky-400 bg-gradient-to-r from-sky-950/80 via-slate-900 to-slate-950'
          : 'border-amber-400/50 bg-gradient-to-r from-slate-950 via-slate-900 to-indigo-950/70'
      }`}
    >
      {/* Background Finisher Explosion Rays when Destroyed */}
      {isDestroyed && (
        <div className="pointer-events-none absolute inset-0 overflow-hidden">
          <div
            className="absolute left-20 top-1/2 -translate-y-1/2 h-56 w-56 rounded-full opacity-35 blur-3xl animate-pulse"
            style={{ backgroundColor: monster.accentHex }}
          />
        </div>
      )}

      <div className="relative z-10 flex flex-col md:flex-row items-center gap-5">
        {/* Monster Sprite Stage with Multi-Shard Shatter Disintegration */}
        <div className="relative h-32 w-32 sm:h-36 sm:w-36 shrink-0 flex items-center justify-center">
          {/* Alive / Countering / Parried Sprite */}
          {!isDestroyed && (
            <div
              className={`relative h-full w-full overflow-hidden rounded-2xl border-2 shadow-2xl transition-transform duration-300 ${
                isCountering
                  ? 'scale-110 border-rose-500 ring-4 ring-rose-500/40'
                  : isParried
                  ? 'scale-95 border-sky-400'
                  : 'animate-float-slow border-amber-400/70'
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
                  <Skull className="h-14 w-14 text-amber-400" />
                </div>
              )}

              {/* Monster Level Tag */}
              <span className="absolute bottom-1.5 right-1.5 rounded-md bg-slate-950/90 border border-amber-400/60 px-2 py-0.5 font-mono text-[11px] font-black text-amber-300">
                {monster.numberLabel}
              </span>
            </div>
          )}

          {/* SHATTERED 4-SHARD EXPLOSION WHEN DESTROYED */}
          {isDestroyed && (
            <div className="relative h-full w-full">
              {SHARD_CONFIGS.map((shard, idx) => (
                <div
                  key={idx}
                  className="absolute inset-0 overflow-hidden rounded-xl border border-emerald-300/60 transition-all duration-700 ease-out"
                  style={{
                    clipPath: shard.clip,
                    transform: `translate3d(${shard.tx}, ${shard.ty}, 0) rotate(${shard.rot}) scale(0.72)`,
                    opacity: 0.28,
                    filter: 'grayscale(50%) contrast(140%)',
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
                </div>
              ))}

              {/* Finisher Weapon / Blast SVG Overlay */}
              <FinisherWeaponSvg type={monster.finisherType} color={monster.accentHex} />

              {/* Victory Stamp Badge */}
              <div className="absolute inset-0 flex flex-col items-center justify-center">
                <span className="rounded-xl bg-emerald-400 px-3 py-1 font-display text-xs font-black uppercase tracking-wider text-slate-950 shadow-xl ring-2 ring-white">
                  DESTRUÍDO!
                </span>
                {pointsEarned > 0 && (
                  <span className="mt-1 rounded-lg bg-amber-400 px-2 py-0.5 font-mono text-xs font-black text-slate-950 shadow">
                    +{pointsEarned} XP
                  </span>
                )}
              </div>
            </div>
          )}
        </div>

        {/* Monster Identity, Individual HP Bar & Death Quote */}
        <div className="flex-1 min-w-0 space-y-2.5 text-center md:text-left w-full">
          <div className="flex flex-wrap items-center justify-center md:justify-between gap-2">
            <div className="inline-flex items-center gap-1.5 text-xs font-extrabold uppercase tracking-wider text-amber-400">
              <Swords className="h-3.5 w-3.5" />
              <span>
                {isDestroyed
                  ? `GOLPE FINAL: ${monster.finisherMoveName}`
                  : `CRIATURA DA QUESTÃO ${monster.numberLabel}`}
              </span>
            </div>

            <span
              className={`font-mono text-xs font-black tabular-nums ${
                isDestroyed ? 'text-emerald-400' : 'text-rose-400'
              }`}
            >
              {isDestroyed ? 'HP: 0 / 100 (ANIQUILADO)' : 'HP DA CRIATURA: 100 / 100'}
            </span>
          </div>

          <div>
            <h2
              className={`font-display text-xl sm:text-2xl font-black leading-tight ${
                isDestroyed ? 'text-emerald-300 line-through decoration-rose-500 decoration-2' : 'text-white'
              }`}
            >
              {monster.name}
            </h2>
            <p className="text-xs font-semibold text-sky-300">{monster.epithet}</p>
          </div>

          {/* Monster Individual HP Bar */}
          <div className="h-3 w-full overflow-hidden rounded-full bg-slate-950 p-0.5 border border-slate-800">
            <div
              className={`h-full rounded-full transition-all duration-500 ${
                isDestroyed
                  ? 'w-0 bg-emerald-400'
                  : 'w-full bg-gradient-to-r from-rose-600 via-orange-500 to-amber-400'
              }`}
            />
          </div>

          {/* Context Line: Problem Personified OR Death Cry */}
          {isDestroyed ? (
            <div className="rounded-xl border border-emerald-400/40 bg-emerald-950/50 px-3.5 py-2 text-xs sm:text-sm font-bold text-emerald-200 flex items-center justify-center md:justify-start gap-2">
              <Sparkles className="h-4 w-4 text-amber-300 shrink-0" />
              <span>{monster.deathQuote}</span>
            </div>
          ) : isCountering ? (
            <div className="rounded-xl border border-rose-500/40 bg-rose-950/50 px-3.5 py-2 text-xs sm:text-sm font-bold text-rose-200 flex items-center justify-center md:justify-start gap-2">
              <Flame className="h-4 w-4 text-rose-400 shrink-0" />
              <span>
                “Hahaha! Seu golpe errou meu ponto fraco! Leia o diagnóstico abaixo para me vencer na revanche!”
              </span>
            </div>
          ) : isParried ? (
            <div className="rounded-xl border border-sky-400/40 bg-sky-950/50 px-3.5 py-2 text-xs sm:text-sm font-bold text-sky-200 flex items-center justify-center md:justify-start gap-2">
              <Shield className="h-4 w-4 text-sky-400 shrink-0" />
              <span>
                Seu Escudo Aegis bloqueou o ataque de {monster.name}! Veja abaixo qual era o ponto fraco dele.
              </span>
            </div>
          ) : (
            <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
              <span className="font-bold text-amber-300">Ameaça que ele personifica: </span>
              {monster.problemPersonified}
            </p>
          )}
        </div>
      </div>
    </div>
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
    <svg
      viewBox="0 0 120 120"
      className="pointer-events-none absolute inset-0 h-full w-full"
      fill="none"
    >
      {/* Diagonal Slash / Impact Burst */}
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
    </svg>
  );
}
