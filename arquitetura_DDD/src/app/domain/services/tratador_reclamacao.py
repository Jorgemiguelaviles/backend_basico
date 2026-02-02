# ==================== TRATADOR / PROCESSADOR ====================
import re
from typing import Optional


class TratadorReclamacao:
    """Classe que processa e regulariza o texto da reclamação"""

    @staticmethod
    def _buscar(padrao, texto):
        match = re.search(padrao, texto, re.DOTALL | re.IGNORECASE)
        if match:
            return match.group(1).strip().replace("\n", " ")
        return None

    @classmethod
    def regularizar_texto(cls, texto):
        """Extrai informações padronizadas do formulário de reclamação"""
        return {
            "nome_completo": cls._buscar(r"NOME COMPLETO:\s*_*(.*?)_*CPF/CNPJ", texto),
            "cpf_cnpj": cls._buscar(r"CPF/CNPJ:\s*_*(\d{3}\.\d{3}\.\d{3}-\d{2}|\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2})", texto),
            "agencia_conta": cls._buscar(r"AGÊNCIA/CONTA:\s*_*(\d+/\d+)", texto),
            "descricao_reclamacao": cls._buscar(r"DESCRIÇÃO DA RECLAMAÇÃO:\s*(.*?)\n\s*3\.", texto),
            "data_ocorrido": cls._buscar(r"DATA DO OCORRIDO:\s*(\d{2}/\d{2}/\d{4})", texto),
            "valor_envolvido": cls._buscar(r"VALOR ENVOLVIDO.*?:\s*R\$\s*_*([\d.,]+)", texto),
            "id_protocolo": cls._buscar(r"ID DO PROTOCOLO:\s*(#[A-Z0-9\-]+)", texto),
        }