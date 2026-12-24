import pandas as pd # pd é apelido para pandas

df = pd.read_csv('semana02/vendas.csv') # df é o nome do DataFrame

print(df.head(3)) # mostra as 3 primeiras linhas do DataFrame
print(f"Soma dos valores da coluna 'valor': {df['valor'].sum():.1f}") # soma os valores da coluna 'valor'
print(f"Média dos valores da coluna 'valor': {df['valor'].mean():.1f}") # calcula a média dos valores da coluna 'valor'
print(f"Máximo valor da coluna 'valor': {df['valor'].max():.1f}") # mostra o maior valor da coluna 'valor'
print(f"Mínimo valor da coluna 'valor': {df['valor'].min():.1f}") # mostra o menor valor da coluna 'valor'

df[df['valor'] > 20] # filtra as linhas onde o valor é maior que 20
print(len(df))  # mostra o número de linhas do DataFrame

mais_caros = df[df['valor'] > 20] # cria um novo DataFrame com os valores maiores que 20
print(f"DataFrame com os valores maiores que 20:\n{mais_caros}") # mostra o novo DataFrame
print(f"Número de linhas do DataFrame 'mais_caros': {len(mais_caros)}") # mostra o número de linhas do novo DataFrame

maiores_qtds = df[df['qtd'] >= 2] # cria um novo DataFrame com as quantidades maiores ou iguais a 2
print(f"DataFrame com as quantidades maiores ou iguais a 2:\n{maiores_qtds}") # mostra o novo DataFrame
print(f"Número de linhas do DataFrame 'maiores_qtds': {len(maiores_qtds)}") # mostra o número de linhas do novo DataFrame

df['total'] = df['valor'] * df['qtd'] # cria uma nova coluna 'total' com o valor total de cada venda
print(f"DataFrame com a nova coluna 'total':\n{df}") # mostra o DataFrame com a nova coluna

por_produto = df.groupby("produto")["total"].sum().reset_index(name="total")
print(f"Total de vendas por produto:\n{por_produto}") # mostra o total de vendas por produto

ranking = por_produto.sort_values('total', ascending=False) # ordena os produtos pelo total de vendas em ordem decrescente
print(f"Ranking de produtos por total de vendas:\n{ranking}") # mostra o ranking