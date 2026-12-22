# Certification Game — Pacote de Prompts para Vídeo 3D no Veo 3 / Flow

O **Certification Game** já vem com um vídeo introdutório HD pronto (`artifacts/video/intro.mp4`, 1280×720, 52.4s, com narração PT-BR, trilha épica ducked e legendas) + um **player híbrido** (`<video src="/video/intro.mp4">` na web e fallback interativo offline).

Quando você quiser fazer um **upgrade cinematográfico para animação 3D completa com Veo 3 / Google Flow**, basta gerar os 5 clipes abaixo, juntá-los em `artifacts/video/intro.mp4` e publicar novamente — **o jogo já está preparado de forma plug-and-play**, sem precisar alterar nenhuma linha de código!

---

## Como usar no Veo 3 / Google Flow (ou Gemini)

- **Proporção:** `16:9` (widescreen)
- **Resolução:** `1080p` ou `720p` (`1280x720`, 24–30 fps)
- **Áudio:** Gere **sem narração em inglês** (ou desative a fala do Veo) para depois combinar com a narração oficial em português (`public/audio/orion/intro_trailer.mp3`) e a trilha (`public/audio/bgm/bgm_campanha.mp3`), mantendo 100% de sincronia!
- **Dica de consistência visual:** Em **Google Flow** (*Frames to Video* / *Ingredients to Video*), você pode enviar as 5 ilustrações HD já geradas em `public/assets/empires/intro_scene1.webp` até `intro_scene5.webp` como **frame inicial (Keyframes)** de cada cena!

---

## As 5 Cenas do Trailer (Roteiro + Prompts Veo 3)

### Cena 1 — O Desafio do Estudo (`0:00 – 0:09.6`, ~8–10s)
- **Narração PT-BR:** *"Se preparar para uma certificação em IA não precisa ser uma maratona solitária de PDFs intermináveis."*
- **Keyframe de referência:** `public/assets/empires/intro_scene1.webp`
- **Prompt Veo 3 (copie e cole em inglês):**
  > `Cinematic 3D stylized painterly film shot, warm dusk lighting. A diverse modern tech professional sits in a dimly lit home office surrounded by floating translucent PDF pages, thick study binders, and glowing blue laptop screens showing cloud architecture diagrams. Slow dramatic dolly-in camera movement toward the laptop screen as golden magical dust particles begin rising softly from the keyboard, signaling an impending adventure. Rich painterly textures, shallow depth of field, atmospheric volumetric light, 16:9 widescreen, no text, no watermark.`

---

### Cena 2 — A Transformação em Mestres (`0:09.6 – 0:21.3`, ~10–12s)
- **Narração PT-BR:** *"Bem-vindo ao Certification Game — onde cada conceito dominado forja sua armadura e transforma profissionais em Mestres Certificados."*
- **Keyframe de referência:** `public/assets/empires/intro_scene2.webp`
- **Prompt Veo 3 (copie e cole em inglês):**
  > `Epic cinematic 3D transformation sequence, painterly fantasy meets modern technology. Three diverse everyday office professionals step forward through a swirling luminous golden portal of runes and glowing neural constellations. As they cross the golden light barrier, their casual office clothes seamlessly morph into ornate blue-and-gold Knowledge Master robes and regal arcane armor, while their laptops transform into floating glowing crystal grimoires and holographic staff emblems. Smooth sweeping orbital camera push-out, shimmering golden embers, inspiring heroic lighting, 16:9 widescreen, no text, no watermark.`

---

### Cena 3 — Batalha pelo Conhecimento (`0:21.3 – 0:32.2`, ~10–11s)
- **Narração PT-BR:** *"Ouça o Conselho dos Mestres, derrote chefes baseados em cenários reais de prova e veja sua cidadela evoluir a cada vitória."*
- **Keyframe de referência:** `public/assets/empires/intro_scene3.webp`
- **Prompt Veo 3 (copie e cole em inglês):**
  > `Sweeping epic strategy game cinematic, painterly 3D fantasy world. On a monumental sunlit stone bridge leading to an evolving golden-marble cloud citadel, Knowledge Master heroes in sapphire and gold cloaks channel luminous cyan and golden shields of logic against a towering shadowy crystalline Chimera boss representing AI hallucinations. In the sunlit sky above, golden energy arcs upgrade the fortress towers from stone to radiant crystal spires. Smooth left-to-right tracking crane shot, dramatic volumetric god rays, dynamic particles, Age of Empires meets Arcane style, 16:9 widescreen, no text, no watermark.`

