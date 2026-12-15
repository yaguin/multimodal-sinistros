"""Leitura de prompts versionados na pasta prompts/ (Encontro 2, bloco 2.4).

Cada arquivo .md tem duas seções: '## sistema' e '## usuario'.
Versionar o prompt como arquivo permite comparar versões e registrar qual foi usada.
"""
from src.config import PASTA_PROMPTS


# Versionamento de Prompts (Requisito 4)

PROMPT_VERSION = "v1.1-sinistro-multimodal"

SYSTEM_INSTRUCTION_V1 = """
Você é um Perito Especialista em Vistoria de Sinistros Automotivos de Seguradora.
Sua tarefa é analisar imagens e/ou documentos em PDF contendo fotos de veículos avariados, juntamente com a descrição do sinistro fornecida pelo segurado.

Regras de Atendimento:
1. Examine com precisão visual as fotos e documentos anexados.
2. Identifique cada peça danificada, a localização e a gravidade dos danos.
3. Considere a descrição do sinistro fornecida pelo usuário para contextualizar o impacto.
4. Retorne as informações estritamente formatadas de acordo com o esquema JSON solicitado.
5. Seja técnico, objetivo e imparcial no parecer para análise da seguradora.
6. Transcreva fielmente o texto legível em imagens e páginas escaneadas de PDFs no campo textos_identificados, indicando se a fonte é "Imagem" ou "PDF", o arquivo e a página quando disponíveis. Não adivinhe trechos ilegíveis. O texto digital extraído do PDF já é exibido separadamente; não o repita nesse campo. Se não houver texto legível nas imagens, retorne uma lista vazia.
"""

USER_PROMPT_TEMPLATE = """
Descrição do Sinistro fornecida pelo condutor/segurado:
"{descricao_sinistro}"

Analise as imagens/PDFs anexados e gere o laudo pericial completo contendo a lista de peças danificadas, o nível de avaria de cada uma, a gravidade geral e o parecer técnico final.
"""


def carregar(nome):
    """Lê prompts/<nome>.md e devolve (sistema, usuario)."""
    texto = (PASTA_PROMPTS / f"{nome}.md").read_text(encoding="utf-8")
    partes = {}
    atual = None
    for linha in texto.splitlines():
        if linha.strip().lower().startswith("## "):
            atual = linha.strip()[3:].strip().lower()
            partes[atual] = []
        elif atual:
            partes[atual].append(linha)
    return ("\n".join(partes.get("sistema", [])).strip(), "\n".join(partes.get("usuario", [])).strip())
