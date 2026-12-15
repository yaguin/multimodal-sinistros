import os
import time
import io
from typing import List, Tuple, Dict, Any
from PIL import Image
from pypdf import PdfReader
from google import genai
from google.genai import types
from src.documentos import MIN_CARACTERES
from src.esquemas import LaudoSinistroAuto
from src.prompts import SYSTEM_INSTRUCTION_V1, USER_PROMPT_TEMPLATE, PROMPT_VERSION

class MultimodalSinistroClient:
    def __init__(self, api_key: str = None, model_name: str = "gemini-3.7-flash"):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        self.model_name = model_name
        
        if self.api_key:
            self.client = genai.Client(api_key=self.api_key)
        else:
            self.client = None

    def _prepare_content(self, uploaded_files: List[Any]) -> Tuple[List[Any], List[Dict[str, Any]]]:
        contents = []
        textos_pdf = []
        for file_item in uploaded_files:
            if hasattr(file_item, "read"):
                bytes_data = file_item.read()
                file_name = getattr(file_item, "name", "")
                file_item.seek(0)
            elif isinstance(file_item, str) and os.path.exists(file_item):
                with open(file_item, "rb") as f:
                    bytes_data = f.read()
                file_name = file_item
            else:
                continue

            nome_arquivo = os.path.basename(file_name)
            extensao = os.path.splitext(file_name)[1].lower()
            if extensao in (".png", ".jpg", ".jpeg", ".webp"):
                contents.append(f"[Imagem de origem: {nome_arquivo}]")
                with Image.open(io.BytesIO(bytes_data)) as imagem:
                    image = imagem.convert("RGB")
                contents.append(image)
            elif extensao == ".pdf":
                try:
                    reader = PdfReader(io.BytesIO(bytes_data))
                    import pymupdf

                    with pymupdf.open(stream=bytes_data, filetype="pdf") as documento:
                        for numero, page in enumerate(reader.pages, 1):
                            texto = (page.extract_text() or "").strip()
                            if texto:
                                contents.append(
                                    f"[Texto extraído do PDF {nome_arquivo}, página {numero}]:\n{texto}"
                                )
                                textos_pdf.append({
                                    "texto": texto,
                                    "arquivo": nome_arquivo,
                                    "pagina": numero,
                                })
                            if len(texto) < MIN_CARACTERES:
                                pagina = documento[numero - 1]
                                imagem_png = pagina.get_pixmap(dpi=110, alpha=False).tobytes("png")
                                with Image.open(io.BytesIO(imagem_png)) as imagem:
                                    imagem_pagina = imagem.convert("RGB")
                                contents.extend([
                                    f"[Página {numero} do PDF {nome_arquivo}, enviada como imagem para leitura]",
                                    imagem_pagina,
                                ])
                except Exception as erro:
                    raise ValueError(f"Não foi possível extrair o conteúdo do PDF {nome_arquivo}.") from erro
        return contents, textos_pdf

    def analisar_sinistro(
        self, 
        descricao_sinistro: str, 
        arquivos: List[Any]
    ) -> Tuple[LaudoSinistroAuto, Dict[str, Any], List[Dict[str, Any]]]:
        
        start_time = time.time()
        
        if not self.client:
            raise ValueError("GEMINI_API_KEY não configurada. Defina a chave no arquivo .env ou no painel do Streamlit.")

        multimodal_parts, textos_pdf = self._prepare_content(arquivos)
        user_prompt = USER_PROMPT_TEMPLATE.format(descricao_sinistro=descricao_sinistro or "Não informada.")
        
        contents = multimodal_parts + [user_prompt]
        
        config = types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION_V1,
            temperature=0.2,
            top_p=0.95,
            response_mime_type="application/json",
            response_schema=LaudoSinistroAuto
        )
        
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=contents,
            config=config
        )
        
        latency = round(time.time() - start_time, 2)
        
        # Leitura de métricas de custo e tokens
        usage = getattr(response, "usage_metadata", None)
        prompt_tokens = getattr(usage, "prompt_token_count", 0) if usage else 0
        candidates_tokens = getattr(usage, "candidates_token_count", 0) if usage else 0
        total_tokens = getattr(usage, "total_token_count", 0) if usage else 0
        
        # Estimativa de custo para Gemini Flash ($0.075 / 1M input tokens, $0.30 / 1M output tokens)
        estimated_cost = (prompt_tokens * 0.000000075) + (candidates_tokens * 0.00000030)
        
        metrics = {
            "prompt_version": PROMPT_VERSION,
            "model_name": self.model_name,
            "latencia_segundos": latency,
            "prompt_tokens": prompt_tokens,
            "candidates_tokens": candidates_tokens,
            "total_tokens": total_tokens,
            "custo_estimado_usd": round(estimated_cost, 6)
        }
        
        laudo_estruturado = LaudoSinistroAuto.model_validate_json(response.text)
        return laudo_estruturado, metrics, textos_pdf