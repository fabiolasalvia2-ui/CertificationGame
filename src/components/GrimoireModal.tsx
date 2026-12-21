import { useMemo, useState } from 'react';
import { BookOpen, CheckCircle2, Lock, Sparkles, Swords, X } from 'lucide-react';
import { CATEGORIES, CATEGORY_MAP } from '../data/categories';
import { ALL_QUESTIONS } from '../data/questions';
import { CategoryId } from '../types/quiz';
import { getMonsterForQuestion } from '../utils/questionMonsters';
import { getVisualMnemonicForQuestion } from '../utils/visualMnemonics';
import { VisualMemoryAnchor } from './VisualMemoryAnchor';

interface GrimoireModalProps {
  isOpen: boolean;
  masteredIds: string[];
  onClose: () => void;
}

export function GrimoireModal({ isOpen, masteredIds, onClose }: GrimoireModalProps) {
  const [selectedCategory, setSelectedCategory] = useState<CategoryId | 'all'>('all');
  const [showOnlyUnlocked, setShowOnlyUnlocked] = useState(false);

  const filteredQuestions = useMemo(() => {
    return ALL_QUESTIONS.map((q, idx) => ({ q, idx })).filter(({ q }) => {
      if (selectedCategory !== 'all' && q.category !== selectedCategory) return false;
      if (showOnlyUnlocked && !masteredIds.includes(q.id)) return false;
      return true;
    });
  }, [selectedCategory, showOnlyUnlocked, masteredIds]);

  if (!isOpen) return null;

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/85 p-4 backdrop-blur-md"
      role="dialog"
      aria-modal="true"
      aria-label="Bestiário & Grimório Colecionável GAIL"
    >
      <div className="relative flex max-h-[90vh] w-full max-w-5xl flex-col overflow-hidden rounded-2xl border-2 border-amber-400/60 bg-slate-900 text-white shadow-2xl">
        {/* Modal Header */}
        <div className="flex flex-wrap items-center justify-between gap-4 border-b border-slate-800 bg-slate-950 px-6 py-4">
          <div className="flex items-center gap-3">
            <BookOpen className="h-6 w-6 text-amber-400" />
            <div>
              <h2 className="font-display text-xl font-extrabold text-white">
                Bestiário & Grimório GAIL ({masteredIds.length}/{ALL_QUESTIONS.length} Criaturas Destruídas)
              </h2>
              <p className="text-xs text-slate-400">
                Cada questão é uma criatura única. Ao acertar a questão, você a estilhaça em batalha e sela sua Âncora Visual aqui!
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={onClose}
            className="inline-flex items-center gap-1.5 rounded-xl border border-slate-700 bg-slate-800 px-3.5 py-2 text-xs font-bold text-slate-200 hover:bg-slate-700 cursor-pointer"
          >
            <X className="h-4 w-4" />
            Fechar Bestiário
          </button>
        </div>

        {/* Filter Bar */}
        <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 bg-slate-900/90 px-6 py-3">
          <div className="flex items-center gap-1.5 overflow-x-auto pb-1">
            <button
              type="button"
              onClick={() => setSelectedCategory('all')}
              className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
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
                className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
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
            className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              showOnlyUnlocked
                ? 'bg-emerald-500 text-slate-950'
                : 'border border-slate-700 bg-slate-800 text-slate-300'
            }`}
          >
            {showOnlyUnlocked ? 'Mostrando: Só Destruídas' : 'Mostrar Todas as 88 Criaturas'}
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
                Entre nas ilhas e acerte as questões para destruir suas criaturas!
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
                      ? 'border-emerald-500/50 bg-slate-950'
                      : 'border-slate-800 bg-slate-950/60'
                  }`}
                >
                  {/* Monster Header Row */}
                  <div className="flex flex-wrap items-center justify-between gap-3">
                    <div className="flex items-center gap-3.5">
                      <div className="relative h-14 w-14 shrink-0 overflow-hidden rounded-xl border-2 border-amber-400/70">
                        <img
                          src={monster.imagePath}
                          alt={monster.name}
                          referrerPolicy="no-referrer"
                          className="h-full w-full object-cover"
                        />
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
                          DESTRUÍDA ({monster.finisherMoveName})
                        </>
                      ) : (
                        <>
                          <Lock className="h-3.5 w-3.5" />
                          Aguardando Duelo
                        </>
                      )}
                    </span>
                  </div>

                  <p className="font-display text-base font-semibold text-white leading-snug">
                    {q.prompt}
                  </p>

                  <VisualMemoryAnchor mnemonic={mnemonic} isSuccess={isUnlocked} />

                  <div className="rounded-xl border border-emerald-500/30 bg-emerald-950/25 p-3.5 space-y-1">
                    <p className="inline-flex items-center gap-1.5 text-xs font-bold text-emerald-300">
                      <Swords className="h-3.5 w-3.5" />
                      <span>Golpe que destrói {monster.name} (Resposta Correta GAIL):</span>
                    </p>
                    {correctOpts.map((c) => (
                      <p key={c.id} className="text-sm font-bold text-white">
                        • {c.text}
                      </p>
                    ))}
                  </div>
                </div>
              );
            })
          )}
        </div>
      </div>
    </div>
  );
}
