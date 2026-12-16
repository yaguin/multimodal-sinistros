import sys

import streamlit as st
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.audio import sintetizar  # noqa: E402
from src.config import PROVEDORES, chaves_disponiveis  # noqa: E402  (o config lê o .env)
from src.model_client import ORDEM_LAUDO, analisar_sinistro  # noqa: E402

st.set_page_config(
    page_title="Assistente de Vistoria de Sinistros - IA Multimodal",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 Perícia & Vistoria de Sinistros Automotivos (IA Multimodal)")
st.caption("PUC Minas | Pós-Graduação em IA Generativa | Trabalho Final Multimodal")

# Sidebar - Configurações & Segurança
st.sidebar.header("⚙️ Configurações & Conexão")
provedores = sorted(chaves_disponiveis(), key=ORDEM_LAUDO.index)
provedor = st.sidebar.selectbox(
    "Modelo LLM Multimodal",
    provedores,
    format_func=lambda p: f"{PROVEDORES[p]['modelo']} ({p})",
    help="As chaves ficam só no arquivo .env. Se este modelo não responder, os outros da lista são usados como reserva."
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📋 Informações do Projeto")
st.sidebar.info("""
- **Alunos:** Waldenize Silva Gomes & Yago Fernandes Pinheiro
- **Domínio:** Análise de Carro Avariado & Sinistros
- **Entradas:** Imagens (.jpg, .png) / PDF + Descrição
- **Saídas:** JSON Estrito, Parecer em Texto e Áudio (Voz)
""")

# Diretório padrão local de amostras
DEFAULT_FOLDER = str(Path(__file__).resolve().parents[1] / "dados" / "exemplos")

st.subheader("1. Entrada do Sinistro (Fotos/PDF + Descrição)")

col_left, col_right = st.columns([5, 5])

with col_left:
    descricao = st.text_area(
        "Descrição Breve do Sinistro (Fornecida pelo segurado):",
        placeholder="Ex.: o carro da frente freou e bati na traseira dele. Deixe em branco se o relato já estiver na foto ou no PDF.",
        height=140
    )

with col_right:
    modo_entrada = st.radio("Origem das Imagens/PDFs:", ["Upload Manual de Arquivos", "Carregar de Pasta Local Específica"], horizontal=True)
    
    arquivos_para_processar = []
    
    if modo_entrada == "Upload Manual de Arquivos":
        uploaded = st.file_uploader(
            "Anexe fotos do veículo avariado ou PDF do sinistro:",
            type=["png", "jpg", "jpeg", "webp", "pdf"],
            accept_multiple_files=True
        )
        if uploaded:
            arquivos_para_processar = uploaded
    else:
        caminho_pasta = st.text_input("Caminho do Diretório Local:", value=DEFAULT_FOLDER)
        if os.path.exists(caminho_pasta):
            exts = {".png", ".jpg", ".jpeg", ".webp", ".pdf"}
            arquivos_locais = [str(p) for p in Path(caminho_pasta).glob("*") if p.suffix.lower() in exts]
            st.success(f"Encontrados {len(arquivos_locais)} arquivo(s) na pasta local.")
            arquivos_para_processar = arquivos_locais
        else:
            st.warning("Diretório local não localizado. Verifique o caminho ou use o Upload Manual.")

btn_analisar = st.button("🔍 Executar Análise Pericial Multimodal", type="primary", use_container_width=True)

if btn_analisar:
    if not provedores:
        st.error("Erro: nenhuma chave encontrada. Preencha a GEMINI_API_KEY (ou GROQ_API_KEY) no arquivo .env e reinicie o app.")
    elif not arquivos_para_processar:
        st.error("Erro: Anexe ao menos uma foto ou PDF com imagens do sinistro para análise.")
    else:
        with st.spinner("Analisando imagens e gerando laudo pericial com IA Multimodal..."):
            try:
                laudo, metricas, textos_pdf = analisar_sinistro(descricao, arquivos_para_processar, provedor)
                
                st.markdown("---")
                st.success("✅ Laudo Pericial Gerado com Sucesso!")
                if metricas["provedor"] != provedor:
                    st.warning(f"O modelo escolhido não respondeu. O laudo foi gerado pelo reserva: {metricas['modelo']}.")
                
                # Exibição dos Resultados em Abas
                t_laudo, t_texto, t_audio, t_json, t_metricas = st.tabs([
                    "📄 Laudo Técnico & Peças", 
                    "📝 Texto Identificado",
                    "🔊 Parecer em Voz (Áudio)", 
                    "🧩 JSON Estruturado", 
                    "📊 Latência & Custos"
                ])
                
                with t_laudo:
                    st.markdown(f"### Gravidade Geral: **{laudo.gravidade_geral.value}**")
                    st.markdown(f"**Identificação do Veículo:** {laudo.identificacao_veiculo}")
                    
                    st.markdown("#### Lista de Peças e Componentes Avariados:")
                    for idx, item in enumerate(laudo.pecas_danificadas, 1):
                        st.markdown(f"**{idx}. {item.peca}** ({item.localizacao})")
                        st.write(f"- **Nível de Dano:** {item.nivel_dano.value}")
                        st.write(f"- **Detalhes:** {item.observacoes}")
                    
                    st.markdown("---")
                    st.markdown(f"**Parecer Técnico:**\n{laudo.resumo_parecer_tecnico}")
                    st.markdown(f"**Recomendação de Vistoria:**\n{laudo.recomendacao_vistoria}")

                with t_texto:
                    textos_identificados = [
                        {
                            "fonte": "PDF",
                            "arquivo": item["arquivo"],
                            "pagina": item["pagina"],
                            "texto": item["texto"],
                        }
                        for item in textos_pdf
                    ]
                    textos_identificados.extend(
                        {
                            "fonte": item.fonte.value,
                            "arquivo": item.arquivo,
                            "pagina": item.pagina,
                            "texto": item.texto,
                        }
                        for item in laudo.textos_identificados
                    )

                    if textos_identificados:
                        for idx, item in enumerate(textos_identificados, 1):
                            origem = f"{item['fonte']} · {item['arquivo'] or 'arquivo não identificado'}"
                            if item["pagina"]:
                                origem += f" · página {item['pagina']}"
                            st.markdown(f"**Fonte do texto:** {origem}")
                            st.text(item["texto"])
                            if idx < len(textos_identificados):
                                st.divider()
                    else:
                        st.info("Nenhum texto legível foi identificado nos arquivos enviados.")
                
                with t_audio:
                    st.markdown("### Reprodução do Laudo Pericial em Voz")
                    texto_audio = f"Laudo pericial finalizado. Gravidade do sinistro: {laudo.gravidade_geral.value}. Parecer técnico: {laudo.resumo_parecer_tecnico}. Recomendação: {laudo.recomendacao_vistoria}"
                    caminho_audio = sintetizar(texto_audio)
                    if caminho_audio:
                        st.audio(caminho_audio, format="audio/mp3")
                        st.info("Você pode baixar o arquivo de áudio MP3 acima para enviar diretamente à seguradora ou ao cliente.")
                    else:
                        st.warning("Não foi possível gerar o áudio do laudo.")
                
                with t_json:
                    st.markdown("### Objeto JSON Validados (Pydantic Schema)")
                    st.json(laudo.model_dump())
                
                with t_metricas:
                    st.markdown("### Métricas de Execução da Chamada")
                    col1, col2, col3, col4 = st.columns(4)
                    col1.metric("Latência", f"{metricas['latencia']} s")
                    col2.metric("Tokens de Entrada", metricas['tok_entrada'])
                    col3.metric("Tokens de Saída", metricas['tok_saida'])
                    col4.metric("Custo Estimado (USD)", f"${metricas['custo_usd']:.6f}")
                    
                    st.caption(f"Prompt: `{metricas['prompt']}` | Modelo: `{metricas['modelo']}`"
                               + (" | resposta repetida do cache, sem custo novo" if metricas["do_cache"] else ""))
                    
            except ValueError as erro:          # arquivo ilegível ou resposta fora do formato
                st.error(f"Não foi possível gerar o laudo: {erro}")
            except Exception as erro:           # nenhum provedor respondeu
                st.error("Nenhum modelo conseguiu responder agora. Aguarde um minuto e tente de novo; "
                         "se continuar, confira as chaves no arquivo .env e a sua internet.")
                with st.expander("Detalhes técnicos"):
                    st.code(str(erro))
