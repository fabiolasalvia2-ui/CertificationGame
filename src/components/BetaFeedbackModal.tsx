import { FormEvent, useEffect, useState } from 'react';
import {
  Activity,
  Bug,
  CheckCircle2,
  Lightbulb,
  MessageSquarePlus,
  Send,
  Volume2,
  X,
} from 'lucide-react';
import { CATEGORY_MAP } from '../data/categories';
import { BetaFeedbackEntry, GameMode, GameScreen, PlayerProfile } from '../types/quiz';
import {
  fetchBetaFeedback,
  fetchBetaTelemetry,
  submitBetaFeedback,
  TelemetryStatsResponse,
} from '../utils/storage';

interface BetaFeedbackModalProps {
  isOpen: boolean;
  playerProfile: PlayerProfile;
  screen: GameScreen;
  mode?: GameMode;
  questionId?: string;
  onClose: () => void;
}

const CATEGORIES: Array<{
  id: BetaFeedbackEntry['category'];
  label: string;
  icon: typeof Bug;
}> = [
  { id: 'jogabilidade', label: 'Jogabilidade', icon: Lightbulb },
  { id: 'ui_audio', label: 'Visual & Áudio', icon: Volume2 },
  { id: 'bug', label: 'Reportar Bug', icon: Bug },
  { id: 'conteudo', label: 'Questão / Conteúdo', icon: Activity },
];

