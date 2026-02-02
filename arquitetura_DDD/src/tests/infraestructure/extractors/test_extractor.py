import pytest
from unittest.mock import MagicMock, patch
from src.app.infraestructure.extractors.extrator import Extrator

class TestExtrator:

    @patch("src.app.infraestructure.extractors.extrator.PdfReader")
    def test_extrair_texto_pdf(self, mock_reader):
        """Mock do PdfReader para simular leitura de PDF"""
        mock_page = MagicMock()
        mock_page.extract_text.return_value = "Texto do PDF"
        mock_reader.return_value.pages = [mock_page]

        resultado = Extrator.extrair_texto("documento.pdf")
        assert "Texto do PDF" in resultado

    @patch("src.app.infraestructure.extractors.extrator.Document")
    def test_extrair_texto_docx(self, mock_doc):
        """Mock do Document para simular leitura de DOCX"""
        mock_para = MagicMock()
        mock_para.text = "Texto do DOCX"
        mock_doc.return_value.paragraphs = [mock_para]

        resultado = Extrator.extrair_texto("documento.docx")
        assert resultado == "Texto do DOCX"

    def test_extrair_texto_invalidos(self):
        """Cobre validações de arquivo nulo e extensões não suportadas"""
        # Arquivo None
        assert Extrator.extrair_texto(None) is None
        
        # Extensão inválida
        with pytest.raises(ValueError, match="Formato de arquivo não suportado"):
            Extrator.extrair_texto("imagem.png")