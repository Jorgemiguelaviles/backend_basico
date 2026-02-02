from src.app.infraestructure.extractors.extrator import Extrator
from src.app.domain.entities.reclamacao import Reclamacao
from src.app.domain.services.tratador_reclamacao import TratadorReclamacao
from src.app.domain.services.validation.ValidadorReclamacao import ValidadorReclamacao
from src.app.domain.services.classificacao__palavras import ClassificacaoPalavras


class ProcessadorReclamacaoGUI:
    """Orquestrador do fluxo de processamento de reclamações"""

    def __init__(self, dados_json_digital, texto_fisico=None):
        self.dados_json_digital = dados_json_digital
        self.texto_fisico = texto_fisico

        self.reclamacao_digital = None
        self.reclamacao_fisica = None
        self.resultado_classificacao = None

    def processar_fluxo(self):
        if self.dados_json_digital:
            self.reclamacao_digital = Reclamacao(texto_digital="", arquivo=None)
            self.reclamacao_digital.texto_regularizado = self.dados_json_digital
            self.reclamacao_digital.texto_verificado = (
                ValidadorReclamacao.validar_reclamacao(
                    self.reclamacao_digital.texto_regularizado
                )
            )

        if self.texto_fisico:
            self.reclamacao_fisica = Reclamacao(texto_digital="", arquivo=None)
            self.reclamacao_fisica.texto_fisico = self.texto_fisico
            self.reclamacao_fisica.texto_regularizado = (
                TratadorReclamacao.regularizar_texto(self.texto_fisico)
            )
            self.reclamacao_fisica.texto_verificado = (
                ValidadorReclamacao.validar_reclamacao(
                    self.reclamacao_fisica.texto_regularizado
                )
            )

        self.executar_classificacao()

    def executar_classificacao(self):
        classificador = ClassificacaoPalavras(
            frase_digital=(
                self.reclamacao_digital.texto_regularizado.get("descricao_reclamacao")
                if self.reclamacao_digital else None
            ),
            frase_fisica=(
                self.reclamacao_fisica.texto_regularizado.get("descricao_reclamacao")
                if self.reclamacao_fisica else None
            )
        )

        self.resultado_classificacao = classificador.analisar()

    def iniciar(self):
        self.processar_fluxo()
        return {
            "reclamacao_digital": self.reclamacao_digital,
            "reclamacao_fisica": self.reclamacao_fisica,
            "classificacao": self.resultado_classificacao
        }
