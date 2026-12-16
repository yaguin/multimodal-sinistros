"""Laudo de sinistro: prepara os arquivos do segurado e pede o laudo ao modelo (Trabalho Final).

Fica entre a interface (app/app.py) e src/cliente.py: aqui não há cliente de API, só a montagem da mensagem.
A retentativa, o timeout, o provedor reserva e o registro de uso são os de chamar_modelo.
"""
import io
import os

from PIL import Image
from pydantic import ValidationError

from src import uso
from src.cliente import chamar_modelo
from src.documentos import MIN_CARACTERES
from src.esquemas import FonteTexto, LaudoSinistroAuto
from src.midia import parte_imagem, parte_texto
from src.prompts import PROMPT_LAUDO, carregar

# Ordem de tentativa, do melhor para o pior no conjunto de teste (avaliacao/resultados)
ORDEM_LAUDO = ["gemini", "gemini-lite", "openai", "groq"]
MAX_IMAGENS = 10
EXTENSOES_IMAGEM = (".png", ".jpg", ".jpeg", ".webp")


def _ler_arquivo(arquivo):
    """Recebe um upload do Streamlit ou um caminho e devolve (nome, bytes)."""
    if hasattr(arquivo, "read"):
        dados = arquivo.read()
        arquivo.seek(0)
        return os.path.basename(getattr(arquivo, "name", "")), dados
    with open(arquivo, "rb") as f:
        return os.path.basename(str(arquivo)), f.read()


def _preparar_pdf(nome, dados):
    """Devolve (partes da mensagem, textos digitais). Página com pouco texto também vai como imagem."""
    import pymupdf
    partes, textos = [], []
    with pymupdf.open(stream=dados, filetype="pdf") as documento:
        for numero, pagina in enumerate(documento, 1):
            texto = pagina.get_text().strip()
            if texto:
                partes.append(parte_texto(f"[Texto extraído do PDF {nome}, página {numero}]:\n{texto}"))
                textos.append({"texto": texto, "arquivo": nome, "pagina": numero})
            if len(texto) < MIN_CARACTERES:
                png = pagina.get_pixmap(dpi=110, alpha=False).tobytes("png")
                partes.append(parte_texto(f"[Página {numero} do PDF {nome}, enviada como imagem para leitura]"))
                partes.append(parte_imagem(Image.open(io.BytesIO(png))))
    return partes, textos


def preparar_arquivos(arquivos):
    """Recebe uploads ou caminhos e devolve (partes da mensagem, textos digitais dos PDFs)."""
    partes, textos_pdf = [], []
    for arquivo in arquivos:
        nome, dados = _ler_arquivo(arquivo)
        try:
            if nome.lower().endswith(EXTENSOES_IMAGEM):
                partes += [parte_texto(f"[Imagem de origem: {nome}]"), parte_imagem(Image.open(io.BytesIO(dados)))]
            elif nome.lower().endswith(".pdf"):
                novas, textos = _preparar_pdf(nome, dados)
                partes += novas
                textos_pdf += textos
        except Exception as erro:
            raise ValueError(f"Não foi possível ler o arquivo {nome}. Ele pode estar corrompido ou protegido por senha.") from erro
    return partes, textos_pdf


def _sem_repetidos(textos_modelo, textos_pdf):
    """Tira da leitura do modelo o que já foi extraído como texto digital do mesmo PDF; devolve a lista filtrada."""
    def limpo(texto):
        return "".join(c for c in texto.lower() if c.isalnum())

    digital = {}
    for t in textos_pdf:
        digital[t["arquivo"]] = digital.get(t["arquivo"], "") + limpo(t["texto"])
    todos = "".join(digital.values())
    return [t for t in textos_modelo
            if t.fonte != FonteTexto.PDF or limpo(t.texto) not in (digital.get(t.arquivo, "") if t.arquivo else todos)]


def analisar_sinistro(descricao, arquivos, provedor=None, prompt=PROMPT_LAUDO, **opcoes):
    """Gera o laudo e devolve (LaudoSinistroAuto, métricas da chamada, textos digitais dos PDFs).

    provedor: quem tentar primeiro; os outros com chave no .env ficam de reserva.
    opcoes:   repassadas a chamar_modelo (ex.: tentativas, etiqueta).
    """
    sistema, usuario = carregar(prompt)
    partes, textos_pdf = preparar_arquivos(arquivos)
    imagens = sum(p["type"] == "image_url" for p in partes)
    if imagens > MAX_IMAGENS:
        raise ValueError(f"foram enviadas {imagens} imagens (contando páginas de PDF); o limite é {MAX_IMAGENS} por laudo.")
    partes.append(parte_texto(usuario.format(descricao_sinistro=descricao or "Não informada.")))
    opcoes = {"max_tokens": 4000, "tentativas": 3, "timeout": 60, "etiqueta": "laudo", **opcoes}
    try:
        r = chamar_modelo(partes, esquema=LaudoSinistroAuto, sistema=sistema,
                          provedor=[provedor or ORDEM_LAUDO[0], *ORDEM_LAUDO], **opcoes)
    except ValidationError as erro:            # nem com as correções pedidas a resposta seguiu o esquema
        raise RuntimeError(f"O modelo respondeu fora do formato do laudo: {erro}") from erro
    metricas = {"prompt": prompt, "provedor": r.provedor, "modelo": r.modelo, "latencia": round(r.latencia, 2),
                "tok_entrada": r.tok_entrada, "tok_saida": r.tok_saida, "do_cache": r.do_cache,
                "custo_usd": uso.custo(r.provedor, r.tok_entrada, r.tok_saida, r.modelo)}
    laudo = r.conteudo.model_copy(update={"textos_identificados": _sem_repetidos(r.conteudo.textos_identificados, textos_pdf)})
    return laudo, metricas, textos_pdf
