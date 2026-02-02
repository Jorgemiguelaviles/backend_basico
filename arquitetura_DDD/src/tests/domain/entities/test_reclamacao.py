import pytest
from src.app.domain.entities.reclamacao import Reclamacao

class TestReclamacao:

    def test_reclamacao_inicializacao(self):
        """
        Garante que ao criar uma reclamação, os atributos obrigatórios 
        e os valores default (vazios) estejam corretos.
        """
        # Arrange / Act
        texto_exemplo = "Minha reclamação digital"
        arquivo_exemplo = "documento.pdf"
        reclamacao = Reclamacao(texto_digital=texto_exemplo, arquivo=arquivo_exemplo)

        # Assert
        assert reclamacao.texto_digital == texto_exemplo
        assert reclamacao.arquivo == arquivo_exemplo
        assert reclamacao.texto_fisico == ""
        assert isinstance(reclamacao.texto_regularizado, dict)
        assert len(reclamacao.texto_regularizado) == 0
        assert isinstance(reclamacao.texto_verificado, dict)
        assert len(reclamacao.texto_verificado) == 0

    def test_reclamacao_atribuicao_atributos(self):
        """
        Garante que a entidade permite a atualização de seus atributos 
        durante o ciclo de vida do processamento.
        """
        # Arrange
        reclamacao = Reclamacao(texto_digital="", arquivo=None)
        dados_mock = {"id": 1, "texto": "validado"}
        texto_ocr = "Texto vindo do scanner"

        # Act
        reclamacao.texto_fisico = texto_ocr
        reclamacao.texto_regularizado = dados_mock
        reclamacao.texto_verificado = dados_mock

        # Assert
        assert reclamacao.texto_fisico == texto_ocr
        assert reclamacao.texto_regularizado == dados_mock
        assert reclamacao.texto_verificado == dados_mock

    def test_reclamacao_com_valores_nulos(self):
        """
        Verifica o comportamento com valores None para garantir que a 
        classe não quebre na inicialização.
        """
        # Act
        reclamacao = Reclamacao(None, None)

        # Assert
        assert reclamacao.texto_digital is None
        assert reclamacao.arquivo is None
        assert reclamacao.texto_fisico == ""