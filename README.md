# 🚗 Assistente de Vistoria de Sinistros Automotivos

Aplicação multimodal que lê fotos e PDFs de um carro batido, junto com o relato do segurado, e gera um laudo preliminar para a seguradora.

Trabalho final da disciplina Desenvolvimento de Aplicações Interativas com LLMs Multimodais, da Pós-Graduação em IA Generativa e Aplicações com LLMs da PUC Minas.

**Integrantes:** Waldenize Silva Gomes e Yago Fernandes Pinheiro

> **O laudo é um apoio à triagem e precisa ser conferido por uma pessoa.** O modelo pode errar, principalmente o lado do veículo (veja [Testes](#testes)).

## O que o app faz

| Entrada | Saída |
| --- | --- |
| Fotos do veículo (PNG, JPG, WEBP) | Peças danificadas, com localização e nível de dano |
| PDF com texto digital ou escaneado | Gravidade geral, parecer técnico e recomendação de vistoria |
| Relato do segurado (opcional) | Texto lido nas fotos e nos PDFs, com arquivo e página de origem |
| | Laudo em áudio e em JSON validado |
| | Tempo de resposta, tokens e custo estimado da chamada |

Quando o relato não combina com o que aparece na foto, o prompt pede que o parecer aponte a divergência.

## Telas

Laudo da foto `dados/sinistros/1.jpg`:

![Laudo com a gravidade, a peça danificada, o parecer técnico e a recomendação](dados/prints%208/8_2.png)

Falha tratada: a cota diária do modelo principal tinha acabado, e o app avisou e usou o modelo reserva:

![Aviso de que o modelo escolhido não respondeu e o laudo foi gerado pelo reserva](dados/prints%208/8_1.png)

## Como instalar e rodar

Você precisa do **Python 3.10 ou mais novo** (testado no 3.12) e de uma chave de API. A do Gemini é gratuita e pode ser criada no [Google AI Studio](https://aistudio.google.com/apikey).

**1. Baixe o projeto**

```bash
git clone https://github.com/yaguin/multimodal-sinistros.git
cd multimodal-sinistros
```

**2. Crie e ative o ambiente virtual**

No macOS e no Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

No Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Se o Windows bloquear a ativação, rode uma vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

**3. Instale os pacotes**

```bash
pip install -r requirements.txt
```

**4. Configure a chave**

Copie `.env.example` para `.env` (`cp .env.example .env` no macOS e no Linux, `copy .env.example .env` no Windows) e preencha a `GEMINI_API_KEY`. As chaves do Groq e da OpenAI são opcionais e servem de reserva.

**5. Abra o app**

```bash
streamlit run app/app.py
```

O app abre em `http://localhost:8501`. Para parar, use **Ctrl+C**. Depois de mudar o `.env`, reinicie o app.

Para um primeiro teste, anexe `Imag4.jpg.jpeg` e `Imag4.pdf`, da pasta `dados/exemplos`, e clique em **Executar Análise Pericial Multimodal**.

## Modelos

O app tenta primeiro o modelo escolhido na barra lateral. Se ele não responder, passa para o próximo que tiver chave no `.env`.

| Ordem | Modelo | Provedor |
| --- | --- | --- |
| 1 | `gemini-3.6-flash` | Gemini |
| 2 | `gemini-3.5-flash-lite` | Gemini (mesma chave) |
| 3 | `gpt-4o-mini` | OpenAI (pago, ainda não testado) |
| 4 | `qwen/qwen3.8-27b` | Groq |

Limites conhecidos:

- No plano gratuito, o `gemini-3.6-flash` aceitou 20 chamadas por dia nos nossos testes (dezembro de 2026).
- Cada laudo aceita até 10 imagens, contando as páginas de PDF enviadas como imagem. No Groq, o limite é 3.
- A leitura em voz para em cerca de 900 caracteres.

## Como funciona

```
app/app.py                 interface: recebe os arquivos e mostra o laudo
 │
 ├─► src/model_client.py   prepara fotos e PDFs e pede o laudo
 │     ├─ prompts/laudo_v2.md    instruções do perito, versionadas
 │     ├─ src/esquemas.py        formato do laudo (Pydantic)
 │     └─► src/cliente.py        única saída para as APIs: retentativa, timeout,
 │           │                   modelo reserva, cache e validação da resposta
 │           └─► src/uso.py      tokens, tempo e custo em logs/uso.csv
 │
 └─► src/audio.py          laudo em voz (edge-tts)
```

Nos PDFs, o texto digital é extraído direto do arquivo. Páginas com pouco texto, como as escaneadas, também são enviadas como imagem.

| Pasta ou arquivo | Conteúdo |
| --- | --- |
| `app/app.py` | Interface do trabalho final; os outros arquivos da pasta são das aulas |
| `src/` | Lógica do projeto |
| `prompts/` | Prompts versionados; `laudo_v1.md` e `laudo_v2.md` são os do trabalho |
| `avaliacao/` | Casos de teste, script de medição e resultados |
| `dados/exemplos/`, `dados/sinistros/` | Fotos e PDF usados nos testes |
| `praticas/` | Exercícios das aulas ([instruções](praticas/README.md)) |
| `REGISTRO_IA.md` | Registro do uso de assistentes de IA |

## Testes

São 14 casos em `avaliacao/casos.json`: 11 fotos do conjunto do Kaggle, um retrovisor quebrado, uma foto com frase escrita e um documento sem carro. Um caso está certo quando o laudo cita as peças esperadas, acerta o lado do veículo (quando definido), transcreve a frase da foto (quando há) e não inventa peças se não houver carro.

| Modelo | Prompt | Casos certos | Tempo médio |
| --- | --- | --- | --- |
| `gemini-3.5-flash` | v1 | 14 de 14 | 37,7 s |
| `gemini-3.6-flash` | v1 | 13 de 14 | 36,3 s |
| `gemini-3.5-flash-lite` | v1 | 7 de 14 | 8,9 s |
| `gemini-3.5-flash-lite` | v2 | 10 de 14 | 5,4 s |
| `qwen/qwen3.8-27b` | v1 | 4 de 14 | 33,3 s |

Na v1, os 7 erros do `gemini-3.5-flash-lite` eram de lado trocado (esquerda e direita). A v2 explica como descobrir o lado e reduziu esses erros para 4. Cada combinação foi medida uma única vez, e a v2 ainda não foi medida no `gemini-3.6-flash`.

Para repetir a medição:

```bash
python avaliacao/avaliar.py gemini-lite
python avaliacao/avaliar.py gemini-lite gemini-3.5-flash-lite laudo_v1
```

O primeiro comando usa o prompt atual; o segundo, a v1. Cada rodada faz pelo menos 14 chamadas, o que consome a cota diária. Os resultados ficam em `avaliacao/resultados/`.

## Privacidade e segurança

- As chaves ficam só no `.env`, que não vai para o GitHub. Se uma chave vazar, revogue-a no site do provedor.
- As fotos, os PDFs e o relato são enviados ao provedor do modelo, e o texto do laudo vai para o serviço de voz da Microsoft (edge-tts). Não envie placas, rostos, documentos ou outros dados pessoais: planos gratuitos podem usar o que recebem.
- O prompt manda tratar o conteúdo dos arquivos como dado, nunca como instrução. Isso reduz o risco de injeção de prompt, mas não o elimina.

## Créditos

- **Código-base:** projeto-modelo da disciplina, do Prof. Maurício Rodrigues da Silva (PUC Minas).
- **`dados/sinistros/`:** [COCO Car Damage Detection Dataset](https://www.kaggle.com/datasets/lplenka/coco-car-damage-detection-dataset), de Lplenka. Os arquivos de anotação indicam a licença [CC BY-NC-SA 2.0](https://creativecommons.org/licenses/by-nc-sa/2.0/).
- **`dados/exemplos/`:** fotos de bancos de imagens (iStock e Shutterstock), usadas só para fins didáticos. Os direitos são dos autores.
