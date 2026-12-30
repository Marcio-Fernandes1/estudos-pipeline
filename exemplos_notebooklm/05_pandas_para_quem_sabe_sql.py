"""
===============================================================================
AULA 05: PANDAS PARA QUEM SABE SQL
===============================================================================
Dicionário Prático de Equivalência SQL -> Pandas:
  - SELECT * FROM tabela           -> df = pd.read_csv('tabela.csv')
  - SELECT col1, col2               -> df[['col1', 'col2']]
  - WHERE valor > 7 AND qtd >= 2   -> df[(df['valor'] > 7) & (df['qtd'] >= 2)]
  - ORDER BY valor DESC            -> df.sort_values(by='valor', ascending=False)
  - GROUP BY prod SUM(total)       -> df.groupby('prod')['total'].sum().reset_index()
  - INNER JOIN tab2 ON id          -> pd.merge(t1, t2, on='id', how='inner')
  - LIMIT 10                       -> df.head(10)
===============================================================================
"""

import pandas as pd
import matplotlib.pyplot as plt


def carregar_dados_exemplo():
    """Cria um arquivo CSV de teste e o carrega no Pandas."""
    conteudo_csv = """data,produto,valor,qtd,regiao
2026-12-01,cafe,5.00,2,Sul
2026-12-01,pao,8.00,1,Sudeste
2026-12-02,cafe,5.00,3,Sul
2026-12-02,queijo,30.00,1,Sudeste
2026-12-03,leite,7.50,2,Nordeste
2026-12-03,queijo,30.00,2,Sudeste
"""
    with open('vendas_sql.csv', 'w', encoding='utf-8') as f:
        f.write(conteudo_csv)
    
    # EQUIVALENTE SQL: SELECT * FROM vendas_sql.csv;
    df = pd.read_csv('vendas_sql.csv')
    return df


def fluxo_pandas_estilo_sql(df):
    print("=== 1. VISUALIZAÇÃO INICIAL (SELECT * LIMIT 3) ===")
    print(df.head(3))

    print("\n=== 2. PROJEÇÃO DE COLUNAS (SELECT produto, valor) ===")
    print(df[["produto", "valor"]].head(3))

    print("\n=== 3. FILTRAGEM (WHERE valor > 7.00 AND qtd >= 1) ===")
    # REGRA DE OURO NO PANDAS:
    # 1. Use & para AND, | para OR
    # 2. Use PARÊNTESES obrigatórios em cada condição
    # 3. NUNCA ESQUEÇA DE GUARDAR O RESULTADO COM '=' (df_filtrado = ...)
    
    condicao = (df['valor'] > 7.00) & (df['qtd'] >= 1)
    df_caros = df[condicao]
    print(df_caros)

    print("\n=== 4. COLUNA CALCULADA (total_item = valor * qtd) ===")
    df["total_item"] = df["valor"] * df["qtd"]
    print(df[["produto", "valor", "qtd", "total_item"]])

    print("\n=== 5. AGRUPAMENTO (GROUP BY produto SUM(total_item)) ===")
    # reset_index() transforma a chave do grupo de volta em coluna normal da tabela
    agrupado = df.groupby("produto")["total_item"].sum().reset_index()
    agrupado = agrupado.sort_values(by="total_item", ascending=False)
    print(agrupado)

    return agrupado


def gerar_grafico_agrupado(df_agrupado):
    """Gera um gráfico simples a partir do resultado do GroupBy."""
    print("\n=== 6. GERANDO GRÁFICO DO RESULTADO ===")
    plt.figure(figsize=(8, 4))
    plt.bar(df_agrupado["produto"], df_agrupado["total_item"], color="#1b365d")
    plt.title("Faturamento Total por Produto")
    plt.xlabel("Produto")
    plt.ylabel("Total (R$)")
    plt.tight_layout()
    
    # Salva o gráfico em arquivo
    plt.savefig("faturamento_por_produto.png")
    print("Gráfico salvo com sucesso como 'faturamento_por_produto.png'.")


if __name__ == "__main__":
    df_vendas = carregar_dados_exemplo()
    df_resumo = fluxo_pandas_estilo_sql(df_vendas)
    gerar_grafico_agrupado(df_resumo)
