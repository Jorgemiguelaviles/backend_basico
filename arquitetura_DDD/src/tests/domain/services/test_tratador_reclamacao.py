import pytest
from src.app.domain.services.tratador_reclamacao import TratadorReclamacao

class TestTratadorReclamacao:

    def test_regularizar_texto_sucesso(self):
        """Testa a extração de dados simulando um retorno de OCR limpo"""
        texto_ocr = (
            "NOME COMPLETO: JORGE DA SILVA CPF/CNPJ: 123.456.789-00\n"
            "AGÊNCIA/CONTA: 1234/56789\n"
            "DESCRIÇÃO DA RECLAMAÇÃO: O sistema apresentou erro no login.\n 3. PROVAS"
            "\nDATA DO OCORRIDO: 15/05/2023\n"
            "VALOR ENVOLVIDO: R$ 1.250,00\n"
            "ID DO PROTOCOLO: #IT-2023-99887"
        )

        resultado = TratadorReclamacao.regularizar_texto(texto_ocr)

        assert resultado["nome_completo"] == "JORGE DA SILVA"
        assert resultado["cpf_cnpj"] == "123.456.789-00"
        assert resultado["agencia_conta"] == "1234/56789"
        assert resultado["data_ocorrido"] == "15/05/2023"
        assert resultado["valor_envolvido"] == "1.250,00"
        assert resultado["id_protocolo"] == "#IT-2023-99887"

    def test_regularizar_texto_vazio(self):
        """Cobre o retorno None quando os padrões não são encontrados"""
        resultado = TratadorReclamacao.regularizar_texto("Texto sem padrões")
        assert all(v is None for v in resultado.values())

    def test_buscar_substituicao_quebra_linha(self):
        """Cobre especificamente a linha do replace('\\n', ' ')"""
        texto = "DESCRIÇÃO DA RECLAMAÇÃO: Texto em\nduas linhas\n 3. FIM"
        resultado = TratadorReclamacao.regularizar_texto(texto)
        assert resultado["descricao_reclamacao"] == "Texto em duas linhas"