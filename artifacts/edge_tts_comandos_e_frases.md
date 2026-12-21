# Arquivo Pronto para Colar no Edge-TTS — Mestre Orion (Pegada Cid Moreira)

## Configurações Recomendadas no Edge-TTS

| Parâmetro | Mestre Orion (Grave / Solene) | Comandante de Batalha *(opcional)* |
| :--- | :--- | :--- |
| **Voz (`--voice`)** | `pt-BR-AntonioNeural` *(no Azure/Clipchamp, teste também `pt-BR-ValerioNeural` ou `pt-BR-HumbertoNeural`)* | `pt-BR-AntonioNeural` |
| **Tom (`--pitch`)** | `-18Hz` *(se quiser ainda mais grave, teste `-24Hz`)* | `-6Hz` |
| **Velocidade (`--rate`)** | `-8%` *(pausado e solene)* | `+6%` *(enérgico)* |
| **Volume (`--volume`)** | `+5%` | `+10%` |

---

## Opção 1 — Para colar no site / interface do Edge-TTS (texto puro + nome do arquivo)

Configure no topo da tela: **Voz:** `pt-BR-AntonioNeural` | **Pitch:** `-18Hz` | **Rate:** `-8%` | **Volume:** `+5%`

```text
[ARQUIVO: s1-ml-approaches.mp3]
Comandante... escute com atenção. Na Ilha da Gênese, domine os três caminhos do Machine Learning: dados com rótulo são Supervisionado... sem rótulo, Não Supervisionado... e tentativa, erro e recompensa... é Aprendizado por Reforço.

[ARQUIVO: s1-data-quality.mp3]
Lembre-se do ciclo sagrado do Machine Learning... tudo começa na ingestão e preparação dos dados. Só depois vêm o treinamento, a implantação em produção... e o gerenciamento contínuo.

[ARQUIVO: s2-limitations.mp3]
Cuidado com a Quimera... Quando a IA inventa fatos ou citações com total convicção, isso é Alucinação. E sem fontes externas... ela fica presa ao limite de conhecimento do seu treinamento.

[ARQUIVO: s2-pantheon.mp3]
Conheça o quarteto de fundação do Google... Gemini é multimodal... Gemma traz pesos abertos... Imagen cria fotos fotorrealistas por difusão... e Veo gera vídeos cinematográficos.

[ARQUIVO: s3-prompting.mp3]
No Oráculo dos Prompts, a temperatura comanda o destino... perto de zero, é gelo previsível... alta, é fogo criativo. E guarde bem: Zero-Shot significa zero exemplos no comando.

[ARQUIVO: s4-rag-grounding.mp3]
A arma definitiva contra alucinações chegou... Quando precisar de dados novos da empresa sem gastar retreinando o modelo... lance a âncora dourada do RAG... e do embasamento.

[ARQUIVO: s4-notebooklm.mp3]
Diante de dezenas de relatórios e PDFs extensos... abra o NotebookLM. Ele conecta suas fontes carregadas, cria sínteses precisas com citações rastreáveis... e gera até resumos em áudio.

[ARQUIVO: s5-agent-loop.mp3]
Entramos na Seção Dois... trinta e cinco por cento da prova. Um Agente de IA une três forças: modelo de fundação, loop de raciocínio... e ferramentas para agir com autonomia.

[ARQUIVO: s6-vertex-platform.mp3]
Na Cidadela Vertex AI você unifica treino, implantação e monitoramento. Dentro dela, o Model Garden reúne os modelos, o AutoML dispensa código complexo... e as TPUs aceleram tensores em paralelo.

[ARQUIVO: s7-explainable-bias.mp3]
Na Fortaleza SAIF, transparência é lei. Se a IA exclui candidatos sem explicar o porquê... aplique IA Explicável, dados diversos, auditorias contínuas... e supervisão humana, o Human-in-the-Loop.

[ARQUIVO: evt_era.mp3]
Nova Era alcançada... A Cidadela evoluiu!

[ARQUIVO: evt_breach.mp3]
Alerta na muralha... Resistam ao cerco!

--- EXTRAS DO JOGO COMPLETO (88 QUESTÕES) ---

[ARQUIVO: s3-workspace-gems.mp3]
Para tarefas recorrentes, crie um especialista chamado Gem. Já as Informações Salvas guardam suas preferências fixas... enquanto o Gemini no Workspace acelera Documentos, Gmail, Planilhas e Meet.

[ARQUIVO: s5-five-layers.mp3]
Grave a torre das cinco camadas da IA generativa, da base ao topo... Infraestrutura... Modelos... Plataformas... Agentes... e, lá no alto, os Aplicativos finais.

[ARQUIVO: s6-ccaas-strategy.mp3]
No atendimento ao cliente, combine Conversational Agents para autoatendimento, Agent Assist apoiando o humano... e Insights nas análises — unindo liderança Top-Down com experimentação Bottom-Up.

[ARQUIVO: s7-saif-security.mp3]
Ergam o Escudo SAIF! O Framework de IA Segura do Google protege seus pipelines contra injeção de comando, envenenamento de dados e vazamentos... do início ao fim do ciclo.
```

