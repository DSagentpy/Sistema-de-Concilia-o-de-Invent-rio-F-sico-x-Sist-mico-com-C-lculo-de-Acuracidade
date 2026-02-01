import pandas as pd


def validar_dados(df: pd.DataFrame, tipo: str) -> pd.DataFrame:
    """
    Valida dados críticos antes da conciliação
    """
    if tipo == "sistema":
        df = df[df["quantidade_sistema"] >= 0]
    elif tipo == "fisico":
        df = df[df["quantidade_fisica"] >= 0]

    return df


def remover_duplicidades(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove duplicidades de código de produto
    """
    return df.drop_duplicates(subset=["codigo_produto"])
