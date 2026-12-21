# Firebase (100% Nuvem) — Guia de Publicação do GAIL Empires

O projeto já está conectado ao seu Firebase **`jogodacertificacao`** em modo **100% Cloud-First** (sem dados locais de campanha):

- **Firebase Authentication:** Login com **Conta Google** (pessoal ou Workspace corporativo) + **E-mail e Senha** + **"Esqueci minha senha"** automático.
- **Cloud Firestore (`users/{uid}/campaigns/{certId}`):** Cada usuário tem a **sua própria campanha individual** salva na nuvem (ilhas, questões dominadas, revisão adaptativa, flags, simulados e histórico) — funciona em qualquer computador ou celular sem perder nada.
- **Ranking da Equipe (`leaderboard/{uid}`):** Placar compartilhado entre todos os usuários autenticados.
- **Multiplayer ao Vivo (`mp_rooms/{roomCode}`):** Salas PvP e Co-op em tempo real direto no **Cloud Firestore** (`onSnapshot` + `runTransaction`), **sem precisar pagar nem manter servidor Node ligado**!

---

## Como publicar na URL pública `https://jogodacertificacao.web.app` (2 minutos)

No seu computador (com Node.js instalado), dentro da pasta do repositório clonado (`CertificationGame`):

```bash
# 1. Baixe a última versão do GitHub
git pull origin main

# 2. Faça login no Firebase CLI (abre o navegador uma única vez)
npx firebase-tools login

# 3. Publique o jogo + regras de segurança no Firebase Hosting
npx firebase-tools deploy
```

Pronto! O jogo ficará publicado em:
- **`https://jogodacertificacao.web.app`** (e `https://jogodacertificacao.firebaseapp.com`)

---

## Como seus colegas entram e jogam
1. Mande o link **`https://jogodacertificacao.web.app`** (ou o link direto de uma sala Multiplayer: `https://jogodacertificacao.web.app/?room=GAIL-XXXX`).
2. Cada colega clica em **🔑 Entrar / Criar Conta** e escolhe **Continuar com Conta Google** ou **Criar Conta (E-mail + Senha)**.
3. Cada um joga a **sua própria campanha individual** (100% isolada e salva na nuvem) e compete no **Ranking da Equipe** e nas **Salas Multiplayer ao Vivo**!

---

## Checklist rápido no Firebase Console (já conferido)
- [x] **Firestore Database** criado em `southamerica-east1` com as regras de `firestore.rules` publicadas.
- [x] **Authentication → Sign-in method:** **E-mail/senha** e **Google** ativados.
- [x] **Config Web** gravada em `content/firebase-config.json` e vinculada em `.firebaserc` + `firebase.json`.
- *(Opcional)* Se você hospedar em um domínio próprio além de `.web.app`, adicione esse domínio em **Authentication → Settings → Authorized domains**.