export function BetaFeedbackModal({
  isOpen,
  playerProfile,
  screen,
  mode,
  questionId,
  onClose,
}: BetaFeedbackModalProps) {
  const [tab, setTab] = useState<'send' | 'board'>('send');
  const [category, setCategory] = useState<BetaFeedbackEntry['category']>('jogabilidade');
  const [message, setMessage] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const [sentOk, setSentOk] = useState(false);
  const [items, setItems] = useState<BetaFeedbackEntry[]>([]);
  const [telemetry, setTelemetry] = useState<TelemetryStatsResponse | null>(null);

  useEffect(() => {
    if (!isOpen) return;
    setSentOk(false);
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', onKey);
    fetchBetaFeedback().then(setItems);
    fetchBetaTelemetry().then(setTelemetry);
    return () => window.removeEventListener('keydown', onKey);
  }, [isOpen, onClose]);

  if (!isOpen) return null;

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    if (!message.trim() || submitting) return;
    setSubmitting(true);
    const updated = await submitBetaFeedback({
      playerId: playerProfile.playerId,
      playerName: playerProfile.playerName.trim() || 'Testador Beta',
      category,
      message: message.trim(),
      screen,
      mode,
      questionId,
    });
    setSubmitting(false);
    if (updated) {
      setItems(updated);
      setMessage('');
      setSentOk(true);
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/85 p-4 backdrop-blur-md"
      role="dialog"
      aria-modal="true"
      aria-label="Central de Feedback Beta"
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div className="relative flex max-h-[88vh] w-full max-w-2xl flex-col overflow-hidden rounded-2xl border border-slate-700 bg-slate-900 text-white shadow-2xl">
        <div className="flex items-center justify-between gap-3 border-b border-slate-800 bg-slate-950 px-5 py-4">
          <div className="flex items-center gap-2.5">
            <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-amber-400 text-slate-950">
              <MessageSquarePlus className="h-5 w-5" />
            </div>
            <div>
              <h2 className="font-display text-lg font-extrabold text-white">
                Playtest Beta (Grupo de 5 Testadores)
              </h2>
              <p className="text-xs text-slate-400">
                Contexto capturado: tela <strong className="text-sky-300">{screen}</strong>
                {questionId ? (
                  <>
                    {' '}
                    · questão <strong className="text-amber-300 font-mono">{questionId}</strong>
                  </>
                ) : null}
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={onClose}
            className="rounded-xl border border-slate-700 bg-slate-800 p-2 text-slate-300 hover:bg-slate-700 hover:text-white cursor-pointer"
            aria-label="Fechar Feedback Beta"
          >
            <X className="h-4 w-4" />
          </button>
        </div>

        {/* Tab switcher */}
        <div className="flex items-center gap-2 border-b border-slate-800 bg-slate-950/60 px-5 py-2.5">
          <button
            type="button"
            onClick={() => setTab('send')}
            className={`rounded-xl px-3.5 py-1.5 text-xs font-extrabold transition-colors cursor-pointer ${
              tab === 'send'
                ? 'bg-amber-400 text-slate-950'
                : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
            }`}
          >
            Enviar Sugestão / Bug
          </button>
          <button
            type="button"
            onClick={() => setTab('board')}
            className={`rounded-xl px-3.5 py-1.5 text-xs font-extrabold transition-colors cursor-pointer ${
              tab === 'board'
                ? 'bg-sky-400 text-slate-950'
                : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
            }`}
          >
            Painel do Playtest ({items.length} notas)
          </button>
        </div>

        <div className="flex-1 overflow-y-auto p-5 space-y-5">
          {tab === 'send' ? (
            <form onSubmit={handleSubmit} className="space-y-4">
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
                {CATEGORIES.map((cat) => {
                  const Icon = cat.icon;
                  const active = category === cat.id;
                  return (
                    <button
                      key={cat.id}
                      type="button"
                      onClick={() => setCategory(cat.id)}
                      className={`flex items-center justify-center gap-1.5 rounded-xl border px-3 py-2.5 text-xs font-bold transition-all cursor-pointer ${
                        active
                          ? 'border-amber-400 bg-amber-400/15 text-amber-300'
                          : 'border-slate-700 bg-slate-950 text-slate-300 hover:border-slate-600'
                      }`}
                    >
                      <Icon className="h-3.5 w-3.5" />
                      {cat.label}
                    </button>
                  );
                })}
              </div>

              <div className="space-y-1.5">
                <label className="block text-xs font-bold text-slate-300">
                  O que você achou ou encontrou nesta tela?
                </label>
                <textarea
                  rows={4}
                  value={message}
                  onChange={(e) => {
                    setMessage(e.target.value);
                    setSentOk(false);
                  }}
                  placeholder="Ex.: O efeito visual do Overclock ficou muito legal! Ou: nesta questão achei o texto longo no celular..."
                  className="w-full rounded-xl border border-slate-700 bg-slate-950 p-3.5 text-sm text-white placeholder:text-slate-500 focus:border-amber-400 focus:outline-none"
                />
              </div>

              {sentOk && (
                <div className="flex items-center gap-2 rounded-xl border border-emerald-500/40 bg-emerald-950/50 px-3.5 py-2.5 text-xs font-bold text-emerald-300">
                  <CheckCircle2 className="h-4 w-4 shrink-0" />
                  Feedback salvo no painel do Playtest! Obrigado por ajudar a calibrar o jogo.
                </div>
              )}

              <div className="flex justify-end">
                <button
                  type="submit"
                  disabled={!message.trim() || submitting}
                  className="inline-flex items-center gap-2 rounded-xl bg-amber-400 px-5 py-2.5 text-xs font-extrabold text-slate-950 hover:bg-amber-300 disabled:opacity-40 cursor-pointer"
                >
                  <Send className="h-3.5 w-3.5" />
                  {submitting ? 'Enviando...' : 'Registrar Feedback Beta'}
                </button>
              </div>
            </form>
          ) : (
            <div className="space-y-5">
              {/* Playtest Telemetry Summary */}
              {telemetry && telemetry.totalAnswers > 0 && (
                <div className="rounded-2xl border border-slate-800 bg-slate-950 p-4 space-y-3">
                  <div className="flex items-center justify-between">
                    <h3 className="font-display text-sm font-extrabold text-sky-300">
                      Telemetria do Grupo ({telemetry.totalAnswers} respostas registradas)
                    </h3>
                  </div>

                  {telemetry.hardestQuestions.length > 0 && (
                    <div className="space-y-1.5">
                      <p className="text-[11px] font-mono uppercase tracking-wider text-slate-400">
                        Questões com maior taxa de erro nos testes:
                      </p>
                      <div className="grid gap-1.5 sm:grid-cols-2">
                        {telemetry.hardestQuestions.slice(0, 4).map((hq) => (
                          <div
                            key={hq.questionId}
                            className="flex items-center justify-between rounded-lg border border-slate-800 bg-slate-900 px-3 py-2 text-xs"
                          >
                            <span className="font-mono font-bold text-white">
                              {hq.questionId.toUpperCase()}{' '}
                              <span className="text-slate-400 font-sans font-normal">
                                · {CATEGORY_MAP[hq.category]?.shortTitle}
                              </span>
                            </span>
                            <span className="font-mono font-extrabold text-rose-400">
                              {hq.errorRate}% erro ({hq.misses}/{hq.attempts})
                            </span>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              )}

              {/* Feedback Notes List */}
              <div className="space-y-2.5">
                <h3 className="font-display text-sm font-extrabold text-white">
                  Notas enviadas pelos testadores
                </h3>
                {items.length === 0 ? (
                  <p className="rounded-xl border border-slate-800 bg-slate-950 p-5 text-center text-xs text-slate-400">
                    Nenhum feedback enviado ainda. Use a aba ao lado para registrar o primeiro!
                  </p>
                ) : (
                  items.map((item) => (
                    <div
                      key={item.id}
                      className="rounded-xl border border-slate-800 bg-slate-950 p-3.5 space-y-1.5"
                    >
                      <div className="flex flex-wrap items-center justify-between gap-2 text-[11px]">
                        <span className="font-bold text-amber-300">
                          {item.playerName}{' '}
                          <span className="rounded bg-slate-800 px-1.5 py-0.5 font-mono text-sky-300 uppercase">
                            {item.category}
                          </span>
                        </span>
                        <span className="font-mono text-slate-500">
                          {item.screen}
                          {item.questionId ? ` · ${item.questionId}` : ''} ·{' '}
                          {new Date(item.createdAt).toLocaleString('pt-BR', {
                            day: '2-digit',
                            month: '2-digit',
                            hour: '2-digit',
                            minute: '2-digit',
                          })}
                        </span>
                      </div>
                      <p className="text-xs sm:text-sm text-slate-200 leading-relaxed">
                        {item.message}
                      </p>
                    </div>
                  ))
                )}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
