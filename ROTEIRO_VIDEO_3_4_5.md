# Jogo da Certificação — Roteiro de Produção Híbrida (Opções 3 + 4 + 5)

A abertura do **Jogo da Certificação** foi construída como uma arquitetura **3 em 1** — **sem nenhuma imagem estática estilo slideshow**:

- **Opção 3 (Já ativa hoje!):** Motion Graphics 100% animado em português (portais dourados rotativos, partículas luminosas, medalhões das 5 Classes de Mestres, evolução da Cidadela Era I → IV em combate contra o Chefe de Prova, portais Google Cloud & Anthropic Claude, placar animado em equipe e brasão **`JOGO DA CERTIFICAÇÃO`**) rodando tanto no vídeo `artifacts/video/intro.mp4` (30 fps) quanto ao vivo em 60 fps no `<canvas>` do navegador.
- **Opção 4 (Veo 3 / Google Flow / Gemini / Runway):** Encaixe automático de até **3 clipes 3D cinematográficos** de transformação real nos Atos 2, 3 e 4.
- **Opção 5 (Apresentador / Mestre falando em português — HeyGen / Veo 3):** Encaixe automático do vídeo de um apresentador falando diretamente para a câmera em português natural em **Picture-in-Picture com moldura dourada** + redução automática da trilha sonora (*sidechain ducking*) sempre que ele fala!

---

## Parte 1 — Clipes 3D de Movimento Real (Opção 4 · Veo 3 / Flow)

Gere de **1 a 3 clipes curtos (5 a 8 segundos, formato 16:9, sem narração/texto em tela)** na sua ferramenta preferida (**Google Flow / Veo 3**, **Gemini**, **Kling** ou **Runway**) e salve com estes nomes (ou suba os `.mp4` direto no chat que eu monto tudo!):

### 1. `media_inputs/veo_transform.mp4` — Ato 2 (Transformação em Mestres · 5–8s)
- **O que mostra:** Profissionais comuns atravessando um portal dourado luminoso e se transformando em Mestres Certificados em movimento real 3D.
- **Prompt pronto (em inglês para melhor resultado no Veo 3):**
  > `Cinematic 3D painterly fantasy film shot, 16:9 widescreen. Three diverse modern professionals walk forward through a swirling glowing golden portal of arcane light rings. As they step through the light barrier, their everyday office attire seamlessly transforms into ornate sapphire-and-gold Knowledge Master armor and robes while their laptops turn into luminous floating crystal books. Smooth orbital camera motion, floating golden embers, epic inspiring mood, no text, no speech, no watermark.`

### 2. `media_inputs/veo_battle.mp4` — Ato 3 (Batalha pelo Conhecimento · 5–8s)
- **O que mostra:** Mestres defendendo uma cidadela que evolui com raios dourados contra um chefe colossal.
- **Prompt pronto:**
  > `Sweeping epic strategy game 3D cinematic, 16:9 widescreen. On a grand stone bridge before a sunlit marble-and-gold citadel in the clouds, armored Knowledge Masters channel golden beams of light against a towering crystalline shadow boss. Golden energy arcs upgrade the castle spires from stone to radiant gold. Smooth dynamic crane camera tracking, volumetric sunlight rays, Arcane meets Age of Empires style, no text, no speech, no watermark.`

### 3. `media_inputs/veo_realms.mp4` — Ato 4 (Portais Google Cloud & Anthropic · 5–8s)
- **O que mostra:** Equipe de 5 Mestres diante dos dois grandes portais luminosos (azul safira e âmbar terracota).
- **Prompt pronto:**
  > `Wide heroic 3D cinematic shot, 16:9 widescreen. Five diverse Knowledge Masters stand together on a grand marble balcony overlooking a floating sky archipelago with two colossal glowing portals ahead: a sapphire-blue portal on the left and a warm terracotta-gold portal on the right. Banners wave in the wind, slow cinematic push-in camera, uplifting sunrise lighting, no text, no speech, no watermark.`

---

## Parte 2 — Apresentador / Mestre Falando em Português (Opção 5 · HeyGen / Veo 3)

Se quiser um **apresentador realista ou Mestre falando direto com a sua equipe** (~20–24 segundos, formato `16:9` ou quadrado, **com áudio em português brasileiro natural**):

- **Arquivo de destino:** `media_inputs/apresentador.mp4`
- **Roteiro pronto em português natural (para colar no HeyGen, Synthesia ou Veo 3):**

> *"Bem-vindo ao **Jogo da Certificação**! Aqui você deixa as apostilas cansativas de lado e aprende na prática, jogando. Escolha sua Classe de Mestre, enfrente chefes baseados em cenários reais de prova e evolua sua cidadela a cada conquista — com sua campanha salva na nuvem e desafios ao vivo com toda a equipe. Escolha sua trilha de Google Cloud ou Anthropic Claude e conquiste sua certificação!"*

**Dica de configuração no HeyGen / Synthesia:**
- Idioma: **Português (Brasil)** — voz natural entusiasmada (ritmo `1.05x`, ~20–22 segundos).
- Fundo: escuro azul-marinho / estúdio futurista quente (combina perfeitamente com a moldura dourada do Motion Graphics!).

---

## Parte 3 — Como montar o vídeo definitivo em 1 comando

Assim que você colocar qualquer combinação desses arquivos dentro da pasta `media_inputs/` (pode ser só o apresentador, só 1 clipe do Veo 3, ou todos os 4 juntos!), basta rodar:

```bash
python3 scripts/compose_intro_video.py
```

O script [compose_intro_video.py](scripts/compose_intro_video.py) automaticamente:
1. Renderiza os **Motion Graphics 30 fps em português** (Opção 3),
2. Encaixa os clipes do **Veo 3** nos Atos 2, 3 e 4 sob as molduras douradas e títulos animados (Opção 4),
3. Posiciona o **Apresentador** em estúdio Picture-in-Picture com borda dourada e faz *sidechain ducking* automático na trilha sonora para a voz ficar cristalina (Opção 5),
4. Atualiza `artifacts/video/intro.mp4` pronto para publicação imediata (`npx firebase-tools deploy --only hosting`).

*(Ou simplesmente suba os arquivos `.mp4` aqui no chat que eu rodo o montador, testo tudo e já publico no GitHub para você!)*
