# ==================== EXTRATOR DE ARQUIVOS ====================
import os
from tkinter import Tk, filedialog
from xml.dom.minidom import Document
from pypdf import PdfReader


class Extrator:
    """Classe responsável por extrair texto de arquivos PDF ou DOCX"""

    @staticmethod
    def extrair_texto_pdf(caminho_arquivo) :
        reader = PdfReader(caminho_arquivo)
        texto = ""
        for pagina in reader.pages:
            pagina_texto = pagina.extract_text()
            if pagina_texto:
                texto += pagina_texto + "\n"
        return texto

    @staticmethod
    def extrair_texto_docx(caminho_arquivo):
        doc = Document(caminho_arquivo)
        return "\n".join([p.text for p in doc.paragraphs])

    @classmethod
    def extrair_texto(cls, arquivo):
        if not arquivo:
            return None

        extensao = os.path.splitext(arquivo)[1].lower()
        if extensao == ".pdf":
            return cls.extrair_texto_pdf(arquivo)
        elif extensao == ".docx":
            return cls.extrair_texto_docx(arquivo)
        else:
            raise ValueError("Formato de arquivo não suportado.")