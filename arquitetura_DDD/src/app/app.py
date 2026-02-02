from tkinter import Tk, filedialog
from src.app.infraestructure.extractors.extrator import Extrator
from src.app.application.processador_reclamacao import ProcessadorReclamacaoGUI


def imprimir_classificacao(tipo: str, dados: dict):
    print(f"\n=== CLASSIFICAÇÃO {tipo.upper()} ===")

    if not dados:
        print("Nenhum dado disponível.")
        return

    print(f"Total de palavras: {dados['total_palavras']}")
    print(f"Limite para secundária (10%): {dados['limite_secundaria']}")

    print("\nPrimárias:")
    for t in dados["classificacoes_primarias"] or ["Nenhuma"]:
        print(f" - {t}")

    print("\nSecundárias:")
    for t in dados["classificacoes_secundarias"] or ["Nenhuma"]:
        print(f" - {t}")

    print("\nTerciárias:")
    for t in dados["classificacoes_terciarias"] or ["Nenhuma"]:
        print(f" - {t}")


if __name__ == "__main__":

    root = Tk()
    root.withdraw()

    arquivo = filedialog.askopenfilename(
        title="Selecione o arquivo físico",
        filetypes=[("PDF", "*.pdf"), ("Word", "*.docx")]
    )

    texto_fisico = Extrator.extrair_texto(arquivo) if arquivo else None

    DADOS_JSON_DIGITAL = {
        "nome_completo": "Meu Nome de Exemplo",
        "cpf_cnpj": "945.542.550-50",
        "agencia_conta": "1234/12345",
        "descricao_reclamacao": (
            "Estou com problemas para acessar a minha conta, "
            "pois o aplicativo está travando muito"
        ),
        "data_ocorrido": "18/12/2001",
        "valor_envolvido": "100,00",
        "id_protocolo": "#IT-2026-99210"
    }

    app = ProcessadorReclamacaoGUI(
        dados_json_digital=DADOS_JSON_DIGITAL,
        texto_fisico=texto_fisico
    )

    resultado = app.iniciar()

    imprimir_classificacao("digital", resultado["classificacao"].get("digital"))
    imprimir_classificacao("física", resultado["classificacao"].get("fisica"))

    input("\nPressione Enter para encerrar...")
