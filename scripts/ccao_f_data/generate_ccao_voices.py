#!/usr/bin/env python3
"""Generate all 27 Mestre Orion (ElevenLabs Marcelo) studio MP3s for CCAO-F v1.1.

Covers:
  - 21 didactic Portuguese lesson narrations (ccao_d1_1 .. ccao_d6_3)
  - 6 tactical island hint cues (hint_ccao_prompts .. hint_ccao_governanca)

Matches the approved GAIL Mestre Orion standard:
  - Voice: Marcelo (Deep & Immersive Narrator, PT-BR), ID DteIEjMXUS22aWAXO1zG
  - Model: eleven_multilingual_v2
  - Post-processing: ffmpeg atempo=1.15 (Ritmo GAIL) + studio highpass & loudnorm (-16 LUFS)
  - Output: 44.1 kHz mono 64 kbps MP3 in public/audio/ccao/ (idempotent & resumable)
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT_DIR = ROOT / "public" / "audio" / "ccao"
MANIFEST_PATH = ROOT / "content" / "ccao_voice_manifest.json"
VOICE_ID = "DteIEjMXUS22aWAXO1zG"  # Marcelo - Deep & Immersive Narrator (Mestre Orion)
MODEL_ID = "eleven_multilingual_v2"

# Phonetic note: "Clóde" yields natural PT-BR pronunciation of "Claude" on Marcelo.
SCRIPTS: list[dict[str, str]] = [
    # =========================================================================
    # DOMAIN 1: Task Definition & Prompting (15% · 3 lessons)
    # =========================================================================
    {
        "id": "ccao_d1_1",
        "kind": "lesson",
        "terr": "ccao_prompts",
        "title": "1.1 Anatomia do Prompt",
        "text": (
            "Comandante... bem-vindo à Oficina de Prompts e Clareza. "
            "Na prova da Anthropic, pedir apenas para o Clóde melhorar ou resumir gera respostas genéricas. "
            "Sempre entregue cinco pilares: objetivo claro, público-alvo, contexto interno da empresa, formato exato e restrições do que não incluir. "
            "Quanto mais claras as fronteiras... mais precisa será a resposta."
        ),
    },
    {
        "id": "ccao_d1_2",
        "kind": "lesson",
        "terr": "ccao_prompts",
        "title": "1.2 Etapas e Checkpoints",
        "text": (
            "Diante de entregas grandes e complexas, nunca peça tudo em um único prompt gigante. "
            "Divida o trabalho em etapas com pontos de revisão humana, os checkpoints. "
            "Se vários materiais nascem da mesma fonte, valide primeiro os fatos centrais. "
            "E lembre-se da armadilha: gerar ideias pede liberdade criativa... avaliar exige critérios objetivos separados."
        ),
    },
    {
        "id": "ccao_d1_3",
        "kind": "lesson",
        "terr": "ccao_prompts",
        "title": "1.3 Diagnóstico de Prompt",
        "text": (
            "Quando o Clóde entrega algo abaixo do esperado, diagnostique antes de reescrever tudo. "
            "Se a resposta chegou quase lá, faça um ajuste cirúrgico indicando exatamente o que mudar. "
            "Se após duas tentativas a melhora estagnou, edite você mesmo à mão — é mais rápido. "
            "Mas se o problema se repete toda semana... transforme o pedido em um template ou Skill."
        ),
    },

    # =========================================================================
    # DOMAIN 2: Output Evaluation & Quality Control (20% · 4 lessons)
    # =========================================================================
    {
        "id": "ccao_d2_1",
        "kind": "lesson",
        "terr": "ccao_qualidade",
        "title": "2.1 Vereditos de Adequação",
        "text": (
            "Entramos no Tribunal da Verificação, o domínio de maior peso da prova: vinte por cento. "
            "Antes de usar qualquer saída do Clóde, decida entre três vereditos: pronta para uso, precisa de revisão, ou requer correção humana direta. "
            "Cuidado com a pegadinha clássica: um texto sem erros factuais ainda falha se omitiu requisitos importantes. "
            "Acurácia nunca substitui completude."
        ),
    },
    {
        "id": "ccao_d2_2",
        "kind": "lesson",
        "terr": "ccao_qualidade",
        "title": "2.2 Caça a Alucinações",
        "text": (
            "Não se deixe enganar por uma redação elegante e confiante... polimento não é verdade. "
            "O Clóde pode inventar citações, misturar datas, contradizer números internos ou afirmar que executou uma ação que não realizou. "
            "E grave bem esta regra de ouro: perguntar ao próprio Clóde se ele tem certeza não é verificação. "
            "Confronte sempre os fatos com a fonte original."
        ),
    },
    {
        "id": "ccao_d2_3",
        "kind": "lesson",
        "terr": "ccao_qualidade",
        "title": "2.3 Profundidade e Escalonamento",
        "text": (
            "A profundidade da revisão deve acompanhar o risco real da entrega. "
            "Para rascunhos internos de baixo impacto, uma leitura ágil basta. "
            "Mas para documentos externos, financeiros, jurídicos ou regulados, valide cada número e garanta aprovação humana formal. "
            "Se a saída continuar falhando em cenário crítico... pare de insistir e escale para um especialista."
        ),
    },
    {
        "id": "ccao_d2_4",
        "kind": "lesson",
        "terr": "ccao_qualidade",
        "title": "2.4 Formato e Cálculo Exato",
        "text": (
            "Um conteúdo brilhante no formato errado perde valor. "
            "Diretores querem a recomendação e os riscos logo no topo; equipes técnicas precisam de tabelas e passos claros. "
            "E quando o trabalho exigir somas exatas, margens ou planilhas financeiras, nunca confie no cálculo mental do texto. "
            "Use Execução de Código para calcular com precisão... e confira a lógica das fórmulas."
        ),
    },

    # =========================================================================
    # DOMAIN 3: Capability, Model & Context Selection (15% · 3 lessons)
    # =========================================================================
    {
        "id": "ccao_d3_1",
        "kind": "lesson",
        "terr": "ccao_modelos",
        "title": "3.1 Mapa de Recursos do Claude",
        "text": (
            "No Observatório de Modelos, escolher a ferramenta certa decide a questão. "
            "Trabalho recorrente pede Project; um fato rápido e atual pede Busca na Web; "
            "um dossiê profundo com várias fontes pede Research; contas exatas e arquivos pedem Execução de Código; "
            "procedimentos repetíveis pedem Skills; e dados vivos da empresa pedem Connectors."
        ),
    },
    {
        "id": "ccao_d3_2",
        "kind": "lesson",
        "terr": "ccao_modelos",
        "title": "3.2 Modelos e Nível de Esforço",
        "text": (
            "Nem todo desafio precisa do modelo mais pesado. "
            "Classificações simples e alto volume pedem agilidade e menor esforço, como o Haiku. "
            "Análises ambíguas, estratégicas ou de alto risco pedem modelos mais capazes e maior nível de esforço, como Sonnet ou Opus. "
            "Se o prompt já está cristalino mas a resposta saiu rasa... eleve o esforço ou o modelo."
        ),
    },
    {
        "id": "ccao_d3_3",
        "kind": "lesson",
        "terr": "ccao_modelos",
        "title": "3.3 Contexto, Memória e Chat Anônimo",
        "text": (
            "Conversas muito longas acumulam ruído e fazem o Clóde perder foco nas instruções iniciais. "
            "Quando o chat começar a derrapar, extraia um resumo limpo e inicie uma nova conversa. "
            "Se preferências antigas atrapalharem, edite ou apague a Memória salva. "
            "Já o Chat Anônimo evita histórico e memória... mas funciona fora de Projects e não substitui regras de segurança."
        ),
    },

    # =========================================================================
    # DOMAIN 4: Workflow Design & Integration (18% · 4 lessons)
    # =========================================================================
    {
        "id": "ccao_d4_1",
        "kind": "lesson",
        "terr": "ccao_fluxos",
        "title": "4.1 Entregas Ponta a Ponta",
        "text": (
            "Na Fábrica de Fluxos, conduza projetos completos em sequência disciplinada: "
            "primeiro esclareça requisitos vagos, depois reúna evidências, faça cálculos com código e só então feche um plano acionável. "
            "Em qualquer plano com números ou projeções, exija que todas as premissas fiquem explícitas. "
            "Sem premissas visíveis, nenhum líder pode confiar na recomendação."
        ),
    },
    {
        "id": "ccao_d4_2",
        "kind": "lesson",
        "terr": "ccao_fluxos",
        "title": "4.2 Delegação e Portões Humanos",
        "text": (
            "Delegue etapas ao Clóde... mas jamais delegue a responsabilidade final. "
            "Separe tarefas em executadas pela IA, revisadas por humanos ou mantidas exclusivamente humanas, como demissões e aprovações críticas. "
            "Vigie duas armadilhas famosas da prova: o Portão Colapsado, quando o revisor carimba sem ler, "
            "e a Delegação Halo, quando o sucesso em algo simples gera confiança cega no alto risco."
        ),
    },
    {
        "id": "ccao_d4_3",
        "kind": "lesson",
        "terr": "ccao_fluxos",
        "title": "4.3 Fluxos Repetíveis e Transição",
        "text": (
            "Para que toda a equipe produza com a mesma qualidade, não basta compartilhar um prompt no chat. "
            "Estruture um Project compartilhado com Skill padronizada, guia claro de uso e um responsável pela manutenção. "
            "E antes de aposentar o processo antigo, execute uma transição em paralelo — o Parallel Run — "
            "medindo qualidade e erros até provar que o novo fluxo está maduro."
        ),
    },
    {
        "id": "ccao_d4_4",
        "kind": "lesson",
        "terr": "ccao_fluxos",
        "title": "4.4 Explicar Claude à Equipe",
        "text": (
            "Ao apresentar um fluxo com Clóde para líderes ou clientes, evite tanto o exagero quanto a promessa mágica. "
            "Comunique sempre três verdades juntas: o que o Clóde executa, exatamente onde o humano revisa e decide, e quais evidências comprovam o resultado. "
            "Transparência sobre limites constrói confiança real... e evita expectativas impossíveis."
        ),
    },

    # =========================================================================
    # DOMAIN 5: Configuration & Knowledge Management (15% · 4 lessons)
    # =========================================================================
    {
        "id": "ccao_d5_1",
        "kind": "lesson",
        "terr": "ccao_projetos",
        "title": "5.1 Camadas do Project",
        "text": (
            "Na Biblioteca de Projetos, cada camada tem uma missão exata. "
            "Regras permanentes de tom e formato vivem nas Instructions. "
            "Documentos de referência e políticas vivem no Knowledge. "
            "Procedimentos passo a passo repetíveis vivem nas Skills. "
            "E atenção: clientes diferentes exigem Projects separados, garantindo Memória isolada sem vazamento entre contas."
        ),
    },
    {
        "id": "ccao_d5_2",
        "kind": "lesson",
        "terr": "ccao_projetos",
        "title": "5.2 Upload Fixo vs Connector Vivo",
        "text": (
            "Como decidir entre subir um arquivo fixo ou conectar uma fonte viva? "
            "Se a informação muda toda semana, como metas ou chamados, ligue um Connector. "
            "Se o documento é estável ou exige versão congelada de auditoria, faça upload fixo no Knowledge. "
            "E pratique higiene implacável: quando uma política for atualizada, apague as versões antigas para evitar contradições."
        ),
    },
    {
        "id": "ccao_d5_3",
        "kind": "lesson",
        "terr": "ccao_projetos",
        "title": "5.3 Instruções Persistentes",
        "text": (
            "Instruções de Project só seguram o padrão quando são objetivas e mensuráveis. "
            "Troque pedidos vagos como escreva bem por regras claras: máximo de três parágrafos, tabela de riscos obrigatória e proibição de inventar cifras. "
            "Guarde a regra de separação: tudo o que vale para toda conversa vai nas Instructions... "
            "o que vale apenas hoje fica no prompt do chat."
        ),
    },
    {
        "id": "ccao_d5_4",
        "kind": "lesson",
        "terr": "ccao_projetos",
        "title": "5.4 Diagnóstico de Drift",
        "text": (
            "Quando um Project que funcionava bem começa a errar, ligue o sintoma à camada exata que degradou. "
            "Fatos desatualizados apontam para o Knowledge. "
            "Mistura de informações de outro cliente aponta para vazamento de Memória. "
            "E quando o formato quebra após uma mudança de processo, verifique a Skill... "
            "lembrando que Skills customizadas exigem novo upload após edição."
        ),
    },

    # =========================================================================
    # DOMAIN 6: Responsible Use, Data Protection & Governance (17% · 3 lessons)
    # =========================================================================
    {
        "id": "ccao_d6_1",
        "kind": "lesson",
        "terr": "ccao_governanca",
        "title": "6.1 Adequação do Caso de Uso",
        "text": (
            "Chegamos à Cidadela da Governança. Todo caso de uso se encaixa em três faixas: "
            "apropriado direto quando o risco é baixo; apropriado com salvaguardas concretas definindo quem revisa, o quê e quando; "
            "ou inapropriado quando envolve decisões críticas automatizadas sobre pessoas ou viola a política de uso. "
            "Para Skills de terceiros, escale para aprovação e aplique privilégio mínimo."
        ),
    },
    {
        "id": "ccao_d6_2",
        "kind": "lesson",
        "terr": "ccao_governanca",
        "title": "6.2 Proteção de Dados e PII",
        "text": (
            "Antes de colar qualquer dado sensível no Clóde, siga a ordem sagrada: "
            "classifique o sigilo, remova dados pessoais identificáveis — os Pê-I-I — e generalize detalhes raros que permitam reidentificar alguém. "
            "Só então suba o material pelo caminho aprovado pela empresa. "
            "E nunca caia no mito da prova: o Chat Anônimo não autoriza o envio de dados regulados ou confidenciais."
        ),
    },
    {
        "id": "ccao_d6_3",
        "kind": "lesson",
        "terr": "ccao_governanca",
        "title": "6.3 Política, Ética e Diligência",
        "text": (
            "Na governança corporativa, saiba diferenciar três falhas que caem muito na prova. "
            "Se a norma nem existia, é lacuna de política. "
            "Se a norma existia mas ninguém foi capacitado, é lacuna de treinamento. "
            "Se a regra era conhecida e foi pulada sob pressão, é violação — exige causa raiz e portão de controle. "
            "E para detectar viés sistêmico... avalie padrões em múltiplas saídas, nunca um caso isolado."
        ),
    },

    # =========================================================================
    # 6 TACTICAL ISLAND HINTS (1 per CCAO-F Domain)
    # =========================================================================
    {
        "id": "hint_ccao_prompts",
        "kind": "hint",
        "terr": "ccao_prompts",
        "title": "Dica Tática · Oficina de Prompts",
        "text": (
            "Comandante... verifique se o cenário precisa de mais clareza de público, formato e restrições, "
            "divisão em etapas com revisão humana, ou se vale editar à mão em vez de insistir no mesmo prompt."
        ),
    },
    {
        "id": "hint_ccao_qualidade",
        "kind": "hint",
        "terr": "ccao_qualidade",
        "title": "Dica Tática · Tribunal da Verificação",
        "text": (
            "Atenção ao risco do cenário, comandante. Nunca aceite pedir confirmação ao próprio Clóde como verificação; "
            "procure checagem na fonte original, completude dos requisitos ou Execução de Código para contas exatas."
        ),
    },
    {
        "id": "hint_ccao_modelos",
        "kind": "hint",
        "terr": "ccao_modelos",
        "title": "Dica Tática · Observatório de Modelos",
        "text": (
            "Combine a tarefa com o recurso exato: trabalho contínuo pede Project, pesquisa ampla pede Research, "
            "cálculo pede código, dados vivos pedem Connector... e conversas longas desgastadas pedem resumo e chat novo."
        ),
    },
    {
        "id": "hint_ccao_fluxos",
        "kind": "hint",
        "terr": "ccao_fluxos",
        "title": "Dica Tática · Fábrica de Fluxos",
        "text": (
            "Observe onde deve existir um portão humano real de decisão. "
            "Desconfie de aprovações automáticas, carimbos sem leitura ou trocas abruptas sem execução em paralelo validada."
        ),
    },
    {
        "id": "hint_ccao_projetos",
        "kind": "hint",
        "terr": "ccao_projetos",
        "title": "Dica Tática · Biblioteca de Projetos",
        "text": (
            "Separe cada sintoma na camada certa: regras fixas em Instructions, documentos atualizados em Knowledge, "
            "procedimentos em Skills, dados vivos em Connectors... e clientes diferentes sempre em Projects isolados."
        ),
    },
    {
        "id": "hint_ccao_governanca",
        "kind": "hint",
        "terr": "ccao_governanca",
        "title": "Dica Tática · Cidadela da Governança",
        "text": (
            "Proteção vem antes do upload: classifique, remova Pê-I-I e generalize detalhes raros. "
            "Descarte opções que usem Chat Anônimo como segurança ou que terceirizem decisões críticas sem salvaguardas."
        ),
    },
]


def sha12(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def generate_one(api_key: str, item: dict[str, str], out_mp3: Path) -> dict:
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}?output_format=mp3_44100_128"
    payload = json.dumps({
        "text": item["text"],
        "model_id": MODEL_ID,
        "voice_settings": {
            "stability": 0.58,
            "similarity_boost": 0.80,
            "style": 0.25,
            "use_speaker_boost": True,
            "speed": 1.06,
        },
    }).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=payload,
        headers={
            "xi-api-key": api_key,
            "Content-Type": "application/json",
            "Accept": "audio/mpeg",
        },
        method="POST",
    )

    last_err = None
    raw_bytes = None
    char_cost = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=75) as resp:
                raw_bytes = resp.read()
                char_cost = resp.headers.get("character-cost")
                break
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="ignore")
            last_err = f"HTTP {e.code}: {body[:260]}"
            if e.code in (429, 500, 502, 503, 504) and attempt < 2:
                time.sleep(2.5 * (attempt + 1))
                continue
            raise RuntimeError(last_err) from e
        except Exception as e:
            last_err = str(e)
            if attempt < 2:
                time.sleep(2.0 * (attempt + 1))
                continue
            raise

    assert raw_bytes and len(raw_bytes) > 2000, f"Audio too small for {item['id']}"

    # Master to Ritmo GAIL (atempo=1.15) + clean studio highpass/loudnorm + crisp 64k mono MP3
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tf:
        tf.write(raw_bytes)
        raw_path = Path(tf.name)
    try:
        out_mp3.parent.mkdir(parents=True, exist_ok=True)
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(raw_path),
            "-af", "atempo=1.15,highpass=f=65,loudnorm=I=-16:TP=-1.5:LRA=11",
            "-ac", "1", "-ar", "44100", "-b:a", "64k",
            str(out_mp3),
        ]
        subprocess.run(cmd, check=True)
    finally:
        raw_path.unlink(missing_ok=True)

    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(out_mp3)],
        capture_output=True, text=True, check=True,
    )
    dur = round(float(probe.stdout.strip()), 2)
    return {
        "id": item["id"],
        "kind": item["kind"],
        "terr": item["terr"],
        "title": item["title"],
        "file": str(out_mp3.relative_to(ROOT)),
        "chars": len(item["text"]),
        "charCost": int(char_cost) if (char_cost and str(char_cost).isdigit()) else None,
        "durationSec": dur,
        "sizeBytes": out_mp3.stat().st_size,
        "scriptHash": sha12(item["text"]),
        "updatedAt": dt.date.today().isoformat(),
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Generate Mestre Orion ElevenLabs Marcelo MP3s for CCAO-F.")
    parser.add_argument("--force", action="store_true", help="Regenerate even if up-to-date MP3 exists.")
    parser.add_argument("--only", nargs="*", default=None, help="Optional list of specific audio IDs to generate.")
    args = parser.parse_args(argv)

    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not api_key:
        print("ERROR: ELEVENLABS_API_KEY not set.", file=sys.stderr)
        return 1

    manifest = {}
    if MANIFEST_PATH.is_file():
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    targets = [s for s in SCRIPTS if not args.only or s["id"] in args.only]
    total_chars = sum(len(s["text"]) for s in targets)
    print(f"Preparing {len(targets)} CCAO-F Mestre Orion MP3s (Marcelo · Ritmo GAIL 1.15x) · {total_chars} total chars...", flush=True)

    total_cost = 0
    total_bytes = 0
    generated = 0
    skipped = 0

    for idx, item in enumerate(targets, 1):
        out_mp3 = OUT_DIR / f"{item['id']}.mp3"
        h = sha12(item["text"])
        prev = manifest.get(item["id"])
        if not args.force and out_mp3.is_file() and out_mp3.stat().st_size > 2000 and prev and prev.get("scriptHash") == h:
            skipped += 1
            total_bytes += out_mp3.stat().st_size
            print(f"[{idx:02d}/{len(targets)}] SKIP {item['id']} (up-to-date, {prev.get('durationSec')}s)", flush=True)
            continue

        rec = generate_one(api_key, item, out_mp3)
        manifest[item["id"]] = rec
        generated += 1
        total_bytes += rec["sizeBytes"]
        if rec["charCost"]:
            total_cost += rec["charCost"]
        # Save manifest after each file so progress is 100% resumable
        MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(
            f"[{idx:02d}/{len(targets)}] OK {item['id']} | {rec['durationSec']:5.1f}s | "
            f"{rec['sizeBytes'] / 1024:5.1f} KB | cost={rec['charCost']} | {item['title']}",
            flush=True,
        )
        time.sleep(0.25)

    print(
        f"\nDONE! generated={generated}, skipped={skipped}, "
        f"total_size={total_bytes / (1024 * 1024):.2f} MB, billed_cost={total_cost} credits",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
