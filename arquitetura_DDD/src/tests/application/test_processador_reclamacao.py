import pytest
from unittest.mock import MagicMock, patch
from src.app.application.processador_reclamacao import ProcessadorReclamacaoGUI

class TestProcessadorReclamacaoGUI:

    @pytest.fixture
    def dados_digitais(self):
        return {"descricao_reclamacao": "Problema no app", "cpf": "123"}

    @patch("src.app.application.processador_reclamacao.ValidadorReclamacao")
    @patch("src.app.application.processador_reclamacao.ClassificacaoPalavras")
    def test_iniciar_apenas_digital(self, mock_classificador, mock_validador, dados_digitais):
        """Testa o fluxo quando apenas dados digitais são fornecidos"""
        
        # Configuração dos Mocks
        mock_validador.validar_reclamacao.return_value = {"status": "validado"}
        mock_instancia_classificador = mock_classificador.return_value
        mock_instancia_classificador.analisar.return_value = {"digital": "ok", "fisica": None}

        app = ProcessadorReclamacaoGUI(dados_json_digital=dados_digitais, texto_fisico=None)
        resultado = app.iniciar()

        # Asserções
        assert app.reclamacao_digital is not None
        assert app.reclamacao_fisica is None
        assert resultado["classificacao"]["digital"] == "ok"
        
        # Verifica se o validador foi chamado para o digital
        mock_validador.validar_reclamacao.assert_called_with(dados_digitais)
        # Verifica se o classificador recebeu a frase correta
        mock_classificador.assert_called_with(frase_digital="Problema no app", frase_fisica=None)

    @patch("src.app.application.processador_reclamacao.TratadorReclamacao")
    @patch("src.app.application.processador_reclamacao.ValidadorReclamacao")
    @patch("src.app.application.processador_reclamacao.ClassificacaoPalavras")
    def test_iniciar_apenas_fisico(self, mock_classificador, mock_validador, mock_tratador):
        """Testa o fluxo quando apenas texto físico (OCR) é fornecido"""
        
        texto_ocr = "Texto extraído do papel"
        dados_tratados = {"descricao_reclamacao": "Texto tratado"}
        
        # Configuração dos Mocks
        mock_tratador.regularizar_texto.return_value = dados_tratados
        mock_validador.validar_reclamacao.return_value = {"status": "validado"}
        
        app = ProcessadorReclamacaoGUI(dados_json_digital=None, texto_fisico=texto_ocr)
        app.iniciar()

        # Asserções
        assert app.reclamacao_fisica is not None
        assert app.reclamacao_digital is None
        mock_tratador.regularizar_texto.assert_called_with(texto_ocr)
        mock_validador.validar_reclamacao.assert_called_with(dados_tratados)
        mock_classificador.assert_called_with(frase_digital=None, frase_fisica="Texto tratado")

    @patch("src.app.application.processador_reclamacao.TratadorReclamacao")
    @patch("src.app.application.processador_reclamacao.ValidadorReclamacao")
    @patch("src.app.application.processador_reclamacao.ClassificacaoPalavras")
    def test_iniciar_ambos_fluxos(self, mock_classificador, mock_validador, mock_tratador, dados_digitais):
        """Testa o fluxo completo com digital e físico ao mesmo tempo"""
        
        mock_tratador.regularizar_texto.return_value = {"descricao_reclamacao": "Fisico"}
        
        app = ProcessadorReclamacaoGUI(dados_json_digital=dados_digitais, texto_fisico="OCR")
        app.iniciar()

        # Verifica se ambos foram processados
        assert app.reclamacao_digital is not None
        assert app.reclamacao_fisica is not None
        
        # Verifica se o classificador recebeu ambas as frases
        mock_classificador.assert_called_with(
            frase_digital="Problema no app", 
            frase_fisica="Fisico"
        )

    def test_executar_classificacao_sem_dados(self):
        """Testa a segurança do código caso as reclamações sejam None"""
        with patch("src.app.application.processador_reclamacao.ClassificacaoPalavras") as mock_class:
            app = ProcessadorReclamacaoGUI(None, None)
            app.executar_classificacao()
            
            # Deve chamar o classificador com None, None
            mock_class.assert_called_with(frase_digital=None, frase_fisica=None)