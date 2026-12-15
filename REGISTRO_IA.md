## Identificação do Projeto
- **Título:** Assistente de Vistoria de Sinistros Automotivos (IA Multimodal)
- **Curso:** Pós-Graduação em IA Generativa e Aplicações com LLMs — PUC Minas
- **Alunos:** Waldenize Silva Gomes & Yago Fernandes Pinheiro

# Registro do uso de assistentes de IA

O Trabalho Orientado pede o registro transparente e crítico do uso de assistentes de IA. Acrescente uma linha a cada uso relevante.

| Data | Ferramenta e modo | O que pedi | O que o assistente fez bem | O que eu corrigi ou recusei |
| --- | --- | --- | --- | --- |
| 14/12/2026 | GitHub Copilot (Agent) | Adicionar aba para o texto encontrado em imagens e PDFs, identificando sua origem | Exibiu o texto digital extraído do PDF e incluiu a leitura visual de imagens/páginas escaneadas com indicação de fonte | — |

# Registro de Uso de Assistentes de IA (REGISTRO_IA.md)

---

## 1. Ferramentas Utilizadas
- **Gemini Notebook / Gemini 3.7 Flash:** Auxílio na estruturação dos modelos de dados Pydantic, scripts de chamada multimodal e componentes Streamlit.

## 2. Sugestões Aceitas
- Utilização de `gTTS` em memória (`io.BytesIO`) para geração instantânea do áudio do parecer técnico sem necessidade de arquivos temporários em disco.
- Estruturação do contrato JSON via `response_schema` nativo do SDK do Gemini (`google-genai`).

## 3. Sugestões Rejeitadas ou Corrigidas
- Rejeitada a leitura direta de OCR local por biblioteca externa; optou-se pela capacidade nativa de visão-linguagem do modelo `gemini-3.7-flash`, que reduz dependências nativas e processa diretamente a imagem do veículo avariado.

## Inclusão de nova função - aceita
- Eu pedi: acrescente uma aba para exibir o texto identificado se ele tiver sido enviado na imagem ou no PDF. e identificar a fonte do texto: imagem ou PDF. Agente: Adicionei a aba 📝 Texto Identificado. Ela mostra o texto digital extraído de PDFs e solicita ao Gemini a leitura visual de imagens e páginas escaneadas, indicando fonte, arquivo e página quando disponível.

## Correção de importação aceita
- Eu perguntei: porque está dando o erro: ModuleNotFoundError: No module named 'src'?. Agente: Esse erro significa que o Python tentou executar from src..., mas a pasta do projeto não estava no caminho de busca (sys.path). Então identifiquei e incluí o que faltou, esse código no app.py:
import sys
sys.path.insert(0, str(Path(_file_).resolve().parents[1]))