---

## Opção 2 — Script Python pronto (gera todos os 16 MP3s automaticamente!)

Instale uma vez com `pip install edge-tts`, salve o código abaixo como **`gerar_mestre_orion.py`** e execute **`python gerar_mestre_orion.py`**:

```python
import asyncio
from pathlib import Path
import edge_tts

# === CONFIGURAÇÕES MESTRE ORION (PEGADA CID MOREIRA) ===
VOICE = "pt-BR-AntonioNeural"
PITCH = "-18Hz"   # Teste -22Hz ou -25Hz se quiser ainda mais grave
RATE = "-8%"      # Cadência pausada e solene
VOLUME = "+5%"
OUT_DIR = Path("vozes_mestre_orion")

FRASES = {
    # 12 faixas prioritárias (protótipo GAIL Empires)
    "s1-ml-approaches.mp3": "Comandante... escute com atenção. Na Ilha da Gênese, domine os três caminhos do Machine Learning: dados com rótulo são Supervisionado... sem rótulo, Não Supervisionado... e tentativa, erro e recompensa... é Aprendizado por Reforço.",
    "s1-data-quality.mp3": "Lembre-se do ciclo sagrado do Machine Learning... tudo começa na ingestão e preparação dos dados. Só depois vêm o treinamento, a implantação em produção... e o gerenciamento contínuo.",
    "s2-limitations.mp3": "Cuidado com a Quimera... Quando a IA inventa fatos ou citações com total convicção, isso é Alucinação. E sem fontes externas... ela fica presa ao limite de conhecimento do seu treinamento.",
    "s2-pantheon.mp3": "Conheça o quarteto de fundação do Google... Gemini é multimodal... Gemma traz pesos abertos... Imagen cria fotos fotorrealistas por difusão... e Veo gera vídeos cinematográficos.",
    "s3-prompting.mp3": "No Oráculo dos Prompts, a temperatura comanda o destino... perto de zero, é gelo previsível... alta, é fogo criativo. E guarde bem: Zero-Shot significa zero exemplos no comando.",
    "s4-rag-grounding.mp3": "A arma definitiva contra alucinações chegou... Quando precisar de dados novos da empresa sem gastar retreinando o modelo... lance a âncora dourada do RAG... e do embasamento.",
    "s4-notebooklm.mp3": "Diante de dezenas de relatórios e PDFs extensos... abra o NotebookLM. Ele conecta suas fontes carregadas, cria sínteses precisas com citações rastreáveis... e gera até resumos em áudio.",
    "s5-agent-loop.mp3": "Entramos na Seção Dois... trinta e cinco por cento da prova. Um Agente de IA une três forças: modelo de fundação, loop de raciocínio... e ferramentas para agir com autonomia.",
    "s6-vertex-platform.mp3": "Na Cidadela Vertex AI você unifica treino, implantação e monitoramento. Dentro dela, o Model Garden reúne os modelos, o AutoML dispensa código complexo... e as TPUs aceleram tensores em paralelo.",
    "s7-explainable-bias.mp3": "Na Fortaleza SAIF, transparência é lei. Se a IA exclui candidatos sem explicar o porquê... aplique IA Explicável, dados diversos, auditorias contínuas... e supervisão humana, o Human-in-the-Loop.",
    "evt_era.mp3": "Nova Era alcançada... A Cidadela evoluiu!",
    "evt_breach.mp3": "Alerta na muralha... Resistam ao cerco!",

    # 4 faixas extras do jogo completo (88 questões)
    "s3-workspace-gems.mp3": "Para tarefas recorrentes, crie um especialista chamado Gem. Já as Informações Salvas guardam suas preferências fixas... enquanto o Gemini no Workspace acelera Documentos, Gmail, Planilhas e Meet.",
    "s5-five-layers.mp3": "Grave a torre das cinco camadas da IA generativa, da base ao topo... Infraestrutura... Modelos... Plataformas... Agentes... e, lá no alto, os Aplicativos finais.",
    "s6-ccaas-strategy.mp3": "No atendimento ao cliente, combine Conversational Agents para autoatendimento, Agent Assist apoiando o humano... e Insights nas análises — unindo liderança Top-Down com experimentação Bottom-Up.",
    "s7-saif-security.mp3": "Ergam o Escudo SAIF! O Framework de IA Segura do Google protege seus pipelines contra injeção de comando, envenenamento de dados e vazamentos... do início ao fim do ciclo.",
}

async def main():
    OUT_DIR.mkdir(exist_ok=True)
    for filename, text in FRASES.items():
        out_path = OUT_DIR / filename
        tts = edge_tts.Communicate(text, voice=VOICE, rate=RATE, pitch=PITCH, volume=VOLUME)
        await tts.save(str(out_path))
        print(f"OK: {out_path}")
    print("\nPronto! Compacte a pasta 'vozes_mestre_orion' em .zip e envie no chat.")

if __name__ == "__main__":
    asyncio.run(main())
```