---

### Cena 4 — Equipe & Múltiplos Reinos (`0:32.2 – 0:43.3`, ~10–11s)
- **Narração PT-BR:** *"Treine com repetição inteligente, desafie colegas ao vivo e conquiste múltiplos reinos — de Google Cloud a Anthropic Claude."*
- **Keyframe de referência:** `public/assets/empires/intro_scene4.webp`
- **Prompt Veo 3 (copie e cole em inglês):**
  > `Wide heroic cinematic 3D shot on a grand marble terrace overlooking an endless floating archipelago in the clouds. A diverse team of five armored Knowledge Masters stands shoulder-to-shoulder gazing toward two colossal glowing stone archways in the sky: on the left, a brilliant sapphire-blue archway pulsing with cloud constellations; on the right, a warm terracotta-amber archway glowing with golden geometric rays. Banners flutter in the wind, slow push-in from behind the heroes revealing the vast horizon of realms to conquer. Painterly AAA game trailer quality, 16:9 widescreen, no text, no watermark.`

---

### Cena 5 — Portal das Certificações / Finale (`0:43.3 – 0:52.4`, ~8–10s)
- **Narração PT-BR:** *"Escolha sua trilha. Erga seu império. Conquiste sua certificação."*
- **Keyframe de referência:** `public/assets/empires/intro_scene5.webp`
- **Prompt Veo 3 (copie e cole em inglês):**
  > `Triumphant sunrise finale cinematic shot, painterly 3D AAA trailer aesthetic. Five diverse Knowledge Masters — a Quantum Architect, a Prompt Mage, an Ethics Guardian, an Agent Engineer, and an Imperial Strategist — stand heroically together atop a sunlit golden citadel balcony overlooking a radiant archipelago. Floating crystal books, golden holographic badges, and warm sunlight rays rise behind them into a clean open upper sky space framed by a subtle glowing golden laurel wreath. Slow majestic camera pull-back, floating golden sparks, uplifting victorious mood, 16:9 widescreen, no text, no watermark.`

---

## Como substituir o vídeo no jogo (Plug-and-Play)

Depois de baixar os 5 clipes gerados no Veo 3 (`scene1.mp4` ... `scene5.mp4`), você pode juntá-los com a narração oficial e trilha já presentes no repositório usando FFmpeg (ou qualquer editor como CapCut / Premiere / Clipchamp):

```bash
# 1. Concatene os 5 clipes (1280x720, 30fps) e aplique a narração + trilha do jogo:
ffmpeg -y \
  -i scene1.mp4 -i scene2.mp4 -i scene3.mp4 -i scene4.mp4 -i scene5.mp4 \
  -i public/audio/orion/intro_trailer.mp3 \
  -stream_loop -1 -i public/audio/bgm/bgm_campanha.mp3 \
  -filter_complex "
    [0:v]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=30,setsar=1[v0];
    [1:v]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=30,setsar=1[v1];
    [2:v]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=30,setsar=1[v2];
    [3:v]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=30,setsar=1[v3];
    [4:v]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=30,setsar=1[v4];
    [v0][v1][v2][v3][v4]concat=n=5:v=1:a=0[vout];
    [5:a]aresample=44100,volume=1.15,asplit=2[vsc][vmix];
    [6:a]aresample=44100,volume=0.26[bgm];
    [bgm][vsc]sidechaincompress=threshold=0.04:ratio=4.5:attack=40:release=420[bgm_duck];
    [bgm_duck][vmix]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.95[aout]
  " \
  -map "[vout]" -map "[aout]" \
  -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -movflags +faststart \
  -c:a aac -b:a 160k -shortest \
  artifacts/video/intro.mp4
```

```bash
# 2. Envie para o GitHub e publique no Firebase Hosting:
git add artifacts/video/intro.mp4
git commit -m "Atualizar trailer introdutorio com versao 3D Veo 3"
git push origin main
npx firebase-tools deploy --only hosting
```

O player da tela inicial (`#intro-video` em `artifacts/gail_empires_template.html`) passará a tocar automaticamente o seu novo vídeo Veo 3 em `https://jogodacertificacao.web.app/video/intro.mp4`!
