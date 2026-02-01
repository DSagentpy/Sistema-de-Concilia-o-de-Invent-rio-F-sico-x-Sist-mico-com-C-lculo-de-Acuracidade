import pandas as pd
from datetime import datetime


def gerar_relatorios(conciliado: pd.DataFrame, indicadores: dict):
    """
    Gera relatórios finais em Excel
    """

    data_execucao = datetime.now().strftime("%Y-%m-%d")

    # Relatório 1 — Base completa conciliada
    conciliado.to_excel(
        f"reports/conciliacao_completa_{data_execucao}.xlsx",
        index=False
    )

    # Relatório 2 — Apenas divergências
    divergencias = conciliado[conciliado["status"] != "OK"]

    divergencias.to_excel(
        f"reports/divergencias_{data_execucao}.xlsx",
        index=False
    )

    # Relatório 3 — Indicadores
    indicadores_df = pd.DataFrame(
        list(indicadores.items()),
        columns=["indicador", "valor"]
    )

    indicadores_df.to_excel(
        f"reports/indicadores_acuracidade_{data_execucao}.xlsx",
        index=False
    )
