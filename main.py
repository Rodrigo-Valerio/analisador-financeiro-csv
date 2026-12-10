import csv
import os


def ler_e_validar_csv(caminho_arquivo: str) -> tuple[list[dict], list[dict]]:
    """Lê um arquivo CSV e separa registros válidos de registros com inconsistências."""
    validos = []
    invalidos = []

    if not os.path.exists(caminho_arquivo):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_arquivo}")

    with open(caminho_arquivo, mode="r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)

        for numero_linha, linha in enumerate(leitor, start=2):
            descricao = linha.get("descricao", "").strip()
            categoria = linha.get("categoria", "").strip()
            valor_str = linha.get("valor", "").strip()

            # Regra 1: Campos obrigatórios preenchidos
            if not descricao or not categoria:
                invalidos.append({"linha": numero_linha, "motivo": "Descrição ou categoria vazia", "dados": linha})
                continue

            # Regra 2: Valor numérico e estritamente positivo
            try:
                valor = float(valor_str)
                if valor <= 0:
                    invalidos.append({"linha": numero_linha, "motivo": "Valor menor ou igual a zero", "dados": linha})
                    continue
            except ValueError:
                invalidos.append({"linha": numero_linha, "motivo": "Valor não numérico", "dados": linha})
                continue

            validos.append({
                "data": linha.get("data", "").strip(),
                "descricao": descricao,
                "categoria": categoria,
                "valor": valor,
            })

    return validos, invalidos


def calcular_resumo(registros: list[dict]) -> dict:
    """Calcula totais de receitas, despesas e saldo final."""
    total_receitas = sum(r["valor"] for r in registros if r["categoria"].lower() == "receita")
    total_despesas = sum(r["valor"] for r in registros if r["categoria"].lower() == "despesa")
    saldo = total_receitas - total_despesas

    return {
        "quantidade_validos": len(registros),
        "total_receitas": total_receitas,
        "total_despesas": total_despesas,
        "saldo": saldo,
    }


def exibir_relatorio(resumo: dict, invalidos: list[dict]) -> None:
    """Exibe o relatório formatado no terminal."""
    print("\n=== RELATÓRIO DE ANÁLISE FINANCEIRA ===")
    print(f"Registros válidos processados: {resumo['quantidade_validos']}")
    print(f"Total de Receitas: R$ {resumo['total_receitas']:.2f}")
    print(f"Total de Despesas: R$ {resumo['total_despesas']:.2f}")
    print(f"Saldo Líquido:     R$ {resumo['saldo']:.2f}")

    print(f"\n=== INCONSISTÊNCIAS ENCONTRADAS ({len(invalidos)}) ===")
    for erro in invalidos:
        print(f"- Linha {erro['linha']}: {erro['motivo']} | Dados: {erro['dados']}")


if __name__ == "__main__":
    ARQUIVO_ENTRADA = "dados_exemplo.csv"
    try:
        registros_validos, registros_invalidos = ler_e_validar_csv(ARQUIVO_ENTRADA)
        resumo_financeiro = calcular_resumo(registros_validos)
        exibir_relatorio(resumo_financeiro, registros_invalidos)
    except Exception as erro:
        print(f"Erro ao processar arquivo: {erro}")