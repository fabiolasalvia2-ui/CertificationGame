# Firebase (100% na Nuvem) — Guia de Publicação do Jogo da Certificação

O **Jogo da Certificação** (com a abertura animada em Motion Graphics `/video/intro.mp4` + Salão dos Reinos Google Cloud & Anthropic Claude + **Império GAIL**) já está conectado ao seu projeto Firebase **`jogodacertificacao`** em modo **100% na nuvem** (sem dados locais de campanha):

- **Firebase Authentication:** Login com **Conta Google** (pessoal ou Workspace corporativo) + **E-mail e Senha** + **"Esqueci minha senha"** automático.
- **Cloud Firestore (`users/{uid}/campaigns/{certId}`):** Cada usuário tem a **sua própria campanha individual** salva na nuvem (ilhas, questões dominadas, revisão adaptativa, flags, simulados e histórico) — funciona em qualquer computador ou celular sem perder nada.
- **Classificação da Equipe (`leaderboard/{uid}`):** Placar compartilhado com **Classes de Mestre** ilustradas e **Patentes Globais**.
- **Multijogador ao Vivo (`mp_rooms/{roomCode}`):** Salas PvP e Co-op em tempo real direto no **Cloud Firestore** (`onSnapshot` + `runTransaction`), **sem precisar pagar nem manter servidor Node ligado**!
- **Abertura Animada HD (`/video/intro.mp4`):** Publicada automaticamente junto com o app no Firebase Hosting — pronta para receber clipes do **Veo 3** e **Apresentador em PT-BR** via `python3 scripts/compose_intro_video.py` (veja `ROTEIRO_VIDEO_3_4_5.md`).

---

## Opção 1 (Mais Fácil — Direto no Navegador via Google Cloud Shell)

Você **não precisa instalar Git nem Node.js** no seu computador!

1. Abra o Google Cloud Shell já apontando para o seu projeto:
   **https://shell.cloud.google.com/?project=jogodacertificacao**
2. No terminal preto que abrir na parte de baixo da tela, copie e cole este bloco:

```bash
rm -rf ~/CertificationGame
git clone https://github.com/fabiolasalvia2-ui/CertificationGame.git ~/CertificationGame
cd ~/CertificationGame
npx firebase-tools login --no-localhost
```

3. Ele mostrará um link para autorizar sua conta Google do Firebase — abra o link, aceite e cole o código de volta no terminal.
4. Por fim, publique o jogo + vídeo HD + regras do Firestore com **1 comando**:

```bash
npx firebase-tools deploy --only hosting,firestore:rules
```

Pronto! Em ~20 segundos o **Jogo da Certificação** estará no ar em:
- **`https://jogodacertificacao.web.app`** (e `https://jogodacertificacao.firebaseapp.com`)

> **Para futuras atualizações** (ex.: novas certificações Anthropic ou clipes do Veo 3 / Apresentador), basta abrir o Cloud Shell e rodar:
> ```bash
> cd ~/CertificationGame && git pull origin main && npx firebase-tools deploy --only hosting,firestore:rules
> ```

---

## Opção 2 (No seu Computador com Git + Node.js)

Se preferir rodar no terminal da sua máquina:

```bash
# 1. Na primeira vez, clone o repositório (nas próximas vezes use apenas: git pull origin main)
git clone https://github.com/fabiolasalvia2-ui/CertificationGame.git
cd CertificationGame

# 2. Faça login no Firebase CLI (abre o navegador uma única vez)
npx firebase-tools login

# 3. Publique o portal, a abertura animada e as regras de segurança
npx firebase-tools deploy --only hosting,firestore:rules
```

---

## Como seus colegas entram e jogam
1. Envie o link **`https://jogodacertificacao.web.app`** (ou o link direto de uma sala Multijogador: `https://jogodacertificacao.web.app/?room=GAIL-XXXX`).
2. Na tela inicial do **Jogo da Certificação**, cada pessoa assiste à **abertura animada (24s)**, entra com **Conta Google** ou **E-mail e Senha** e escolhe seu **Avatar de Mestre** (*Arquiteta Quântica*, *Mago de Prompts*, *Guardiã da Ética*, *Engenheiro de Agentes* ou *Estrategista Imperial*).
3. Depois de entrar, acessa o **Salão dos Reinos**, escolhe a trilha (hoje **Império GAIL** jogável + 11 trilhas Google Cloud & Anthropic no catálogo) e joga a **sua própria campanha individual** salva na nuvem, além de competir na **Classificação** e nas **Salas Multijogador ao Vivo**!

---

## Checklist rápido no Firebase Console (já conferido)
- [x] **Firestore Database** criado em `southamerica-east1` com as regras de `firestore.rules` publicadas.
- [x] **Authentication → Sign-in method:** **E-mail/senha** e **Google** ativados.
- [x] **Config Web** gravada em `content/firebase-config.json` e vinculada em `.firebaserc` + `firebase.json`.
- *(Opcional)* Se você hospedar em um domínio próprio além de `.web.app`, adicione esse domínio em **Authentication → Settings → Authorized domains**.
