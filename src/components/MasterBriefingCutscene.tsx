import { useEffect, useState } from 'react';
import {
  Award,
  ChevronLeft,
  ChevronRight,
  Loader2,
  Play,
  RotateCcw,
  Sparkles,
  Square,
  Swords,
  Volume2,
  X,
} from 'lucide-react';
import { CategoryInfo, MasterAnimationType } from '../types/quiz';
import {
  playMasterHologramChime,
  preloadMasterNarration,
  speakMasterNarration,
  stopMasterSpeech,
  unlockMasterAudioContext,
} from '../utils/masterVoice';

interface MasterBriefingCutsceneProps {
  category: CategoryInfo;
  questionCountInPhase: number;
  muted: boolean;
  commanderName?: string;
  onStartCombat: () => void;
  onClose?: () => void;
}

const MASTER_PORTRAIT_PATH =
  '/src/assets/images/gail_master_mentor_portrait_1796299863006.jpg';
const SANCTUARY_BG_PATH =
  '/src/assets/images/gail_master_sanctuary_stage_1796299863826.jpg';

const IDLE_BARS = Array.from({ length: 16 }, () => 20);

function MasterHologramDiagram({
  type,
  accentHex,
  activeSlideIndex,
}: {
  type: MasterAnimationType;
  accentHex: string;
  activeSlideIndex: number;
}) {
  return (
    <div className="relative rounded-2xl border-2 border-sky-400/40 bg-slate-950/90 p-4 overflow-hidden shadow-inner">
      <div
        className="pointer-events-none absolute inset-0 opacity-20"
        style={{
          backgroundImage:
            'radial-gradient(circle at 50% 50%, rgba(56, 189, 248, 0.35), transparent 70%)',
        }}
      />

      <div className="relative z-10 flex items-center justify-between text-[11px] font-mono uppercase tracking-wider text-sky-300 mb-2">
        <span className="inline-flex items-center gap-1.5">
          <span className="h-2 w-2 rounded-full bg-sky-400 animate-ping" />
          HOLOGRAMA TÁTICO DO MESTRE ORION
        </span>
        <span className="text-amber-300 font-bold">
          SLIDE 0{activeSlideIndex + 1}/02
        </span>
      </div>

      <svg
        viewBox="0 0 520 210"
        className="w-full h-44 sm:h-48 select-none"
        role="img"
        aria-label="Animação holográfica do conceito da fase"
      >
        <defs>
          <linearGradient id="holoGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stopColor="#38BDF8" stopOpacity="0.25" />
            <stop offset="100%" stopColor={accentHex} stopOpacity="0.35" />
          </linearGradient>
        </defs>

        {type === 'ml_lifecycle' && (
          <g>
            <g transform="translate(15, 14)">
              <rect
                x="0"
                y="0"
                width="150"
                height="74"
                rx="12"
                fill="#0F172A"
                stroke="#38BDF8"
                strokeWidth="2"
              />
              <circle cx="26" cy="26" r="12" fill="#38BDF8" fillOpacity="0.25" />
              <text x="26" y="30" textAnchor="middle" fill="#38BDF8" fontSize="13" fontWeight="900">
                🏷
              </text>
              <text x="46" y="25" fill="#FFFFFF" fontSize="11" fontWeight="800">
                SUPERVISIONADO
              </text>
              <text x="46" y="42" fill="#7DD3FC" fontSize="10" fontFamily="monospace">
                Dados Rotulados
              </text>
              <text x="14" y="61" fill="#94A3B8" fontSize="9.5">
                Ex: Previsão e Classificação
              </text>
            </g>

            <g transform="translate(185, 14)">
              <rect
                x="0"
                y="0"
                width="150"
                height="74"
                rx="12"
                fill="#0F172A"
                stroke="#A855F7"
                strokeWidth="2"
              />
              <circle cx="26" cy="26" r="12" fill="#A855F7" fillOpacity="0.25" />
              <text x="26" y="30" textAnchor="middle" fill="#C084FC" fontSize="13" fontWeight="900">
                ◎
              </text>
              <text x="46" y="25" fill="#FFFFFF" fontSize="10.5" fontWeight="800">
                NÃO SUPERVISIONADO
              </text>
              <text x="46" y="42" fill="#D8B4FE" fontSize="10" fontFamily="monospace">
                Sem Rótulos
              </text>
              <text x="14" y="61" fill="#94A3B8" fontSize="9.5">
                Ex: Agrupar Clientes
              </text>
            </g>

            <g transform="translate(355, 14)">
              <rect
                x="0"
                y="0"
                width="150"
                height="74"
                rx="12"
                fill="#0F172A"
                stroke="#F59E0B"
                strokeWidth="2"
              />
              <circle cx="26" cy="26" r="12" fill="#F59E0B" fillOpacity="0.25" />
              <text x="26" y="30" textAnchor="middle" fill="#FBBF24" fontSize="13" fontWeight="900">
                ★
              </text>
              <text x="46" y="25" fill="#FFFFFF" fontSize="11" fontWeight="800">
                POR REFORÇO
              </text>
              <text x="46" y="42" fill="#FDE68A" fontSize="10" fontFamily="monospace">
                Recompensa/Erro
              </text>
              <text x="14" y="61" fill="#94A3B8" fontSize="9.5">
                Ex: Robótica e Jogos
              </text>
            </g>

            <path
              d="M 45 148 L 475 148"
              stroke="#38BDF8"
              strokeWidth="3"
              strokeDasharray="8 6"
            >
              <animate
                attributeName="stroke-dashoffset"
                from="28"
                to="0"
                dur="1.4s"
                repeatCount="indefinite"
              />
            </path>
            {[
              { x: 55, label: '1. Ingestão', sub: 'Coleta' },
              { x: 155, label: '2. Preparação', sub: 'Limpeza' },
              { x: 260, label: '3. Treino', sub: 'Modelagem' },
              { x: 365, label: '4. Deploy', sub: 'Produção' },
              { x: 465, label: '5. Gestão', sub: 'Monitorar' },
            ].map((step, i) => (
              <g key={step.label} transform={`translate(${step.x}, 148)`}>
                <circle
                  cx="0"
                  cy="0"
                  r="18"
                  fill="#0F172A"
                  stroke={i === 1 ? '#FBBF24' : '#38BDF8'}
                  strokeWidth="2.5"
                />
                <text
                  x="0"
                  y="4"
                  textAnchor="middle"
                  fill="#FFFFFF"
                  fontSize="11"
                  fontWeight="900"
                >
                  0{i + 1}
                </text>
                <text
                  x="0"
                  y="34"
                  textAnchor="middle"
                  fill="#E2E8F0"
                  fontSize="10"
                  fontWeight="800"
                >
                  {step.label}
                </text>
                <text
                  x="0"
                  y="47"
                  textAnchor="middle"
                  fill="#38BDF8"
                  fontSize="9"
                  fontFamily="monospace"
                >
                  {step.sub}
                </text>
              </g>
            ))}
          </g>
        )}

        {type === 'model_pantheon' && (
          <g>
            {[
              {
                x: 15,
                name: 'GEMINI',
                badge: 'Multimodal Nativo',
                desc: 'Texto, Código, Áudio, Vídeo',
                color: '#38BDF8',
              },
              {
                x: 140,
                name: 'GEMMA',
                badge: 'Pesos Abertos',
                desc: 'Leve, Open-Weights, Local',
                color: '#34D399',
              },
              {
                x: 265,
                name: 'IMAGEN',
                badge: 'Difusão Visual',
                desc: 'Fotos e Arte Fotorrealista',
                color: '#F472B6',
              },
              {
                x: 390,
                name: 'GOOGLE VEO',
                badge: 'Vídeo Generativo',
                desc: 'Cenas HD por Prompt',
                color: '#FBBF24',
              },
            ].map((m) => (
              <g key={m.name} transform={`translate(${m.x}, 16)`}>
                <rect
                  x="0"
                  y="0"
                  width="115"
                  height="104"
                  rx="14"
                  fill="#0F172A"
                  stroke={m.color}
                  strokeWidth="2.5"
                />
                <circle cx="57" cy="26" r="14" fill={m.color} fillOpacity="0.22">
                  <animate
                    attributeName="r"
                    values="12;16;12"
                    dur="2.2s"
                    repeatCount="indefinite"
                  />
                </circle>
                <text
                  x="57"
                  y="30"
                  textAnchor="middle"
                  fill={m.color}
                  fontSize="12"
                  fontWeight="900"
                >
                  ✦
                </text>
                <text
                  x="57"
                  y="56"
                  textAnchor="middle"
                  fill="#FFFFFF"
                  fontSize="12"
                  fontWeight="900"
                >
                  {m.name}
                </text>
                <text
                  x="57"
                  y="73"
                  textAnchor="middle"
                  fill={m.color}
                  fontSize="9.5"
                  fontFamily="monospace"
                  fontWeight="700"
                >
                  {m.badge}
                </text>
                <text
                  x="57"
                  y="90"
                  textAnchor="middle"
                  fill="#94A3B8"
                  fontSize="8.5"
                >
                  {m.desc}
                </text>
              </g>
            ))}

            <rect
              x="15"
              y="136"
              width="490"
              height="58"
              rx="12"
              fill="#1E1B4B"
              stroke="#C084FC"
              strokeWidth="2"
            />
            <text x="35" y="160" fill="#FDE047" fontSize="11.5" fontWeight="900">
              ⚠ ARMADILHAS DE PROVA (LIMITAÇÕES DOS MODELOS):
            </text>
            <text x="35" y="180" fill="#E2E8F0" fontSize="10.5" fontFamily="monospace">
              Alucinação = Fato inventado com confiança | Cutoff = Congelado na data do treino
            </text>
          </g>
        )}

        {type === 'prompt_temperature' && (
          <g>
            <g transform="translate(15, 16)">
              <rect
                x="0"
                y="0"
                width="235"
                height="176"
                rx="14"
                fill="#0F172A"
                stroke="#F59E0B"
                strokeWidth="2"
              />
              <text x="16" y="26" fill="#FBBF24" fontSize="11.5" fontWeight="900">
                ENGENHARIA DE COMANDO:
              </text>
              <rect x="16" y="38" width="203" height="36" rx="8" fill="#1E293B" />
              <text x="26" y="54" fill="#38BDF8" fontSize="11" fontWeight="800">
                Zero-Shot = 0 Exemplos
              </text>
              <text x="26" y="67" fill="#94A3B8" fontSize="9.5">
                Pedido direto sem modelo de resposta
              </text>

              <rect x="16" y="82" width="203" height="36" rx="8" fill="#1E293B" />
              <text x="26" y="98" fill="#34D399" fontSize="11" fontWeight="800">
                Few-Shot = Vários Exemplos
              </text>
              <text x="26" y="111" fill="#94A3B8" fontSize="9.5">
                Ensina o padrão exato de saída
              </text>

              <rect x="16" y="126" width="203" height="38" rx="8" fill="#1E293B" />
              <text x="26" y="142" fill="#F472B6" fontSize="11" fontWeight="800">
                Persona / Papel + Gems
              </text>
              <text x="26" y="156" fill="#94A3B8" fontSize="9.5">
                Especialista reutilizável no Gemini
              </text>
            </g>

            <g transform="translate(268, 16)">
              <rect
                x="0"
                y="0"
                width="237"
                height="176"
                rx="14"
                fill="#0F172A"
                stroke="#38BDF8"
                strokeWidth="2"
              />
              <text x="18" y="26" fill="#38BDF8" fontSize="11.5" fontWeight="900">
                TERMÔMETRO DE TEMPERATURA:
              </text>

              <rect
                x="22"
                y="55"
                width="192"
                height="20"
                rx="10"
                fill="url(#holoGrad)"
                stroke="#64748B"
              />
              <circle cx="65" cy="65" r="11" fill="#38BDF8" stroke="#FFFFFF" strokeWidth="2">
                <animate
                  attributeName="cx"
                  values="45;190;45"
                  dur="4s"
                  repeatCount="indefinite"
                />
              </circle>

              <text x="22" y="98" fill="#38BDF8" fontSize="11" fontWeight="800">
                ❄ TEMP. BAIXA (0.0 – 0.2)
              </text>
              <text x="22" y="114" fill="#CBD5E1" fontSize="10">
                Determinístico, exato, factual
              </text>

              <text x="22" y="142" fill="#FB923C" fontSize="11" fontWeight="800">
                🔥 TEMP. ALTA (0.8 – 1.0)
              </text>
              <text x="22" y="158" fill="#CBD5E1" fontSize="10">
                Criativo, brainstorming, variado
              </text>
            </g>
          </g>
        )}

        {type === 'rag_pipeline' && (
          <g>
            <path
              d="M 95 75 L 220 75 L 345 75 L 445 75"
              stroke="#10B981"
              strokeWidth="4"
              strokeDasharray="10 6"
            >
              <animate
                attributeName="stroke-dashoffset"
                from="32"
                to="0"
                dur="1.2s"
                repeatCount="indefinite"
              />
            </path>

            {[
              {
                x: 20,
                title: '1. PERGUNTA',
                sub: 'Prompt Usuário',
                color: '#38BDF8',
              },
              {
                x: 145,
                title: '2. BUSCA RAG',
                sub: 'Base da Empresa',
                color: '#FBBF24',
              },
              {
                x: 270,
                title: '3. EMBASAMENTO',
                sub: 'Injeta Fatos Reais',
                color: '#10B981',
              },
              {
                x: 395,
                title: '4. RESPOSTA',
                sub: 'Zero Alucinação!',
                color: '#34D399',
              },
            ].map((node) => (
              <g key={node.title} transform={`translate(${node.x}, 28)`}>
                <rect
                  x="0"
                  y="0"
                  width="105"
                  height="88"
                  rx="12"
                  fill="#0F172A"
                  stroke={node.color}
                  strokeWidth="2.5"
                />
                <text
                  x="52"
                  y="36"
                  textAnchor="middle"
                  fill="#FFFFFF"
                  fontSize="11"
                  fontWeight="900"
                >
                  {node.title}
                </text>
                <text
                  x="52"
                  y="58"
                  textAnchor="middle"
                  fill={node.color}
                  fontSize="9.5"
                  fontFamily="monospace"
                  fontWeight="700"
                >
                  {node.sub}
                </text>
              </g>
            ))}

            <rect
              x="20"
              y="132"
              width="480"
              height="60"
              rx="12"
              fill="#064E3B"
              stroke="#34D399"
              strokeWidth="2"
            />
            <text x="38" y="155" fill="#A7F3D0" fontSize="11.5" fontWeight="900">
              ⚓ SEGREDO GAIL: RAG ATUALIZA OS FATOS SEM PRECISAR RETREINAR O MODELO!
            </text>
            <text x="38" y="175" fill="#ECFDF5" fontSize="10.5" fontFamily="monospace">
              NotebookLM = Assistente ancorado 100% nos seus PDFs/Docs com citações e Resumo em Áudio.
            </text>
          </g>
        )}

        {type === 'agent_architecture' && (
          <g>
            <g transform="translate(15, 12)">
              <text x="0" y="14" fill="#F472B6" fontSize="11" fontWeight="900">
                5 CAMADAS DA IA GENERATIVA:
              </text>
              {[
                { y: 22, label: '5. APLICATIVOS (App Gemini, Workspace)', color: '#FBBF24' },
                { y: 54, label: '4. AGENTES (Raciocínio + Ferramentas)', color: '#EC4899' },
                { y: 86, label: '3. PLATAFORMAS (Vertex AI, Agent Builder)', color: '#38BDF8' },
                { y: 118, label: '2. MODELOS (Gemini, Gemma, Imagen, Veo)', color: '#A855F7' },
                { y: 150, label: '1. INFRAESTRUTURA (TPUs, GPUs, Nuvem)', color: '#10B981' },
              ].map((layer) => (
                <g key={layer.label} transform={`translate(0, ${layer.y})`}>
                  <rect
                    x="0"
                    y="0"
                    width="245"
                    height="27"
                    rx="7"
                    fill="#0F172A"
                    stroke={layer.color}
                    strokeWidth="2"
                  />
                  <text
                    x="12"
                    y="17"
                    fill="#FFFFFF"
                    fontSize="10"
                    fontWeight="800"
                    fontFamily="monospace"
                  >
                    {layer.label}
                  </text>
                </g>
              ))}
            </g>

            <g transform="translate(278, 16)">
              <rect
                x="0"
                y="0"
                width="225"
                height="176"
                rx="14"
                fill="#0F172A"
                stroke="#EC4899"
                strokeWidth="2.5"
              />
              <text x="112" y="24" textAnchor="middle" fill="#F472B6" fontSize="11" fontWeight="900">
                FÓRMULA DO AGENTE DE IA
              </text>
              <circle
                cx="112"
                cy="86"
                r="42"
                fill="none"
                stroke="#FBBF24"
                strokeWidth="3"
                strokeDasharray="10 6"
              >
                <animateTransform
                  attributeName="transform"
                  type="rotate"
                  from="0 112 86"
                  to="360 112 86"
                  dur="7s"
                  repeatCount="indefinite"
                />
              </circle>
              <text x="112" y="82" textAnchor="middle" fill="#FFFFFF" fontSize="11" fontWeight="900">
                LOOP DE
              </text>
              <text x="112" y="96" textAnchor="middle" fill="#FBBF24" fontSize="11" fontWeight="900">
                RACIOCÍNIO
              </text>
              <text x="112" y="148" textAnchor="middle" fill="#7DD3FC" fontSize="10" fontWeight="800">
                + Ferramentas: Extensões (APIs),
              </text>
              <text x="112" y="163" textAnchor="middle" fill="#7DD3FC" fontSize="10" fontWeight="800">
                Funções e Repositórios de Dados
              </text>
            </g>
          </g>
        )}

        {type === 'cloud_tpu_stack' && (
          <g>
            {[
              {
                x: 15,
                title: 'VERTEX AI & GARDEN',
                sub: '150+ Modelos & MLOps',
                detail: 'Google, 3ºs e Open-Source',
                color: '#3B82F6',
              },
              {
                x: 185,
                title: 'AUTOML & BUILDER',
                sub: 'Low-Code / No-Code',
                detail: 'Democratiza a criação de IA',
                color: '#F59E0B',
              },
              {
                x: 355,
                title: 'TPUs DO GOOGLE',
                sub: 'Hardware Personalizado',
                detail: 'Aceleração máxima p/ IA',
                color: '#10B981',
              },
            ].map((card) => (
              <g key={card.title} transform={`translate(${card.x}, 14)`}>
                <rect
                  x="0"
                  y="0"
                  width="150"
                  height="92"
                  rx="12"
                  fill="#0F172A"
                  stroke={card.color}
                  strokeWidth="2.5"
                />
                <text x="75" y="28" textAnchor="middle" fill="#FFFFFF" fontSize="11" fontWeight="900">
                  {card.title}
                </text>
                <text
                  x="75"
                  y="50"
                  textAnchor="middle"
                  fill={card.color}
                  fontSize="10"
                  fontFamily="monospace"
                  fontWeight="700"
                >
                  {card.sub}
                </text>
                <text x="75" y="72" textAnchor="middle" fill="#94A3B8" fontSize="9.5">
                  {card.detail}
                </text>
              </g>
            ))}

            <rect
              x="15"
              y="122"
              width="490"
              height="70"
              rx="12"
              fill="#0F172A"
              stroke="#38BDF8"
              strokeWidth="2"
            />
            <text x="32" y="145" fill="#38BDF8" fontSize="11" fontWeight="900">
              PACOTE DE ENGAJAMENTO DO CLIENTE (CCaaS) — SEÇÃO 2.3 (35% DA PROVA):
            </text>
            <text x="32" y="166" fill="#FFFFFF" fontSize="10.5" fontFamily="monospace">
              1. Conversational Agents (Bot) · 2. Agent Assist (Apoia Humano) · 3. Insights (Análise)
            </text>
            <text x="32" y="182" fill="#FBBF24" fontSize="10" fontWeight="700">
              Estratégia de Adoção: Executivos (Top-Down) + Equipes/Gerentes Médios (Bottom-Up)
            </text>
          </g>
        )}

        {type === 'saif_shield' && (
          <g>
            <g transform="translate(15, 16)">
              <rect
                x="0"
                y="0"
                width="235"
                height="176"
                rx="14"
                fill="#0F172A"
                stroke="#14B8A6"
                strokeWidth="2.5"
              />
              <text x="117" y="26" textAnchor="middle" fill="#2DD4BF" fontSize="11" fontWeight="900">
                DE CAIXA-PRETA PARA IA EXPLICÁVEL
              </text>
              <rect
                x="24"
                y="48"
                width="68"
                height="68"
                rx="10"
                fill="#020617"
                stroke="#F43F5E"
                strokeWidth="2"
              />
              <text x="58" y="86" textAnchor="middle" fill="#F43F5E" fontSize="11" fontWeight="900">
                ? ? ?
              </text>
              <text x="58" y="132" textAnchor="middle" fill="#FDA4AF" fontSize="9.5">
                Caixa-Preta
              </text>

              <text x="117" y="88" textAnchor="middle" fill="#FBBF24" fontSize="18" fontWeight="900">
                ➔
              </text>

              <rect
                x="142"
                y="48"
                width="68"
                height="68"
                rx="10"
                fill="#042F2E"
                stroke="#2DD4BF"
                strokeWidth="2.5"
              />
              <text x="176" y="86" textAnchor="middle" fill="#5EEAD4" fontSize="11" fontWeight="900">
                XAI
              </text>
              <text x="176" y="132" textAnchor="middle" fill="#99F6E4" fontSize="9.5">
                IA Explicável
              </text>

              <text x="117" y="158" textAnchor="middle" fill="#E2E8F0" fontSize="9.5">
                Revela POR QUE o modelo decidiu
              </text>
            </g>

            <g transform="translate(268, 16)">
              <rect
                x="0"
                y="0"
                width="237"
                height="176"
                rx="14"
                fill="#0F172A"
                stroke="#F59E0B"
                strokeWidth="2.5"
              />
              <text x="118" y="26" textAnchor="middle" fill="#FBBF24" fontSize="11" fontWeight="900">
                FRAMEWORK DE IA SEGURA (SAIF)
              </text>
              <circle
                cx="118"
                cy="84"
                r="34"
                fill="#134E4A"
                stroke="#2DD4BF"
                strokeWidth="3"
              />
              <text x="118" y="89" textAnchor="middle" fill="#FFFFFF" fontSize="13" fontWeight="900">
                SAIF
              </text>
              <text x="118" y="138" textAnchor="middle" fill="#A7F3D0" fontSize="10" fontWeight="800">
                Protege contra Prompt Injection,
              </text>
              <text x="118" y="154" textAnchor="middle" fill="#A7F3D0" fontSize="10" fontWeight="800">
                Envenenamento + Revisão HITL
              </text>
            </g>
          </g>
        )}
      </svg>
    </div>
  );
}

