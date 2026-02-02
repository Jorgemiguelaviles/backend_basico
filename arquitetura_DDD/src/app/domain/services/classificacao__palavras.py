import re
import unicodedata
import math


class ClassificacaoPalavras:
    """Responsável por classificar e analisar palavras de frases digitais e físicas"""

    def __init__(self, frase_digital, frase_fisica):
        self.frase_digital = frase_digital or ""
        self.frase_fisica = frase_fisica or ""

    @staticmethod
    def remover_acentos(texto):
        return ''.join(
            char for char in unicodedata.normalize('NFD', texto)
            if unicodedata.category(char) != 'Mn'
        )

    def normalizar_texto(self, texto):
        return self.remover_acentos(texto.lower())

    @staticmethod
    def recupera_lista():
        return {
            "imobiliario": ["credito imobiliario", "casa", "apartamento"],
            "seguros": ["resgate", "capitalizacao", "socorro"],
            "cobrança": ["fatura", "cobrança", "valor", "indevido"],
            "acesso": ["acessar", "login", "senha"],
            "aplicativo": ["app", "aplicativo", "travando", "erro"],
            "fraude": ["fatura", "nao reconhece divida", "fraude"],
        }

    # 🔹 NORMALIZA TODO O DICIONÁRIO DE TEMAS
    def normalizar_temas(self):
        temas_originais = self.recupera_lista()
        temas_normalizados = {}

        for tema, termos in temas_originais.items():
            tema_norm = self.normalizar_texto(tema)
            termos_norm = [self.normalizar_texto(t) for t in termos]
            temas_normalizados[tema_norm] = termos_norm

        return temas_normalizados

    def quebrar_em_palavras(self, texto):
        texto_normalizado = self.normalizar_texto(texto)
        palavras = re.split(r"[^a-zA-Z]+", texto_normalizado)
        return [p for p in palavras if p]

    def classificar_temas(self, palavras, limite_secundaria):
        temas = self.normalizar_temas()
        texto_unificado = " ".join(palavras)

        contagem = {}

        for tema, termos in temas.items():
            encontrados = set()

            for termo in termos:
                if " " in termo:
                    if termo in texto_unificado:
                        encontrados.add(termo)
                else:
                    if termo in palavras:
                        encontrados.add(termo)

            if encontrados:
                contagem[tema] = len(encontrados)

        if not contagem:
            return [], [], []

        max_quantidade = max(contagem.values())

        classificacoes_primarias = [
            tema for tema, qtd in contagem.items()
            if qtd == max_quantidade
        ]

        classificacoes_secundarias = []
        classificacoes_terciarias = []

        for tema, qtd in contagem.items():
            if tema in classificacoes_primarias:
                continue
            if qtd >= limite_secundaria:
                classificacoes_secundarias.append(tema)
            else:
                classificacoes_terciarias.append(tema)

        return (
            classificacoes_primarias,
            classificacoes_secundarias,
            classificacoes_terciarias
        )

    def analisar_texto(self, texto):
        palavras = self.quebrar_em_palavras(texto)
        total = len(palavras)

        limite_secundaria = math.floor(total * 0.10)

        primarias, secundarias, terciarias = self.classificar_temas(
            palavras, limite_secundaria
        )

        return {
            "total_palavras": total,
            "limite_secundaria": limite_secundaria,

            "classificacoes_primarias": primarias,
            "n_classificacoes_primarias": len(primarias),

            "classificacoes_secundarias": secundarias,
            "n_classificacoes_secundarias": len(secundarias),

            "classificacoes_terciarias": terciarias,
            "lista_palavras": palavras
        }

    def analisar(self):
        return {
            "digital": self.analisar_texto(self.frase_digital)
            if self.frase_digital else None,

            "fisica": self.analisar_texto(self.frase_fisica)
            if self.frase_fisica else None
        }
