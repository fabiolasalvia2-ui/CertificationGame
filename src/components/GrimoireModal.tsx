import { useEffect, useMemo, useRef, useState } from 'react';
import {
  BookOpen,
  CheckCircle2,
  Lock,
  Radio,
  Sparkles,
  Square,
  Swords,
  Volume2,
  X,
} from 'lucide-react';
import { CATEGORIES, CATEGORY_MAP } from '../data/categories';
import { ALL_QUESTIONS } from '../data/questions';
import { CategoryId } from '../types/quiz';
import { speakExamMnemonic, stopMasterSpeech } from '../utils/masterVoice';
import { getMonsterForQuestion } from '../utils/questionMonsters';
import { ALL_MNEMONIC_ARCHIVE, getVisualMnemonicForQuestion } from '../utils/visualMnemonics';
import { VisualMemoryAnchor } from './VisualMemoryAnchor';

interface GrimoireModalProps {
  isOpen: boolean;
  masteredIds: string[];
  muted?: boolean;
  onClose: () => void;
}

export function GrimoireModal({
  isOpen,
  masteredIds,
  muted = false,
  onClose,
}: GrimoireModalProps) {
  const [selectedCategory, setSelectedCategory] = useState<CategoryId | 'all'>('all');
  const [showOnlyUnlocked, setShowOnlyUnlocked] = useState(false);
  const [radioActive, setRadioActive] = useState(false);
  const [radioIndex, setRadioIndex] = useState(0);
  const radioRunningRef = useRef(false);

  const filteredQuestions = useMemo(() => {
    return ALL_QUESTIONS.map((q, idx) => ({ q, idx })).filter(({ q }) => {
      if (selectedCategory !== 'all' && q.category !== selectedCategory) return false;
      if (showOnlyUnlocked && !masteredIds.includes(q.id)) return false;
      return true;
    });
  }, [selectedCategory, showOnlyUnlocked, masteredIds]);

  const stopRadio = () => {
    radioRunningRef.current = false;
    setRadioActive(false);
    stopMasterSpeech();
  };

  useEffect(() => {
    if (!isOpen) {
      stopRadio();
      return;
    }
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        stopRadio();
        onClose();
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [isOpen, onClose]);

  const playRadioAt = (index: number) => {
    if (!radioRunningRef.current) return;
    if (index >= ALL_MNEMONIC_ARCHIVE.length) {
      stopRadio();
      return;
    }
    const item = ALL_MNEMONIC_ARCHIVE[index];
    setRadioIndex(index);
    speakExamMnemonic({
      mnemonicId: item.id,
      audioHook: item.audioHook,
      soundSignature: item.soundSignature,
      mutedFx: muted,
      onEnd: () => {
        if (radioRunningRef.current) {
          window.setTimeout(() => playRadioAt(index + 1), 650);
        }
      },
    });
  };

  const handleToggleRadio = () => {
    if (radioActive) {
      stopRadio();
    } else {
      radioRunningRef.current = true;
      setRadioActive(true);
      playRadioAt(0);
    }
  };

  if (!isOpen) return null;

  const activeRadioItem = ALL_MNEMONIC_ARCHIVE[radioIndex];

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/85 p-4 backdrop-blur-md"
      role="dialog"
      aria-modal="true"
      aria-label="Bestiário & Grimório Colecionável GAIL"
      onClick={(e) => {
        if (e.target === e.currentTarget) {
          stopRadio();
          onClose();
        }
      }}
    >
      <div className="relative flex max-h-[86vh] w-full max-w-5xl flex-col overflow-hidden rounded-2xl border border-amber-400/50 bg-slate-900 text-white shadow-2xl">
        {/* Modal Header */}
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 bg-slate-950 px-6 py-4">
          <div className="flex items-center gap-3 min-w-0">
            <BookOpen className="h-6 w-6 text-amber-400 shrink-0" />
            <div className="min-w-0">
              <h2 className="font-display text-lg sm:text-xl font-extrabold text-white truncate">
                Bestiário & Grimório Sonoro ({masteredIds.length}/{ALL_QUESTIONS.length} Contidas)
              </h2>
              <p className="text-xs text-slate-400">
                Respostas ficam seladas até você derrotar a criatura em combate (sem spoilers!).
              </p>
            </div>
          </div>

          <div className="flex items-center gap-2 shrink-0">
            <button
              type="button"
              onClick={handleToggleRadio}
              className={`inline-flex items-center gap-1.5 rounded-xl px-3.5 py-2 text-xs font-extrabold transition-all whitespace-nowrap cursor-pointer ${
                radioActive
                  ? 'bg-rose-500 text-white hover:bg-rose-400'
                  : 'bg-sky-400 text-slate-950 hover:bg-sky-300'
              }`}
            >
              {radioActive ? (
                <>
                  <Square className="h-3.5 w-3.5 fill-current" />
                  Parar Rádio ({radioIndex + 1}/{ALL_MNEMONIC_ARCHIVE.length})
                </>
              ) : (
                <>
                  <Radio className="h-3.5 w-3.5" />
                  Rádio de Prova (23 Pílulas)
                </>
              )}
            </button>

            <button
              type="button"
              onClick={() => {
                stopRadio();
                onClose();
              }}
              className="inline-flex items-center gap-1.5 rounded-xl border border-slate-700 bg-slate-800 px-3 py-2 text-xs font-bold text-slate-200 hover:bg-slate-700 whitespace-nowrap cursor-pointer"
            >
              <X className="h-4 w-4" />
              Fechar
            </button>
          </div>
        </div>

        {/* Active Exam Audio-Radio Banner */}
        {radioActive && activeRadioItem && (
          <div className="border-b border-sky-400/30 bg-sky-950/50 px-6 py-3 flex flex-wrap items-center justify-between gap-3">
            <div className="flex items-center gap-3 min-w-0">
              <Volume2 className="h-5 w-5 text-amber-400 animate-pulse shrink-0" />
              <div className="min-w-0">
                <p className="text-[11px] font-mono font-bold text-sky-300 uppercase">
                  TOCANDO PÍLULA {radioIndex + 1}/{ALL_MNEMONIC_ARCHIVE.length} · {activeRadioItem.title}
                </p>
                <p className="text-xs sm:text-sm font-semibold text-white truncate">
                  “{activeRadioItem.audioHook}”
                </p>
              </div>
            </div>
            <button
              type="button"
              onClick={() => playRadioAt((radioIndex + 1) % ALL_MNEMONIC_ARCHIVE.length)}
              className="rounded-lg border border-sky-400/40 bg-slate-900 px-3 py-1.5 text-xs font-bold text-sky-300 hover:bg-slate-800 cursor-pointer shrink-0"
            >
              Próxima Pílula →
            </button>
          </div>
        )}

        {/* Filter Bar (cleanly wrapped so Islands 06 & 07 never clip!) */}
        <div className="flex flex-wrap items-center justify-between gap-2.5 border-b border-slate-800 bg-slate-900/90 px-6 py-3">
          <div className="flex flex-wrap items-center gap-1.5">
            <button
              type="button"
              onClick={() => setSelectedCategory('all')}
              className={`px-2.5 py-1 rounded-lg text-xs font-bold transition-colors whitespace-nowrap cursor-pointer ${
                selectedCategory === 'all'
                  ? 'bg-amber-400 text-slate-950'
                  : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
              }`}
            >
              Todas ({ALL_QUESTIONS.length})
            </button>
            {CATEGORIES.map((cat) => (
              <button
                key={cat.id}
                type="button"
                onClick={() => setSelectedCategory(cat.id)}
                className={`px-2.5 py-1 rounded-lg text-xs font-bold transition-colors whitespace-nowrap cursor-pointer ${
                  selectedCategory === cat.id
                    ? 'bg-amber-400 text-slate-950'
                    : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
                }`}
              >
                0{cat.islandNumber}. {cat.islandName}
              </button>
            ))}
          </div>

          <button
            type="button"
            onClick={() => setShowOnlyUnlocked(!showOnlyUnlocked)}
            className={`px-3 py-1 rounded-lg text-xs font-bold transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              showOnlyUnlocked
                ? 'bg-emerald-500 text-slate-950'
                : 'border border-slate-700 bg-slate-800 text-slate-300'
            }`}
          >
            {showOnlyUnlocked ? 'Só Contidas' : 'Todas (88)'}
          </button>
        </div>

        {/* Cards Scroll Body */}
        <div className="flex-1 overflow-y-auto p-6 space-y-5">
          {filteredQuestions.length === 0 ? (
            <div className="rounded-2xl border border-slate-800 bg-slate-950 p-10 text-center space-y-2">
              <Sparkles className="h-8 w-8 text-amber-400 mx-auto" />
              <p className="font-display text-lg font-bold text-white">
                Nenhuma criatura encontrada neste filtro
              </p>
              <p className="text-sm text-slate-400">
                Resolva incidentes no War Room para conter criaturas e liberar suas fichas completas!
              </p>
            </div>
          ) : (
            filteredQuestions.map(({ q, idx }) => {
              const isUnlocked = masteredIds.includes(q.id);
              const cat = CATEGORY_MAP[q.category];
              const mnemonic = getVisualMnemonicForQuestion(q);
              const monster = getMonsterForQuestion(q, idx);
              const correctOpts = q.options.filter((o) => o.isCorrect);

              return (
                <div
                  key={q.id}
                  className={`rounded-2xl border p-5 space-y-4 transition-colors ${
                    isUnlocked
                      ? 'border-emerald-500/45 bg-slate-950'
                      : 'border-slate-800 bg-slate-950/60'
                  }`}
                >
                  <div className="flex flex-wrap items-center justify-between gap-3">
                    <div className="flex items-center gap-3.5">
                      <div className="relative h-14 w-14 shrink-0 overflow-hidden rounded-xl border-2 border-amber-400/60 bg-slate-900 flex items-center justify-center">
                        <img
                          src={monster.imagePath}
                          alt={monster.name}
                          referrerPolicy="no-referrer"
                          onError={(e) => {
                            e.currentTarget.style.display = 'none';
                          }}
                          className={`h-full w-full object-cover ${
                            isUnlocked ? '' : 'grayscale opacity-65'
                          }`}
                        />
                        <Swords className="h-5 w-5 text-amber-400/70 absolute pointer-events-none -z-0" />
                      </div>
                      <div>
                        <p className="text-xs font-bold text-amber-400">
                          Criatura {monster.numberLabel} · {cat.islandName}
                        </p>
                        <h3 className="font-display text-lg font-extrabold text-white">
                          {monster.name}
                        </h3>
                        <p className="text-xs text-sky-300">{monster.epithet}</p>
                      </div>
                    </div>

                    <span
                      className={`inline-flex items-center gap-1.5 rounded-xl px-3 py-1.5 text-xs font-bold ${
                        isUnlocked
                          ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-400/40'
                          : 'bg-slate-900 text-slate-400 border border-slate-800'
                      }`}
                    >
                      {isUnlocked ? (
                        <>
                          <CheckCircle2 className="h-4 w-4" />
                          CONTIDA ({monster.finisherMoveName})
                        </>
                      ) : (
                        <>
                          <Lock className="h-3.5 w-3.5" />
                          Aguardando Duelo
                        </>
                      )}
                    </span>
                  </div>

                  {isUnlocked ? (
                    <>
                      <p className="font-display text-base font-semibold text-white leading-snug">
                        {q.prompt}
                      </p>

                      <VisualMemoryAnchor
                        mnemonic={mnemonic}
                        isSuccess={true}
                        mutedFx={muted}
                      />

                      <div className="rounded-xl border border-emerald-500/30 bg-emerald-950/25 p-3.5 space-y-1">
                        <p className="inline-flex items-center gap-1.5 text-xs font-bold text-emerald-300">
                          <Swords className="h-3.5 w-3.5" />
                          <span>Decisão Vencedora (Ponto Fraco de {monster.name}):</span>
                        </p>
                        {correctOpts.map((c) => (
                          <p key={c.id} className="text-sm font-bold text-white">
                            • {c.text}
                          </p>
                        ))}
                      </div>
                    </>
                  ) : (
                    <div className="rounded-xl border border-slate-800 bg-slate-900/70 p-4 flex flex-wrap items-center justify-between gap-3">
                      <div className="space-y-1">
                        <p className="text-xs font-bold text-slate-300">
                          Ameaça: {monster.problemPersonified}
                        </p>
                        <p className="text-xs text-slate-500">
                          Resolva este incidente no War Room para destravar a resposta correta e a âncora completa sem spoilers!
                        </p>
                      </div>
                      <span className="inline-flex items-center gap-1.5 rounded-lg border border-slate-700 bg-slate-950 px-3 py-1.5 text-[11px] font-mono text-slate-400">
                        <Lock className="h-3 w-3" />
                        RESPOSTA SELADA
                      </span>
                    </div>
                  )}
                </div>
              );
            })
          )}
        </div>
      </div>
    </div>
  );
}
