import pandas as pd


def calcular_indicadores(conciliado: pd.DataFrame) -> dict:
    """
    Calcula indicadores de acuracidade de estoque
    """

    total_skus = conciliado["codigo_produto"].nunique() # Conta o número de SKUs únicos

    skus_ok = conciliado[conciliado["status"] == "OK"].shape[0] # Conta o número de SKUs OK
    skus_divergentes = conciliado[conciliado["status"] == "DIVERGÊNCIA"].shape[0] # Conta o número de SKUs DIVERGENTES
    skus_nao_cadastrados = conciliado[conciliado["status"] == "NÃO CADASTRADO"].shape[0] # Conta o número de SKUs NÃO CADASTRADOS
    skus_nao_contados = conciliado[conciliado["status"] == "NÃO CONTADO"].shape[0] # Conta o número de SKUs NÃO CONTADOS

    acuracidade = (skus_ok / total_skus) * 100 if total_skus > 0 else 0 # Calcula a acuracidade percentual

    indicadores = {
        "total_skus": total_skus, # Total de SKUs
        "skus_ok": skus_ok, # SKUs OK
        "skus_divergentes": skus_divergentes, # SKUs DIVERGENTES
        "skus_nao_cadastrados": skus_nao_cadastrados, # SKUs NÃO CADASTRADOS
        "skus_nao_contados": skus_nao_contados, # SKUs NÃO CONTADOS
        "acuracidade_percentual": round(acuracidade, 2) # Acuracidade percentual
    }

    return indicadores
