"""
===============================================================================
AULA 04: INTRODUÇÃO AO PANDAS - SERIES E DATAFRAMES
===============================================================================
Tópicos cobertos:
1. O que é uma Series (estrutura 1D com índice e valores)
2. O que é um DataFrame (estrutura 2D tabular - linhas e colunas)
3. Métodos essenciais de inspeção: .head(), .info(), .describe(), .dtypes, .shape
4. Seleção de colunas simples e múltiplas
5. Indexação e fatiamento: .loc[] (por rótulo/nome) vs .iloc[] (por posição numéric)
6. Estatísticas descritivas vetorizadas (.sum(), .mean(), .min(), .max())
===============================================================================
"""

import pandas as pd


def demonstracao_series():
    """Series: coluna única com índice associado (unidimensional)."""
    print("\n=== 1. CRIANDO UMA SERIES NO PANDAS ===")
    precos = pd.Series([5.00, 8.00, 5.00, 30.00], name="valor")
    print(precos)
    print("Média da Series:", precos.mean())
    print("Soma da Series: ", precos.sum())


def demonstracao_dataframe():
    """DataFrame: tabela bidimensional organizada em linhas e colunas."""
    print("\n=== 2. CRIANDO UM DATAFRAME ===")
    dados = {
        "produto": ["cafe", "pao", "cafe", "queijo", "leite"],
        "valor": [5.00, 8.00, 5.00, 30.00, 7.50],
        "qtd": [2, 1, 3, 1, 2],
        "regiao": ["Sul", "Sudeste", "Sul", "Sudeste", "Nordeste"]
    }
    df = pd.DataFrame(dados)
    print(df)

    print("\n--- Inspeção Inicial do DataFrame ---")
    print("Formato (Linhas, Colunas):", df.shape)
    print("\nTipos de Dados (.dtypes):")
    print(df.dtypes)
    print("\nPrimeiras 2 linhas (.head(2)):")
    print(df.head(2))

    print("\n--- Seleção de Colunas ---")
    print("1 Coluna (Retorna Series):")
    print(df["produto"])
    
    print("\nMúltiplas Colunas (Retorna DataFrame):")
    print(df[["produto", "valor"]])

    print("\n--- Indexação e Fatiamento: .loc vs .iloc ---")
    # .loc usa rótulos de linha e nomes de colunas
    print("Usando .loc[0, 'produto'] ->", df.loc[0, "produto"])
    print("Usando .loc[0:2, ['produto', 'valor']]:")
    print(df.loc[0:2, ["produto", "valor"]])

    # .iloc usa posições numéricas inteiras (0-indexed, padrão Python/NumPy)
    print("\nUsando .iloc[0:2, 0:2] (Linhas 0 e 1, Colunas 0 e 1):")
    print(df.iloc[0:2, 0:2])

    print("\n--- Operações Vetorizadas sem Loops ---")
    # Em Pandas, operações ocorrem coluna a coluna instantaneamente!
    df["total_item"] = df["valor"] * df["qtd"]
    print(df[["produto", "valor", "qtd", "total_item"]])


if __name__ == "__main__":
    demonstracao_series()
    demonstracao_dataframe()
