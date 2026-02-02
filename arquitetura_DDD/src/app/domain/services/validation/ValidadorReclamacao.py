import re
from datetime import datetime

class ValidadorReclamacao:
    """Valida os campos de um objeto Reclamacao e retorna mensagens personalizadas."""

    @staticmethod
    def validar_cpf_cnpj(cpf_cnpj):
        if not cpf_cnpj:
            return "CPF/CNPJ não informado."
        cpf_regex = r"^\d{3}\.\d{3}\.\d{3}-\d{2}$"
        cnpj_regex = r"^\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}$"
        if re.match(cpf_regex, cpf_cnpj) or re.match(cnpj_regex, cpf_cnpj):
            return None
        return "CPF/CNPJ inválido."

    @staticmethod
    def validar_agencia_conta(agencia_conta):
        if not agencia_conta:
            return "Agência/Conta não informada."
        if re.match(r"^\d+/\d+$", agencia_conta):
            return None
        return "Agência/Conta inválida."

    @staticmethod
    def validar_valor(valor):
        if not valor:
            return "Valor não informado."
        valor_numerico = valor.replace(".", "").replace(",", ".")
        try:
            if float(valor_numerico) >= 0:
                return None
            return "Valor negativo não permitido."
        except ValueError:
            return "Valor inválido."

    @staticmethod
    def validar_data(data):
        if not data:
            return "Data não informada."
        try:
            datetime.strptime(data, "%d/%m/%Y")
            return None
        except ValueError:
            return "Data inválida."

    @staticmethod
    def validar_id_protocolo(id_protocolo):
        if not id_protocolo:
            return "ID do protocolo não informado."
        if re.match(r"^#IT-\d{4}-\d{5}$", id_protocolo):
            return None
        return "ID do protocolo inválido."

    @classmethod
    def validar_reclamacao(cls, texto_regularizado):
        """Retorna um dicionário com mensagens de erro ou None se o campo estiver correto"""
        return {
            "nome_completo": None if texto_regularizado.get("nome_completo") else "Nome completo não informado.",
            "cpf_cnpj": cls.validar_cpf_cnpj(texto_regularizado.get("cpf_cnpj")),
            "agencia_conta": cls.validar_agencia_conta(texto_regularizado.get("agencia_conta")),
            "descricao_reclamacao": None if texto_regularizado.get("descricao_reclamacao") else "Descrição da reclamação não informada.",
            "data_ocorrido": cls.validar_data(texto_regularizado.get("data_ocorrido")),
            "valor_envolvido": cls.validar_valor(texto_regularizado.get("valor_envolvido")),
            "id_protocolo": cls.validar_id_protocolo(texto_regularizado.get("id_protocolo")),
        }
