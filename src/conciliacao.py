import pandas as pd


def conciliar_estoques(
    estoque_sistemico: pd.DataFrame,
    inventario_fisico: pd.DataFrame
) -> pd.DataFrame:
    """
    Realiza a conciliação entre estoque sistêmico e inventário físico
    """

    conciliado = pd.merge(
        estoque_sistemico,
        inventario_fisico,
        on="codigo_produto",
        how="outer",
        suffixes=("_sistema", "_fisico")
    )

    # Preenchendo valores nulos
    conciliado["quantidade_sistema"] = conciliado["quantidade_sistema"].fillna(0)
    conciliado["quantidade_fisica"] = conciliado["quantidade_fisica"].fillna(0)

    # Diferença
    conciliado["diferenca"] = (
        conciliado["quantidade_fisica"] - conciliado["quantidade_sistema"]
    )

    # Status do item
    conciliado["status"] = conciliado.apply(classificar_status, axis=1)

    return conciliado


def classificar_status(linha) -> str:
    if linha["quantidade_sistema"] > 0 and linha["quantidade_fisica"] > 0:
        if linha["diferenca"] == 0:
            return "OK"
        else:
            return "DIVERGÊNCIA"

    if linha["quantidade_sistema"] == 0 and linha["quantidade_fisica"] > 0:
        return "NÃO CADASTRADO"

    if linha["quantidade_sistema"] > 0 and linha["quantidade_fisica"] == 0:
        return "NÃO CONTADO"

    return "SEM MOVIMENTO"
