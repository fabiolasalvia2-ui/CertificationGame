# GAIL Empires — Guia Rápido do Multiplayer

O **GAIL Empires** agora possui **3 modos Multiplayer** integrados no mesmo jogo:

1. **🌐 Sala Online ao Vivo (2 a 30 jogadores · PvP ou Co-op):**
   - Servidor Express + Server-Sent Events (`server/multiplayerRooms.ts` montado em `server.ts`).
   - Funciona por HTTP padrão (atravessa firewalls corporativos sem precisar de portas WebSocket especiais).
   - Suporta **PvP (Duelo de Castelos)** com bônus de velocidade e **Co-op (Cerco em Equipe)** com barra de HP compartilhada do Mega-Chefe, pódio final e revanche.
2. **🤖 Duelo Instantâneo vs Rival IA (100% offline ou online):**
   - Funciona mesmo abrindo o arquivo `.html` standalone sem servidor — dispute PvP ou Co-op contra *Escudeiro Cloud (65%)*, *Cavaleiro Vertex (80%)* ou *Arquiteto Imperial (92%)*.
3. **🔗 Desafio Assíncrono por Código (`GAILCH1-...`, sem servidor):**
   - Jogue 5, 10 ou 14 ondas, copie o código gerado no pódio e mande no WhatsApp/Slack — qualquer colega cola o código no jogo e disputa as **mesmas questões** contra o seu fantasma de tempo real!

---

## Rodar na sua máquina ou rede local da empresa

```bash
npm install --legacy-peer-deps
npm run dev
```

Depois abra no navegador:
- **GAIL Empires Multiplayer:** `http://localhost:3000/empires`
- **Link de convite direto para uma sala:** `http://localhost:3000/empires?room=GAIL-7K3M`

---

## Publicar online com URL pública (2 minutos)

O repositório já inclui um **`Dockerfile`** pronto para qualquer hospedagem com suporte a Docker/Node:

- **Render.com (Free/Starter):** *New → Web Service → Conecte `fabiolasalvia2-ui/CertificationGame` → Runtime: Docker → Deploy*.
- **Railway / Fly.io:** basta apontar o repositório GitHub (porta `3000` / `$PORT` detectada automaticamente).
- **Google Cloud Run (via CLI no seu computador):**
  ```bash
  gcloud run deploy gail-empires --source . --region southamerica-east1 --allow-unauthenticated
  ```

Depois de publicar, qualquer colega abre `https://SEU-DOMINIO/empires` (ou cola `https://SEU-DOMINIO` no campo **Servidor da Arena** dentro do `.html` offline) para criar e entrar em salas ao vivo!