export function MasterBriefingCutscene({
  category,
  questionCountInPhase,
  muted,
  onStartCombat,
  onClose,
}: MasterBriefingCutsceneProps) {
  const { masterBriefing } = category;
  const [slideIndex, setSlideIndex] = useState<number>(0);
  const [isLoadingAudio, setIsLoadingAudio] = useState<boolean>(false);
  const [isSpeaking, setIsSpeaking] = useState<boolean>(false);
  const [playbackRate, setPlaybackRate] = useState<number>(1.0);
  const [progressPercent, setProgressPercent] = useState<number>(0);
  const [spectrumBars, setSpectrumBars] = useState<number[]>(IDLE_BARS);
  const [activeEngineLabel, setActiveEngineLabel] = useState<string>(
    'Voz do Mestre Orion (pt-BR)'
  );
  const [voiceError, setVoiceError] = useState<string | null>(null);

  useEffect(() => {
    setSlideIndex(0);
    setProgressPercent(0);
    setVoiceError(null);
  }, [category.id]);

  const currentSlide = masterBriefing.slides[slideIndex] ?? masterBriefing.slides[0];

  const pauseCurrentAudio = () => {
    stopMasterSpeech();
  };

  const startMasterVoice = (
    targetSlide = currentSlide,
    targetRate = playbackRate
  ) => {
    if (!targetSlide) return;
    unlockMasterAudioContext();
    setVoiceError(null);

    speakMasterNarration({
      text: targetSlide.spokenNarration,
      cacheKey: `${category.id}:${targetSlide.id}`,
      slideId: targetSlide.id,
      playbackRate: targetRate,
      onLoading: () => {
        setIsLoadingAudio(true);
        setIsSpeaking(false);
      },
      onStart: (engineLabel) => {
        setIsLoadingAudio(false);
        setIsSpeaking(true);
        setVoiceError(null);
        setActiveEngineLabel(engineLabel);
      },
      onProgress: (pct) => setProgressPercent(pct),
      onSpectrumUpdate: (bars) => setSpectrumBars(bars),
      onEnd: () => {
        setIsLoadingAudio(false);
        setIsSpeaking(false);
        setProgressPercent(100);
        setSpectrumBars(IDLE_BARS);
      },
      onError: (errMsg) => {
        setIsLoadingAudio(false);
        setIsSpeaking(false);
        setSpectrumBars(IDLE_BARS);
        setVoiceError(errMsg);
      },
    });

    const nextSlide = masterBriefing.slides[slideIndex + 1];
    if (nextSlide) {
      preloadMasterNarration(
        nextSlide.spokenNarration,
        `${category.id}:${nextSlide.id}`,
        nextSlide.id
      );
    }
  };

  const handleToggleSpeech = () => {
    unlockMasterAudioContext();
    if (isSpeaking) {
      pauseCurrentAudio();
      setIsLoadingAudio(false);
      setIsSpeaking(false);
      setSpectrumBars(IDLE_BARS);
    } else {
      startMasterVoice();
    }
  };

  const handleSelectSlide = (nextIdx: number) => {
    unlockMasterAudioContext();
    pauseCurrentAudio();
    setIsLoadingAudio(false);
    setIsSpeaking(false);
    setProgressPercent(0);
    setSpectrumBars(IDLE_BARS);
    setSlideIndex(nextIdx);
  };

  useEffect(() => {
    if (!muted && currentSlide) {
      startMasterVoice(currentSlide, playbackRate);
    } else {
      pauseCurrentAudio();
      setIsSpeaking(false);
      setIsLoadingAudio(false);
    }
    return () => {
      pauseCurrentAudio();
    };
  }, [slideIndex, category.id, muted]);

  const handleBeginBattle = () => {
    pauseCurrentAudio();
    setIsLoadingAudio(false);
    setIsSpeaking(false);
    onStartCombat();
  };

  return (
    <section
      aria-label="Santuário do Mestre da IA"
      className="relative overflow-hidden rounded-3xl border border-amber-400/60 bg-slate-950 text-white shadow-2xl"
    >
      {/* Sanctuary Illustrated Background */}
      <div className="absolute inset-0">
        <img
          src={SANCTUARY_BG_PATH}
          alt="Santuário do Mestre da IA"
          referrerPolicy="no-referrer"
          className="h-full w-full object-cover opacity-35"
        />
        <div className="absolute inset-0 bg-gradient-to-b from-slate-950/85 via-slate-950/80 to-slate-950/95" />
      </div>

      <div className="relative z-10 p-5 sm:p-7 space-y-5">
        {/* Top Official Exam Guide Weight Banner */}
        <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-4">
          <div className="flex flex-wrap items-center gap-2.5">
            <span className="inline-flex items-center gap-1.5 rounded-xl bg-amber-400 px-3.5 py-1.5 text-xs font-black text-slate-950 shadow">
              <Award className="h-4 w-4" />
              GUIA OFICIAL GAIL · SEÇÃO {category.examSectionNumber} ({category.examSectionWeightPercent}% DA PROVA)
            </span>
            <span className="inline-flex items-center gap-1 rounded-xl border border-sky-400/50 bg-sky-500/15 px-3 py-1.5 font-mono text-xs font-bold text-sky-300">
              BÔNUS DE PESO: {category.xpWeightMultiplier.toFixed(2)}x XP POR ACERTO
            </span>
          </div>

          <div className="flex items-center gap-2.5">
            <div className="text-xs font-mono text-slate-300">
              Ilha 0{category.islandNumber}: <strong className="text-white">{category.islandName}</strong> ({questionCountInPhase} desafios)
            </div>
            {onClose && (
              <button
                type="button"
                onClick={() => {
                  pauseCurrentAudio();
                  onClose();
                }}
                className="inline-flex items-center gap-1 rounded-xl border border-slate-700 bg-slate-800 px-2.5 py-1.5 text-xs font-bold text-slate-200 hover:bg-slate-700 cursor-pointer"
                aria-label="Fechar prévia do Mestre Orion"
              >
                <X className="h-4 w-4" />
                Fechar
              </button>
            )}
          </div>
        </div>

        {/* Main Grid: Mestre Orion Talking Character (Left) + Hologram Animation & Spoken Script (Right) */}
        <div className="grid gap-6 lg:grid-cols-12 items-stretch">
          {/* Left Column: Mestre Orion Animated Character Card + Audio Equalizer */}
          <div className="lg:col-span-4 rounded-2xl border-2 border-amber-400/50 bg-slate-900/90 p-5 flex flex-col justify-between space-y-4 shadow-xl">
            <div className="space-y-4">
              <div className="relative mx-auto w-40 h-40 sm:w-44 sm:h-44">
                <div
                  className={`absolute -inset-2 rounded-full transition-all duration-300 ${
                    isSpeaking
                      ? 'bg-gradient-to-r from-sky-400 via-amber-400 to-emerald-400 opacity-80 blur-md animate-pulse'
                      : isLoadingAudio
                      ? 'bg-sky-400/50 opacity-60 blur-md animate-spin'
                      : 'bg-sky-500/20 opacity-40 blur-sm'
                  }`}
                />
                <div
                  className={`relative h-full w-full overflow-hidden rounded-full border-4 transition-transform duration-300 ${
                    isSpeaking
                      ? 'border-amber-400 scale-[1.03]'
                      : 'border-sky-400/70'
                  }`}
                >
                  <img
                    src={MASTER_PORTRAIT_PATH}
                    alt="Mestre Orion — Mestre da IA Generativa"
                    referrerPolicy="no-referrer"
                    className="h-full w-full object-cover"
                  />
                </div>

                {/* Live Voice Status Badge */}
                <div
                  className={`absolute -bottom-2 left-1/2 -translate-x-1/2 inline-flex items-center gap-1.5 rounded-full px-3.5 py-1 text-[11px] font-extrabold shadow-lg whitespace-nowrap ${
                    isLoadingAudio
                      ? 'bg-sky-400 text-slate-950'
                      : isSpeaking
                      ? 'bg-emerald-400 text-slate-950'
                      : 'bg-slate-800 text-sky-300 border border-sky-400/40'
                  }`}
                >
                  {isLoadingAudio ? (
                    <>
                      <Loader2 className="h-3.5 w-3.5 animate-spin" />
                      INICIANDO ÁUDIO...
                    </>
                  ) : isSpeaking ? (
                    <>
                      <Volume2 className="h-3.5 w-3.5 animate-bounce" />
                      MESTRE ORION FALANDO
                    </>
                  ) : (
                    <>
                      <Sparkles className="h-3.5 w-3.5" />
                      MESTRE ORION · SÁBIO DA IA
                    </>
                  )}
                </div>
              </div>

              <div className="text-center space-y-1 pt-2">
                <p className="text-xs font-bold uppercase tracking-wider text-amber-400">
                  Mentor Oficial da Jornada GAIL
                </p>
                <h2 className="font-display text-xl font-extrabold text-white">
                  Mestre Orion, o Sábio da IA
                </h2>
                <p className="text-xs text-slate-300 leading-relaxed">
                  “{masterBriefing.introQuote}”
                </p>
              </div>

              {/* Real-Time Frequency Equalizer Bars */}
              <div className="rounded-xl border border-slate-800 bg-slate-950/90 p-3 space-y-2.5">
                <div className="flex items-center justify-between text-[11px] font-mono">
                  <span className="text-sky-300 truncate">
                    {isLoadingAudio ? 'CARREGANDO ÁUDIO...' : activeEngineLabel}
                  </span>
                  <span className="text-amber-400 font-bold tabular-nums shrink-0">
                    {progressPercent}%
                  </span>
                </div>

                {/* Progress Bar */}
                <div className="h-1.5 w-full overflow-hidden rounded-full bg-slate-800">
                  <div
                    className="h-full rounded-full bg-gradient-to-r from-sky-400 via-emerald-400 to-amber-400 transition-all duration-100"
                    style={{ width: `${progressPercent}%` }}
                  />
                </div>

                <div className="flex items-end justify-center gap-1 h-9 px-2">
                  {spectrumBars.map((heightPct, idx) => (
                    <span
                      key={idx}
                      className={`w-1.5 rounded-full transition-all duration-75 ${
                        isSpeaking
                          ? 'bg-gradient-to-t from-sky-400 via-emerald-300 to-amber-300'
                          : isLoadingAudio
                          ? 'bg-sky-400/50 animate-pulse'
                          : 'bg-slate-800'
                      }`}
                      style={{
                        height: isSpeaking
                          ? `${heightPct}%`
                          : isLoadingAudio
                          ? `${30 + ((idx * 17) % 45)}%`
                          : '20%',
                      }}
                    />
                  ))}
                </div>

                {/* Primary Audio Controls Row */}
                <div className="flex flex-wrap items-center justify-center gap-2 pt-1">
                  <button
                    type="button"
                    onClick={handleToggleSpeech}
                    className={`inline-flex items-center gap-1.5 rounded-xl px-4 py-2.5 text-xs font-extrabold transition-all whitespace-nowrap shrink-0 cursor-pointer shadow ${
                      isSpeaking
                        ? 'bg-rose-500 text-white hover:bg-rose-400'
                        : 'bg-sky-400 text-slate-950 hover:bg-sky-300'
                    }`}
                  >
                    {isSpeaking ? (
                      <>
                        <Square className="h-3.5 w-3.5 fill-current" />
                        Pausar Voz
                      </>
                    ) : isLoadingAudio ? (
                      <>
                        <Loader2 className="h-3.5 w-3.5 animate-spin" />
                        Ouvir Mestre Orion
                      </>
                    ) : (
                      <>
                        <Play className="h-3.5 w-3.5 fill-current" />
                        Ouvir Mestre Orion
                      </>
                    )}
                  </button>

                  <button
                    type="button"
                    onClick={() => startMasterVoice(currentSlide, playbackRate)}
                    className="inline-flex items-center gap-1 rounded-xl border border-slate-700 bg-slate-800 px-2.5 py-2.5 text-xs font-bold text-slate-200 hover:bg-slate-700 whitespace-nowrap shrink-0 cursor-pointer"
                    title="Repetir narração deste slide"
                  >
                    <RotateCcw className="h-3.5 w-3.5" />
                    Repetir
                  </button>

                  <button
                    type="button"
                    onClick={() => {
                      const nextRate = playbackRate === 1.0 ? 1.15 : 1.0;
                      setPlaybackRate(nextRate);
                      if (isSpeaking) {
                        startMasterVoice(currentSlide, nextRate);
                      }
                    }}
                    className="rounded-xl border border-slate-700 bg-slate-800 px-2.5 py-2.5 font-mono text-xs font-bold text-amber-300 hover:bg-slate-700 whitespace-nowrap shrink-0 cursor-pointer"
                  >
                    {playbackRate === 1.0 ? '1.0x' : '1.15x'}
                  </button>
                </div>

                {voiceError && (
                  <p className="text-[11px] text-center text-amber-300 bg-amber-950/40 border border-amber-500/30 rounded-lg px-2.5 py-1.5">
                    {voiceError}
                  </p>
                )}
              </div>
            </div>
          </div>

          {/* Right Column: Animated Concept Hologram + Spoken Lesson Slides + Golden Rules */}
          <div className="lg:col-span-8 flex flex-col justify-between space-y-5">
            <MasterHologramDiagram
              type={masterBriefing.animationType}
              accentHex={category.accentHex}
              activeSlideIndex={slideIndex}
            />

            {currentSlide && (
              <div className="rounded-2xl border-2 border-slate-700/90 bg-slate-900/95 p-5 space-y-3.5 shadow-lg">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <h3 className="font-display text-lg sm:text-xl font-extrabold text-amber-300">
                    {currentSlide.headline}
                  </h3>
                  <div className="flex items-center gap-1.5">
                    {masterBriefing.slides.map((s, idx) => (
                      <button
                        key={s.id}
                        type="button"
                        onClick={() => handleSelectSlide(idx)}
                        className={`px-3 py-1 rounded-lg text-xs font-extrabold transition-colors cursor-pointer ${
                          idx === slideIndex
                            ? 'bg-amber-400 text-slate-950'
                            : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
                        }`}
                      >
                        Parte {idx + 1}
                      </button>
                    ))}
                  </div>
                </div>

                <p className="text-sm sm:text-base text-slate-100 leading-relaxed bg-slate-950/80 border border-slate-800 rounded-xl p-4">
                  “{currentSlide.spokenNarration}”
                </p>

                <div className="rounded-xl border border-emerald-500/40 bg-emerald-950/30 px-4 py-2.5 flex flex-wrap items-center justify-between gap-2">
                  <span className="text-xs font-mono font-bold text-emerald-300">
                    ⚡ REGRA VISUAL: {currentSlide.visualRule}
                  </span>
                  <div className="flex flex-wrap items-center gap-1.5">
                    {currentSlide.examKeywords.map((kw) => (
                      <span
                        key={kw}
                        className="rounded-md bg-slate-900/90 border border-emerald-500/30 px-2 py-0.5 text-[11px] font-mono text-emerald-200"
                      >
                        {kw}
                      </span>
                    ))}
                  </div>
                </div>
              </div>
            )}

            <div className="rounded-2xl border border-amber-400/40 bg-slate-900/80 p-4 space-y-2">
              <p className="text-xs font-extrabold uppercase tracking-wider text-amber-400">
                ★ As 3 Regras de Ouro desta Fase na Prova GAIL:
              </p>
              <ul className="space-y-1.5 text-xs sm:text-sm text-slate-200">
                {masterBriefing.goldenRules.map((rule) => (
                  <li key={rule} className="flex items-start gap-2">
                    <span className="text-amber-400 font-black">•</span>
                    <span>{rule}</span>
                  </li>
                ))}
              </ul>
            </div>

            <div className="flex flex-wrap items-center justify-between gap-3 pt-1">
              <div className="flex items-center gap-2">
                <button
                  type="button"
                  disabled={slideIndex === 0}
                  onClick={() => handleSelectSlide(Math.max(0, slideIndex - 1))}
                  className={`inline-flex items-center gap-1 rounded-xl border px-3.5 py-2.5 text-xs font-bold whitespace-nowrap shrink-0 ${
                    slideIndex === 0
                      ? 'border-slate-800 bg-slate-900 text-slate-600 cursor-not-allowed'
                      : 'border-slate-700 bg-slate-800 text-slate-200 hover:bg-slate-700 cursor-pointer'
                  }`}
                >
                  <ChevronLeft className="h-4 w-4" />
                  Lição Anterior
                </button>

                {slideIndex < masterBriefing.slides.length - 1 && (
                  <button
                    type="button"
                    onClick={() => handleSelectSlide(slideIndex + 1)}
                    className="inline-flex items-center gap-1 rounded-xl border border-sky-400/50 bg-sky-500/20 px-4 py-2.5 text-xs font-extrabold text-sky-300 hover:bg-sky-500/30 whitespace-nowrap shrink-0 cursor-pointer"
                  >
                    Próxima Lição ({slideIndex + 2}/{masterBriefing.slides.length})
                    <ChevronRight className="h-4 w-4" />
                  </button>
                )}
              </div>

              <button
                type="button"
                onClick={handleBeginBattle}
                className="inline-flex items-center gap-2 rounded-xl bg-gradient-to-r from-amber-400 to-orange-500 px-7 py-3.5 text-sm font-extrabold text-slate-950 hover:brightness-110 transition-all shadow-xl whitespace-nowrap shrink-0 cursor-pointer"
              >
                <Swords className="h-4 w-4" />
                Estou Pronto: Enfrentar {category.bossName}!
              </button>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
