import pandas as pd


def carregar_estoque_sistemico(caminho_arquivo: str) -> pd.DataFrame:
    """
    Carrega e padroniza o estoque sistêmico (ERP)
    """
    df = pd.read_csv(caminho_arquivo)

    # Padronização
    df.columns = df.columns.str.lower().str.strip() # Converte para minúsculas e remove espaços
    df["codigo_produto"] = df["codigo_produto"].astype(str).str.strip() # Converte para string e remove espaços
    df["quantidade_sistema"] = pd.to_numeric(
        df["quantidade_sistema"], errors="coerce"
    ).fillna(0) # Converte para número e preenche NaN com 0

    return df


def carregar_inventario_fisico(caminho_arquivo: str) -> pd.DataFrame:
    """
    Carrega e padroniza o inventário físico
    """
    df = pd.read_csv(caminho_arquivo)

    # Padronização
    df.columns = df.columns.str.lower().str.strip()
    df["codigo_produto"] = df["codigo_produto"].astype(str).str.strip()
    df["quantidade_fisica"] = pd.to_numeric(
        df["quantidade_fisica"], errors="coerce"
    ).fillna(0)

    return df
