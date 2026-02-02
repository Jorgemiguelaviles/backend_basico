import pytest
from unittest.mock import MagicMock, patch
import sys
import runpy
from src.app.app import imprimir_classificacao

## --- Testes da Função imprimir_classificacao ---

def test_imprimir_classificacao_com_dados(capsys):
    dados = {
        "total_palavras": 100,
        "limite_secundaria": 10,
        "classificacoes_primarias": ["Atraso"],
        "classificacoes_secundarias": ["Atendimento"],
        "classificacoes_terciarias": None
    }
    imprimir_classificacao("digital", dados)
    captured = capsys.readouterr()
    assert "CLASSIFICAÇÃO DIGITAL" in captured.out
    assert "Total de palavras: 100" in captured.out

def test_imprimir_classificacao_vazia(capsys):
    imprimir_classificacao("vazio", {})
    captured = capsys.readouterr()
    assert "Nenhum dado disponível." in captured.out

## --- Teste do Fluxo Principal (__main__) ---

def test_main_execution():
    """
    Testa o bloco __main__ mockando as dependências na raiz do import.
    """
    
    # Criamos os objetos Mock
    mock_tk_class = MagicMock()
    mock_filedialog = MagicMock()
    mock_extrator = MagicMock()
    mock_gui_class = MagicMock()
    
    # Configurando o comportamento da GUI e do Extrator
    mock_filedialog.askopenfilename.return_value = "fake_path.pdf"
    mock_extrator.extrair_texto.return_value = "texto mockado"
    
    mock_instancia_gui = MagicMock()
    mock_gui_class.return_value = mock_instancia_gui
    mock_instancia_gui.iniciar.return_value = {
        "classificacao": {
            "digital": {"total_palavras": 1, "limite_secundaria": 0, "classificacoes_primarias": [], "classificacoes_secundarias": [], "classificacoes_terciarias": []},
            "fisica": {"total_palavras": 1, "limite_secundaria": 0, "classificacoes_primarias": [], "classificacoes_secundarias": [], "classificacoes_terciarias": []}
        }
    }

    # Aplicamos o patch nos módulos reais que o app.py importa
    with patch("tkinter.Tk", mock_tk_class), \
         patch("tkinter.filedialog.askopenfilename", mock_filedialog.askopenfilename), \
         patch("src.app.infraestructure.extractors.extrator.Extrator.extrair_texto", mock_extrator.extrair_texto), \
         patch("src.app.application.processador_reclamacao.ProcessadorReclamacaoGUI", mock_gui_class), \
         patch("builtins.input", return_value=""), \
         patch("builtins.print"):
        
        # Executa o script simulando ser o main
        runpy.run_path("src/app/app.py", run_name="__main__")

    # Asserções
    mock_tk_class.assert_called()
    mock_filedialog.askopenfilename.assert_called_once()
    mock_extrator.extrair_texto.assert_called_with("fake_path.pdf")
    mock_gui_class.assert_called_once()
    mock_instancia_gui.iniciar.assert_called_once()