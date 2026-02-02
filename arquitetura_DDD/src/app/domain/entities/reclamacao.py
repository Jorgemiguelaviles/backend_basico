# ==================== OBJETO DE INFORMAÇÃO ====================


class Reclamacao:
    """Representa uma reclamação com textos do canal digital e físico"""
    def __init__(self, texto_digital, arquivo):
        self.texto_digital = texto_digital
        self.arquivo = arquivo
        self.texto_fisico = ""
        self.texto_regularizado = {}
        self.texto_verificado = {}