---

## Opção 3 — Comandos prontos para colar direto no Terminal (PowerShell / Bash)

> [!IMPORTANT]
> No `edge-tts` via terminal, use sempre o sinal de **`=`** em valores negativos (`--rate=-8% --pitch=-18Hz`), senão o terminal interpreta `-8%` como uma opção inválida.

```bash
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "Comandante... escute com atenção. Na Ilha da Gênese, domine os três caminhos do Machine Learning: dados com rótulo são Supervisionado... sem rótulo, Não Supervisionado... e tentativa, erro e recompensa... é Aprendizado por Reforço." --write-media s1-ml-approaches.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "Lembre-se do ciclo sagrado do Machine Learning... tudo começa na ingestão e preparação dos dados. Só depois vêm o treinamento, a implantação em produção... e o gerenciamento contínuo." --write-media s1-data-quality.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "Cuidado com a Quimera... Quando a IA inventa fatos ou citações com total convicção, isso é Alucinação. E sem fontes externas... ela fica presa ao limite de conhecimento do seu treinamento." --write-media s2-limitations.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "Conheça o quarteto de fundação do Google... Gemini é multimodal... Gemma traz pesos abertos... Imagen cria fotos fotorrealistas por difusão... e Veo gera vídeos cinematográficos." --write-media s2-pantheon.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "No Oráculo dos Prompts, a temperatura comanda o destino... perto de zero, é gelo previsível... alta, é fogo criativo. E guarde bem: Zero-Shot significa zero exemplos no comando." --write-media s3-prompting.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "A arma definitiva contra alucinações chegou... Quando precisar de dados novos da empresa sem gastar retreinando o modelo... lance a âncora dourada do RAG... e do embasamento." --write-media s4-rag-grounding.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "Diante de dezenas de relatórios e PDFs extensos... abra o NotebookLM. Ele conecta suas fontes carregadas, cria sínteses precisas com citações rastreáveis... e gera até resumos em áudio." --write-media s4-notebooklm.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "Entramos na Seção Dois... trinta e cinco por cento da prova. Um Agente de IA une três forças: modelo de fundação, loop de raciocínio... e ferramentas para agir com autonomia." --write-media s5-agent-loop.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "Na Cidadela Vertex AI você unifica treino, implantação e monitoramento. Dentro dela, o Model Garden reúne os modelos, o AutoML dispensa código complexo... e as TPUs aceleram tensores em paralelo." --write-media s6-vertex-platform.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "Na Fortaleza SAIF, transparência é lei. Se a IA exclui candidatos sem explicar o porquê... aplique IA Explicável, dados diversos, auditorias contínuas... e supervisão humana, o Human-in-the-Loop." --write-media s7-explainable-bias.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "Nova Era alcançada... A Cidadela evoluiu!" --write-media evt_era.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "Alerta na muralha... Resistam ao cerco!" --write-media evt_breach.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "Para tarefas recorrentes, crie um especialista chamado Gem. Já as Informações Salvas guardam suas preferências fixas... enquanto o Gemini no Workspace acelera Documentos, Gmail, Planilhas e Meet." --write-media s3-workspace-gems.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "Grave a torre das cinco camadas da IA generativa, da base ao topo... Infraestrutura... Modelos... Plataformas... Agentes... e, lá no alto, os Aplicativos finais." --write-media s5-five-layers.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "No atendimento ao cliente, combine Conversational Agents para autoatendimento, Agent Assist apoiando o humano... e Insights nas análises — unindo liderança Top-Down com experimentação Bottom-Up." --write-media s6-ccaas-strategy.mp3
edge-tts --voice pt-BR-AntonioNeural --rate=-8% --pitch=-18Hz --volume=+5% --text "Ergam o Escudo SAIF! O Framework de IA Segura do Google protege seus pipelines contra injeção de comando, envenenamento de dados e vazamentos... do início ao fim do ciclo." --write-media s7-saif-security.mp3
```
