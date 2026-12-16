"""Conjunto de teste do laudo de sinistros: roda os casos de casos.json em um modelo e mede os acertos.

Uso (a partir da raiz):
    python avaliacao/avaliar.py gemini gemini-3.5-flash-lite
    python avaliacao/avaliar.py gemini gemini-3.5-flash-lite laudo_v1      (outra versão do prompt)
    python avaliacao/avaliar.py groq

Critério: o caso está certo quando o laudo cita todas as peças esperadas, não erra o lado do veículo,
transcreve o texto da foto (quando há) e não inventa peças se não houver carro.
A gravidade é medida à parte, porque a faixa esperada é um julgamento do grupo.
As fotos são enviadas sem descrição do segurado, para medir só a leitura visual.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from src import cliente  # noqa: E402
from src.config import PROVEDORES  # noqa: E402
from src.documentos import paginas_como_imagens  # noqa: E402
from src.model_client import analisar_sinistro  # noqa: E402
from src.prompts import PROMPT_LAUDO  # noqa: E402

SINONIMOS = {
    "para-choque traseiro": r"para ?choque.*tras|tras.*para ?choque",
    "para-choque dianteiro": r"para ?choque.*(diant|front)|(diant|front).*para ?choque",
    "para-lama dianteiro": r"para ?lama.*(diant|front)|(diant|front).*para ?lama",
    "porta-malas": r"porta ?malas|tampa tras",
    "porta": r"\bportas?\b(?! ?malas)",
    "lanterna": r"lanterna|farol tras|luz tras",
    "farol": r"farol|farois",
    "retrovisor": r"retrovisor|espelho",
}


def normalizar(texto):
    """Recebe um texto e devolve sem acentos, hifens, pontuação e maiúsculas."""
    t = unicodedata.normalize("NFD", texto or "").encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9]+", " ", t).strip()
    return re.sub(r"\bpara(choque|lama)", r"para \1", t)


def corrigir(caso, laudo):
    """Compara o laudo com o esperado e devolve (lista de erros, gravidade certa ou None)."""
    pecas = [normalizar(f"{p.peca} {p.localizacao}") for p in laudo.pecas_danificadas]
    if not caso["pecas"]:
        return (["inventou peças"] if pecas else []), None
    erros = [f"faltou {e}" for e in caso["pecas"] if not any(re.search(SINONIMOS[e], p) for p in pecas)]
    if caso["lado"]:
        oposto = {"direita": "esquerd", "esquerda": "direit"}[caso["lado"]]
        certo = caso["lado"][:-1]
        if any(oposto in p for p in pecas):
            erros.append("lado trocado")
        elif not any(certo in p for p in pecas):
            erros.append("lado não informado")
    if caso.get("texto"):
        lido = normalizar(" ".join(t.texto for t in laudo.textos_identificados))
        if normalizar(caso["texto"]) not in lido:
            erros.append("texto da foto não transcrito")
    return erros, laudo.gravidade_geral.name in caso["gravidade"]


def main(provedor, modelo=None, prompt=PROMPT_LAUDO):
    """Roda todos os casos no provedor/modelo, imprime a tabela e grava o resultado em JSON."""
    cliente.ORDEM = [provedor]                 # sem provedor reserva: a comparação precisa ser de um modelo só
    if modelo:
        PROVEDORES[provedor]["modelo"] = modelo
    modelo = PROVEDORES[provedor]["modelo"]
    linhas = []
    for caso in json.loads((RAIZ / "avaliacao" / "casos.json").read_text(encoding="utf-8")):
        arquivo = RAIZ / caso["arquivo"]
        if arquivo.suffix == ".pdf":
            arquivo = paginas_como_imagens(arquivo, max_paginas=1, pasta_saida=RAIZ / "dados" / "saidas" / "avaliacao")[0]
        linha = {"id": caso["id"]}
        try:
            laudo, m, _ = analisar_sinistro("", [str(arquivo)], prompt=prompt, tentativas=6, etiqueta="avaliacao")
            erros, grav = corrigir(caso, laudo)
            linha.update(certo=not erros, erros=erros, gravidade_certa=grav, gravidade=laudo.gravidade_geral.name,
                         pecas=[f"{p.peca} ({p.localizacao})" for p in laudo.pecas_danificadas],
                         textos=[t.texto for t in laudo.textos_identificados],
                         latencia=m["latencia"], tok_entrada=m["tok_entrada"], tok_saida=m["tok_saida"])
        except Exception as erro:
            linha.update(certo=None, erros=[f"sem laudo: {type(erro).__name__} {str(erro)[:150]}"])
        linhas.append(linha)
        print(f"{linha['id']:14} {({True: 'OK', False: 'ERRO', None: 'FALHA'})[linha['certo']]:6} "
              f"gravidade={linha.get('gravidade')} ({linha.get('gravidade_certa')}) {linha['erros']}", flush=True)
    feitas = [x for x in linhas if x["certo"] is not None]
    grav = [x for x in feitas if x["gravidade_certa"] is not None]
    resumo = {"modelo": modelo, "prompt": prompt, "casos": len(linhas), "respondidos": len(feitas),
              "certos": sum(x["certo"] for x in feitas), "gravidade_certa": f"{sum(x['gravidade_certa'] for x in grav)}/{len(grav)}"}
    if feitas:
        n = len(feitas)
        resumo.update(latencia_media=round(sum(x["latencia"] for x in feitas) / n, 1),
                      tok_entrada_medio=round(sum(x["tok_entrada"] for x in feitas) / n),
                      tok_saida_medio=round(sum(x["tok_saida"] for x in feitas) / n))
    print(resumo)
    destino = RAIZ / "avaliacao" / "resultados" / f"{modelo.replace('/', '_')}__{prompt}.json"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text(json.dumps({"resumo": resumo, "casos": linhas}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in PROVEDORES:
        sys.exit(f"Uso: python avaliacao/avaliar.py {'|'.join(PROVEDORES)} [modelo] [prompt]")
    main(*sys.argv[1:4])
