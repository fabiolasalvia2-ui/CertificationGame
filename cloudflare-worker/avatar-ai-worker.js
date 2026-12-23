/**
 * CertLegend — Free AI Worker v2.2 (Cloudflare Workers AI)
 *   1) POST /         -> AI Avatar Forge (FLUX.2 Klein 4B image-to-image & text-to-image)
 *   2) POST /tutor    -> Mestre Orion Ao Vivo (Llama 3.3 70B FP8 Fast + Llama 4 Scout fallback)
 *   3) GET  /health   -> Live health & capabilities check
 *
 * Free tier: 10,000 Neurons/day — NO credit card required!
 * Setup in Cloudflare Dashboard:
 *   1. Workers & Pages -> jogo-certificacao-avatar-ai -> Edit code -> Paste & Deploy
 *   2. Settings -> Bindings -> Workers AI -> Variable name: AI -> Deploy
 */

const ALLOWED_ORIGIN_PATTERNS = [
  /^https:\/\/(www\.)?certlegend\.com\.br$/i,
  /^https:\/\/jogodacertificacao\.web\.app$/i,
  /^https:\/\/jogodacertificacao\.firebaseapp\.com$/i,
  /^http:\/\/localhost(:\d+)?$/i,
  /^http:\/\/127\.0\.0\.1(:\d+)?$/i,
];

const ALLOWED_IMAGE_MODELS = new Set([
  '@cf/black-forest-labs/flux-2-klein-4b',
  '@cf/black-forest-labs/flux-2-klein-9b',
  '@cf/black-forest-labs/flux-1-schnell',
]);

const TUTOR_MODELS = [
  '@cf/meta/llama-3.3-70b-instruct-fp8-fast',
  '@cf/meta/llama-4-scout-17b-16e-instruct',
  '@cf/mistralai/mistral-small-3.1-24b-instruct',
];

function getCorsHeaders(request) {
  const origin = request.headers.get('Origin') || '';
  const allowed = ALLOWED_ORIGIN_PATTERNS.some((re) => re.test(origin));
  return {
    'Access-Control-Allow-Origin': allowed ? origin : 'https://certlegend.com.br',
    'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type, Authorization',
    'Access-Control-Max-Age': '86400',
    'Vary': 'Origin',
  };
}

function jsonResponse(data, status, corsHeaders) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { 'Content-Type': 'application/json; charset=utf-8', ...corsHeaders },
  });
}

function base64ToBlob(b64, mimeType = 'image/jpeg') {
  const clean = String(b64 || '').replace(/^data:[^;]+;base64,/, '');
  const bin = atob(clean);
  const bytes = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
  return new Blob([bytes], { type: mimeType });
}

function hasValidFirebaseTokenShape(authHeader) {
  if (!authHeader || !authHeader.startsWith('Bearer ')) return false;
  const token = authHeader.slice(7).trim();
  const parts = token.split('.');
  if (parts.length !== 3) return false;
  try {
    const pad = parts[1].replace(/-/g, '+').replace(/_/g, '/');
    const payload = JSON.parse(atob(pad + '='.repeat((4 - (pad.length % 4)) % 4)));
    const nowSec = Math.floor(Date.now() / 1000);
    return payload && payload.aud === 'jogodacertificacao' && Number(payload.exp || 0) > nowSec - 60;
  } catch {
    return false;
  }
}

async function handleTutor(env, body, cors) {
  const certName = String(body?.certName || 'Certificação Cloud/IA').slice(0, 120);
  const questionPrompt = String(body?.prompt || '').trim().slice(0, 1400);
  const chosenOption = String(body?.chosenOption || '').trim().slice(0, 500);
  const correctOption = String(body?.correctOption || '').trim().slice(0, 600);
  const explanation = String(body?.explanation || '').trim().slice(0, 900);
  const userFollowUp = String(body?.userMessage || '').trim().slice(0, 400);
  const history = Array.isArray(body?.history) ? body.history.slice(-4) : [];

  if (!questionPrompt) {
    return jsonResponse({ ok: false, error: 'Contexto da questão obrigatório.' }, 400, cors);
  }

  const systemPrompt = [
    'Você é o Mestre Orion, mentor sábio e didático do "CertLegend — O Jogo da Certificação" (criado por Fabio Lasalvia).',
    'Responda SEMPRE em português do Brasil claro, direto, encorajador e memorável (máximo 170 palavras).',
    'Sua missão quando um estudante erra ou pede ajuda é:',
    '1) Usar uma analogia simples do dia a dia ou empresa real;',
    '2) Mostrar claramente por que a resposta certa vence a pegadinha da prova oficial;',
    '3) Fechar com 1 regra de ouro curta para nunca mais errar na prova.',
    'Nunca invente recursos fora do escopo da questão; mantenha o rigor técnico da certificação.'
  ].join('\n');

  const contextBlock = [
    `Certificação: ${certName}`,
    `Questão: ${questionPrompt}`,
    chosenOption ? `Resposta escolhida pelo estudante: ${chosenOption}` : '',
    correctOption ? `Gabarito oficial: ${correctOption}` : '',
    explanation ? `Base técnica oficial: ${explanation}` : '',
  ].filter(Boolean).join('\n');

  const messages = [
    { role: 'system', content: systemPrompt },
    { role: 'user', content: `Contexto da questão atual:\n${contextBlock}\n\n${userFollowUp || 'Mestre Orion, me explique isso de outro jeito com uma analogia prática e como evitar a pegadinha na prova!'}` },
  ];

  history.forEach((h) => {
    if (h && (h.role === 'user' || h.role === 'assistant') && typeof h.content === 'string') {
      messages.push({ role: h.role, content: h.content.slice(0, 500) });
    }
  });
  if (history.length && userFollowUp) {
    messages.push({ role: 'user', content: userFollowUp });
  }

  let lastErr = 'Erro no Tutor IA.';
  for (const modelId of TUTOR_MODELS) {
    try {
      const aiResp = await env.AI.run(modelId, {
        messages,
        max_tokens: 360,
        temperature: 0.45,
      });
      const reply = String(aiResp?.response || aiResp?.choices?.[0]?.message?.content || '').trim();
      if (reply) {
        return jsonResponse({ ok: true, model: modelId, reply }, 200, cors);
      }
      lastErr = `Modelo ${modelId} retornou resposta vazia.`;
    } catch (err) {
      lastErr = String(err?.message || err || lastErr);
    }
  }
  return jsonResponse({ ok: false, error: lastErr }, 502, cors);
}

