import {
  ArrowLeft,
  Compass,
  Construction,
  Layers,
  Lock,
  Shield,
  Sparkles,
  Swords,
} from 'lucide-react';
import { CertificationScenarioInfo } from '../data/certificationScenarios';

interface UnderConstructionScenarioViewProps {
  scenario: CertificationScenarioInfo;
  commanderDisplayName: string;
  onReturnToGail: () => void;
}

export function UnderConstructionScenarioView({
  scenario,
  commanderDisplayName,
  onReturnToGail,
}: UnderConstructionScenarioViewProps) {
  return (
    <div className="space-y-8">
      {/* Scenario Environment Hero Banner */}
      <section
        className="relative overflow-hidden rounded-3xl border-2 bg-slate-900 p-6 sm:p-9 shadow-2xl"
        style={{ borderColor: `${scenario.accentHex}88` }}
      >
        <div
          className="pointer-events-none absolute inset-0 opacity-20"
          style={{
            backgroundImage: `radial-gradient(circle at 80% 20%, ${scenario.accentHex}, transparent 65%)`,
          }}
        />

        <div className="relative z-10 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-6">
          <div className="space-y-4 max-w-3xl">
            <div className="flex flex-wrap items-center gap-2.5">
              <span
                className="inline-flex items-center gap-1.5 rounded-xl px-3.5 py-1.5 text-xs font-black text-slate-950 shadow"
                style={{ backgroundColor: scenario.accentHex }}
              >
                <Construction className="h-4 w-4" />
                CENÁRIO EM CONSTRUÇÃO · {scenario.code}
              </span>

              <span className="rounded-xl border border-slate-700 bg-slate-950/80 px-3 py-1.5 font-mono text-xs font-bold text-slate-200">
                Nível Google Cloud: {scenario.tier}
              </span>

              <span className="rounded-xl border border-amber-400/40 bg-amber-400/10 px-3 py-1.5 font-mono text-xs font-bold text-amber-300">
                Título Final: {scenario.masterTitle}
              </span>
            </div>

            <h1 className="font-display text-3xl sm:text-4xl font-extrabold text-white leading-tight">
              Cenário Google Cloud: {scenario.title} ({scenario.code})
            </h1>

            <p className="text-sm sm:text-base text-slate-200 leading-relaxed">
              Saudações, <strong className="text-amber-300">{commanderDisplayName}</strong>! Este
              ambiente da certificação <strong className="text-white">{scenario.title}</strong> já
              foi estruturado com seus domínios oficiais e ilhas temáticas, e encontra-se{' '}
              <strong className="text-amber-300">Em Construção</strong> aguardando a alimentação do
              banco de questões e briefings do Mestre Orion.
            </p>
          </div>

          <div className="flex flex-col sm:flex-row lg:flex-col gap-3 shrink-0">
            <button
              type="button"
              onClick={onReturnToGail}
              className="inline-flex items-center justify-center gap-2 rounded-xl bg-amber-400 px-6 py-3.5 text-sm font-extrabold text-slate-950 hover:bg-amber-300 transition-colors shadow-lg cursor-pointer whitespace-nowrap"
            >
              <ArrowLeft className="h-4 w-4" />
              Voltar ao Cenário Ativo (Generative AI Leader)
            </button>

            <div className="rounded-xl border border-amber-400/40 bg-slate-950/90 px-4 py-3 text-center">
              <p className="text-[11px] font-mono uppercase tracking-wider text-amber-300 font-bold">
                STATUS DO BANCO DE QUESTÕES
              </p>
              <p className="text-xs text-slate-300 mt-0.5">
                Em Construção · Pronto para importação de PDF/Questões
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Official Exam Domains Mapped for This Scenario */}
      <section className="rounded-2xl border border-slate-800 bg-slate-900/90 p-6 sm:p-8 space-y-6">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <div className="flex items-center gap-2 text-xs font-bold text-sky-400">
              <Layers className="h-4 w-4" />
              <span>ESTRUTURA OFICIAL DO EXAME · {scenario.title.toUpperCase()}</span>
            </div>
            <h2 className="font-display text-xl sm:text-2xl font-extrabold text-white mt-1">
              Domínios Mapeados para este Ambiente
            </h2>
          </div>

          <span className="inline-flex items-center gap-1.5 rounded-xl border border-amber-400/40 bg-amber-500/10 px-3.5 py-1.5 text-xs font-bold text-amber-300">
            <Construction className="h-4 w-4" />
            Aguardando Questões
          </span>
        </div>

        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {scenario.domains.map((dom) => (
            <div
              key={dom.sectionNumber}
              className="rounded-2xl border border-slate-800 bg-slate-950 p-5 flex flex-col justify-between space-y-4"
            >
              <div className="space-y-2.5">
                <div className="flex items-center justify-between gap-2">
                  <span
                    className="rounded-lg px-2.5 py-1 font-mono text-xs font-black text-slate-950"
                    style={{ backgroundColor: scenario.accentHex }}
                  >
                    DOMÍNIO 0{dom.sectionNumber}
                  </span>
                  <span className="font-mono text-xs font-bold text-slate-400">
                    {dom.weightLabel}
                  </span>
                </div>

                <h3 className="font-display text-sm font-bold text-white leading-snug">
                  {dom.title}
                </h3>

                <ul className="space-y-1.5 pt-1">
                  {dom.topics.map((topic) => (
                    <li
                      key={topic}
                      className="text-xs text-slate-300 flex items-start gap-1.5 leading-relaxed"
                    >
                      <span style={{ color: scenario.accentHex }} className="font-black">
                        •
                      </span>
                      <span>{topic}</span>
                    </li>
                  ))}
                </ul>
              </div>

              <div className="pt-3 border-t border-slate-800/80 flex items-center justify-between text-[11px] font-mono text-slate-400">
                <span>Banco de Questões</span>
                <span className="text-amber-400 font-bold">EM CONSTRUÇÃO</span>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Planned Islands & Guardian Bosses */}
      <section className="rounded-2xl border border-slate-800 bg-slate-900/90 p-6 sm:p-8 space-y-6">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <div className="flex items-center gap-2 text-xs font-bold text-amber-400">
              <Compass className="h-4 w-4" />
              <span>MAPA DE ILHAS E GUARDIÕES PLANEJADOS</span>
            </div>
            <h2 className="font-display text-xl sm:text-2xl font-extrabold text-white mt-1">
              Arquipélago {scenario.shortTitle} (Em Construção)
            </h2>
            <p className="text-xs sm:text-sm text-slate-300">
              Assim que as questões desta certificação forem adicionadas, estas ilhas serão
              desbloqueadas para combate:
            </p>
          </div>
        </div>

        <div className="grid gap-4 sm:grid-cols-2">
          {scenario.plannedIslands.map((island) => (
            <div
              key={island.islandNumber}
              className="rounded-2xl border border-slate-800 bg-slate-950 p-5 flex items-start justify-between gap-4 opacity-90"
            >
              <div className="space-y-2">
                <div className="flex flex-wrap items-center gap-2">
                  <span
                    className="rounded-lg px-2.5 py-0.5 font-mono text-xs font-black text-slate-950"
                    style={{ backgroundColor: scenario.accentHex }}
                  >
                    ILHA 0{island.islandNumber}
                  </span>
                  <span className="inline-flex items-center gap-1 text-xs font-bold text-amber-300">
                    <Swords className="h-3.5 w-3.5" />
                    Guardião: {island.bossName}
                  </span>
                </div>

                <h3 className="font-display text-base font-extrabold text-white">
                  {island.name}
                </h3>

                <p className="text-xs text-slate-300 leading-relaxed">{island.focus}</p>
              </div>

              <div className="shrink-0 rounded-xl border border-slate-800 bg-slate-900 p-3 text-center">
                <Lock className="h-5 w-5 text-amber-400 mx-auto" />
                <span className="mt-1 block text-[10px] font-mono font-bold text-slate-400">
                  EM BREVE
                </span>
              </div>
            </div>
          ))}
        </div>

        <div className="rounded-2xl border border-sky-400/40 bg-sky-950/20 p-5 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
          <div className="flex items-start gap-3">
            <Sparkles className="h-5 w-5 text-sky-400 shrink-0 mt-0.5" />
            <div className="space-y-1">
              <p className="text-sm font-bold text-white">
                Quer treinar agora mesmo para conquistar o título de Mestre GAIL?
              </p>
              <p className="text-xs text-slate-300">
                O cenário <strong className="text-amber-300">Generative AI Leader (GAIL)</strong>{' '}
                está 100% ativo com 88 questões oficiais, aulas em áudio do Mestre Orion e o
                Painel Geral da Equipe.
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={onReturnToGail}
            className="inline-flex items-center gap-2 rounded-xl bg-amber-400 px-5 py-3 text-xs sm:text-sm font-extrabold text-slate-950 hover:bg-amber-300 transition-colors shrink-0 cursor-pointer"
          >
            <Shield className="h-4 w-4" />
            Jogar Generative AI Leader Agora
          </button>
        </div>
      </section>
    </div>
  );
}
