import pytest
from src.app.domain.services.validation.ValidadorReclamacao import ValidadorReclamacao

class TestValidadorReclamacao:

    # --- Testes: CPF / CNPJ ---
    @pytest.mark.parametrize("valor, esperado", [
        ("123.456.789-00", None),           # CPF Válido
        ("12.345.678/0001-90", None),       # CNPJ Válido
        (None, "CPF/CNPJ não informado."),   # Ausente
        ("", "CPF/CNPJ não informado."),     # Vazio
        ("12345678900", "CPF/CNPJ inválido."), # Sem formatação
        ("abc.def.ghi-jk", "CPF/CNPJ inválido.") # Letras
    ])
    def test_validar_cpf_cnpj(self, valor, esperado):
        assert ValidadorReclamacao.validar_cpf_cnpj(valor) == esperado

    # --- Testes: Agência e Conta ---
    @pytest.mark.parametrize("valor, esperado", [
        ("1234/56789", None),               # Válido
        (None, "Agência/Conta não informada."),
        ("1234-56789", "Agência/Conta inválida."), # Formato errado
        ("agencia/conta", "Agência/Conta inválida.")
    ])
    def test_validar_agencia_conta(self, valor, esperado):
        assert ValidadorReclamacao.validar_agencia_conta(valor) == esperado

    # --- Testes: Valor Envolvido ---
    @pytest.mark.parametrize("valor, esperado", [
        ("1.250,50", None),                 # Válido com formatação PT-BR
        ("100", None),                      # Inteiro
        (None, "Valor não informado."),
        ("-10,00", "Valor negativo não permitido."),
        ("abc", "Valor inválido.")           # Erro de conversão (ValueError)
    ])
    def test_validar_valor(self, valor, esperado):
        assert ValidadorReclamacao.validar_valor(valor) == esperado

    # --- Testes: Data ---
    @pytest.mark.parametrize("valor, esperado", [
        ("31/12/2023", None),               # Válida
        (None, "Data não informada."),
        ("2023-12-31", "Data inválida."),   # Formato ISO não aceito
        ("32/01/2023", "Data inválida."),   # Dia inexistente
        ("data", "Data inválida.")
    ])
    def test_validar_data(self, valor, esperado):
        assert ValidadorReclamacao.validar_data(valor) == esperado

    # --- Testes: ID Protocolo ---
    @pytest.mark.parametrize("valor, esperado", [
        ("#IT-2024-12345", None),           # Válido
        (None, "ID do protocolo não informado."),
        ("IT-2024-12345", "ID do protocolo inválido."), # Sem #
        ("#IT-24-123", "ID do protocolo inválido.")    # Tamanho errado
    ])
    def test_validar_id_protocolo(self, valor, esperado):
        assert ValidadorReclamacao.validar_id_protocolo(valor) == esperado

    # --- Teste: Fluxo Completo (validar_reclamacao) ---
    def test_validar_reclamacao_sucesso(self):
        dados = {
            "nome_completo": "João Silva",
            "cpf_cnpj": "123.456.789-00",
            "agencia_conta": "1234/56789",
            "descricao_reclamacao": "Problema técnico",
            "data_ocorrido": "01/01/2024",
            "valor_envolvido": "50,00",
            "id_protocolo": "#IT-2024-11111"
        }
        resultado = ValidadorReclamacao.validar_reclamacao(dados)
        
        # Todos os campos devem ser None (sem erro)
        assert all(v is None for v in resultado.values())

    def test_validar_reclamacao_falha_geral(self):
        dados = {} # Dicionário vazio
        resultado = ValidadorReclamacao.validar_reclamacao(dados)
        
        assert resultado["nome_completo"] == "Nome completo não informado."
        assert resultado["descricao_reclamacao"] == "Descrição da reclamação não informada."
        assert "não informado" in resultado["cpf_cnpj"].lower()