export default {
  async fetch(request, env) {
    const cors = getCorsHeaders(request);

    if (request.method === 'OPTIONS') {
      return new Response(null, { status: 204, headers: cors });
    }

    const url = new URL(request.url);

    // Health check endpoint
    if (request.method === 'GET' && (url.pathname === '/' || url.pathname === '/health')) {
      return jsonResponse(
        {
          ok: true,
          version: '2.2',
          service: 'certlegend-ai-worker',
          aiBindingReady: Boolean(env && env.AI),
          tutorReady: Boolean(env && env.AI),
          defaultModel: '@cf/black-forest-labs/flux-2-klein-4b',
          tutorModels: TUTOR_MODELS,
          models: Array.from(ALLOWED_IMAGE_MODELS),
        },
        200,
        cors
      );
    }

    if (request.method !== 'POST') {
      return jsonResponse({ ok: false, error: 'Use POST / (avatar) ou POST /tutor (Mestre Orion IA).' }, 405, cors);
    }

    const origin = request.headers.get('Origin') || '';
    if (origin && !ALLOWED_ORIGIN_PATTERNS.some((re) => re.test(origin))) {
      return jsonResponse({ ok: false, error: 'Origem não autorizada.' }, 403, cors);
    }

    if (!env || !env.AI) {
      return jsonResponse(
        {
          ok: false,
          error: 'Binding AI não configurado neste Worker. Em Settings -> Bindings -> Add -> Workers AI -> Variable name: AI.',
        },
        500,
        cors
      );
    }

    let body;
    try {
      body = await request.json();
    } catch {
      return jsonResponse({ ok: false, error: 'Corpo JSON inválido.' }, 400, cors);
    }

    // Route 2: Mestre Orion Ao Vivo Tutor (allows signed-in users and verified origin guests)
    if (url.pathname === '/tutor' || body?.action === 'tutor') {
      return handleTutor(env, body, cors);
    }

    // Route 1: AI Avatar Forge (requires Firebase auth token to protect daily image quota)
    if (!hasValidFirebaseTokenShape(request.headers.get('Authorization') || '')) {
      return jsonResponse({ ok: false, error: 'Faça login no CertLegend para gerar avatares com IA.' }, 401, cors);
    }

    const prompt = String(body?.prompt || '').trim().slice(0, 1200);
    if (!prompt) {
      return jsonResponse({ ok: false, error: 'Prompt obrigatório.' }, 400, cors);
    }

    const requestedModel = String(body?.model || '@cf/black-forest-labs/flux-2-klein-4b').trim();
    const model = ALLOWED_IMAGE_MODELS.has(requestedModel) ? requestedModel : '@cf/black-forest-labs/flux-2-klein-4b';
    const imageBase64 = typeof body?.imageBase64 === 'string' && body.imageBase64.length > 100 ? body.imageBase64 : '';
    const seed = Number.isFinite(Number(body?.seed)) ? Math.abs(Math.floor(Number(body?.seed))) % 2147483647 : Math.floor(Math.random() * 1000000);

    if (imageBase64.length > 650000) {
      return jsonResponse({ ok: false, error: 'Imagem de referência muito grande (máx. 480x480 JPEG).' }, 413, cors);
    }

    try {
      let resp;
      if (model === '@cf/black-forest-labs/flux-1-schnell') {
        resp = await env.AI.run(model, { prompt, steps: 4, seed });
      } else {
        const form = new FormData();
        form.append('prompt', prompt);
        form.append('width', '512');
        form.append('height', '512');
        form.append('seed', String(seed));
        if (imageBase64) {
          const blob = base64ToBlob(imageBase64, 'image/jpeg');
          form.append('input_image_0', blob, 'selfie.jpg');
        }
        const formReq = new Response(form);
        resp = await env.AI.run(model, {
          multipart: {
            body: formReq.body,
            contentType: formReq.headers.get('content-type'),
          },
        });
      }

      const b64Out = resp && typeof resp.image === 'string' ? resp.image : '';
      if (!b64Out) {
        return jsonResponse({ ok: false, error: 'O modelo não retornou imagem.' }, 502, cors);
      }

      return jsonResponse({ ok: true, model, mimeType: 'image/jpeg', image: b64Out }, 200, cors);
    } catch (err) {
      return jsonResponse(
        {
          ok: false,
          error: String(err?.message || err || 'Erro ao executar Cloudflare Workers AI.'),
          model,
        },
        502,
        cors
      );
    }
  },
};
