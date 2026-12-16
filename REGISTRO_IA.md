## Identificação do Projeto
- **Título:** Assistente de Vistoria de Sinistros Automotivos (IA Multimodal)
- **Curso:** Pós-Graduação em IA Generativa e Aplicações com LLMs — PUC Minas
- **Alunos:** Waldenize Silva Gomes & Yago Fernandes Pinheiro

# Registro do uso de assistentes de IA

O Trabalho Orientado pede o registro transparente e crítico do uso de assistentes de IA. Acrescente uma linha a cada uso relevante.

| Data | Ferramenta e modo | O que pedi | O que o assistente fez bem | O que eu corrigi ou recusei |
| --- | --- | --- | --- | --- |
| 14/12/2026 | GitHub Copilot (Agent) | Adicionar aba para o texto encontrado em imagens e PDFs, identificando sua origem | Exibiu o texto digital extraído do PDF e incluiu a leitura visual de imagens/páginas escaneadas com indicação de fonte | — |
| 15/12/2026 | Claude Code (Agent) | Analisar o que existia, o que faltava para a entrega e testar o app | Testou a interface, a leitura dos arquivos e as chamadas reais; apontou que `assistente_v1.md` não era usado pelo app e que o custo usava preços cerca de dez vezes menores que os da tabela | O modelo `gemini-3.7-flash` não respondia; o grupo levantou a hipótese de ser o modelo, e a comparação confirmou que outro modelo respondia com a mesma chave |
| 15/12/2026 | Claude Code (Agent) | Montar casos de teste com as fotos do Kaggle escolhidas pelo grupo | Criou 14 casos e o script `avaliacao/avaliar.py`, e comparou quatro modelos | As respostas esperadas foram propostas pelo assistente a partir das fotos |
| 15/12/2026 | Claude Code (Agent) | Criar a v2 do prompt e passar o app para o `cliente.py` | Acertos do `gemini-3.5-flash-lite` subiram de 7 para 10 em 14; o app ganhou retentativa, modelo reserva e registro de uso | A v2 ainda troca o lado do veículo em 4 casos |
| 15 e 16/12/2026 | Claude Code (Agent) | Corrigir texto repetido, reescrever o README, limpar o `requirements.txt` e cobrir a placa de uma foto | Testou a instalação do zero; a placa saiu também do histórico da branch principal | — |
| 16/12/2026 | Claude Code (Agent) | Escrever o relatório a partir das medições e dos prints do grupo | Montou o texto, o diagrama e a conta de custo | O grupo percebeu que o laudo da `Imag17` tratou o desfoque da foto como dano na pintura; o erro entrou nos resultados |

# Registro de Uso de Assistentes de IA (REGISTRO_IA.md)

---

## 1. Ferramentas Utilizadas
- **GitHub Copilot (Agent):** aba de texto identificado.
- **Claude Code:** testes, conjunto de avaliação, prompt v2, integração com o cliente central, README e apoio na redação do relatório.
- **Gemini Notebook / Gemini 3.7 Flash:** Auxílio na estruturação dos modelos de dados Pydantic, scripts de chamada multimodal e componentes Streamlit.

## 2. Sugestões Aceitas
- Estruturação do contrato JSON via `response_schema` nativo do SDK do Gemini (`google-genai`). Na versão final, o mesmo esquema Pydantic é enviado pelo cliente central (`src/cliente.py`), e o SDK saiu do projeto.

## 3. Sugestões Rejeitadas ou Corrigidas
- Não usada a sugestão de gerar o áudio com `gTTS`: o app usa o `edge-tts`, que já fazia parte do projeto-base da disciplina. O pacote `gTTS` foi retirado do `requirements.txt`.
- Rejeitada a leitura direta de OCR local por biblioteca externa; optou-se pela capacidade nativa de visão-linguagem do modelo `gemini-3.7-flash`, que reduz dependências nativas e processa diretamente a imagem do veículo avariado.

## Inclusão de nova função - aceita
- Eu pedi: acrescente uma aba para exibir o texto identificado se ele tiver sido enviado na imagem ou no PDF. e identificar a fonte do texto: imagem ou PDF. Agente: Adicionei a aba 📝 Texto Identificado. Ela mostra o texto digital extraído de PDFs e solicita ao Gemini a leitura visual de imagens e páginas escaneadas, indicando fonte, arquivo e página quando disponível.

## Correção de importação aceita
- Eu perguntei: porque está dando o erro: ModuleNotFoundError: No module named 'src'?. Agente: Esse erro significa que o Python tentou executar from src..., mas a pasta do projeto não estava no caminho de busca (sys.path). Então identifiquei e incluí o que faltou, esse código no app.py:

```python
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
```
