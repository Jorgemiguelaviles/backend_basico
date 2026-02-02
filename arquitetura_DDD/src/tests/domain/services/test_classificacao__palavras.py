import pytest
from src.app.domain.services.classificacao__palavras import ClassificacaoPalavras

class TestClassificacaoPalavras:

    @pytest.fixture
    def classificador_vazio(self):
        return ClassificacaoPalavras("", "")

    def test_remover_acentos(self):
        """Testa a função estática de limpeza de caracteres especiais"""
        assert ClassificacaoPalavras.remover_acentos("Atenção ao Crédito") == "Atencao ao Credito"

    def test_normalizar_texto(self, classificador_vazio):
        """Testa se o texto fica em minúsculo e sem acentos"""
        assert classificador_vazio.normalizar_texto("AÇAO!") == "acao!"

    def test_quebrar_em_palavras(self, classificador_vazio):
        """Testa o split por regex removendo caracteres não alfabéticos"""
        texto = "fatura; (erro) - app"
        assert classificador_vazio.quebrar_em_palavras(texto) == ["fatura", "erro", "app"]

    def test_hierarquia_classificacao_completa(self):
        """
        Garante a cobertura de Primária, Secundária e Terciária.
        Lógica:
        - Total de palavras: 20
        - Limite (10%): 2
        """
        # Montando as palavras para garantir que o split resulte em EXATAMENTE 20
        palavras_aplicativo = ["app", "aplicativo", "erro"] # 3 termos únicos
        palavras_acesso = ["acessar", "login"]              # 2 termos únicos
        palavras_cobranca = ["fatura"]                     # 1 termo único
        palavras_neutras = ["neutro"] * 14                 # 14 termos neutros
        
        # Total: 3 + 2 + 1 + 14 = 20 palavras
        todas_as_palavras = palavras_aplicativo + palavras_acesso + palavras_cobranca + palavras_neutras
        texto_base = " ".join(todas_as_palavras)
        
        classificador = ClassificacaoPalavras(texto_base, "")
        analise = classificador.analisar_texto(texto_base)

        # Asserts de controle
        assert len(analise["lista_palavras"]) == 20
        assert analise["total_palavras"] == 20
        assert analise["limite_secundaria"] == 2
        
        # Verificação da lógica de hierarquia
        # Primária (maior contagem: 3)
        assert "aplicativo" in analise["classificacoes_primarias"]
        
        # Secundária (contagem 2 >= limite 2)
        assert "acesso" in analise["classificacoes_secundarias"]
        
        # Terciária (contagem 1 < limite 2)
        assert "cobranca" in analise["classificacoes_terciarias"]

    def test_classificar_temas_sem_match(self):
        """Testa o retorno de listas vazias quando nada é encontrado"""
        classificador = ClassificacaoPalavras("texto aleatorio", "")
        p, s, t = classificador.classificar_temas(["texto", "aleatorio"], 1)
        assert p == [] and s == [] and t == []

    def test_analisar_metodo_principal(self):
        """Testa o orquestrador que separa digital de física"""
        classificador = ClassificacaoPalavras("app travando", "fatura indevida")
        resultado = classificador.analisar()

        assert resultado["digital"]["total_palavras"] == 2
        assert "aplicativo" in resultado["digital"]["classificacoes_primarias"]
        assert "cobranca" in resultado["fisica"]["classificacoes_primarias"]

    def test_analisar_com_nulos(self):
        """Garante que o código não quebra se as frases forem None"""
        classificador = ClassificacaoPalavras(None, None)
        resultado = classificador.analisar()
        assert resultado["digital"] is None
        assert resultado["fisica"] is None

    def test_termos_compostos(self):
        """Testa se o código identifica 'credito imobiliario' (termo com espaço)"""
        texto = "estou buscando credito imobiliario"
        classificador = ClassificacaoPalavras(texto, "")
        # O split quebra em palavras, mas o join no classificar_temas deve achar o termo
        analise = classificador.analisar_texto(texto)
        assert "imobiliario" in analise["classificacoes_primarias"]