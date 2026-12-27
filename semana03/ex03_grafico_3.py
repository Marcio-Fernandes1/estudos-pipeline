import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('semana02/vendas.csv')

df['total'] = df['qtd'] * df['valor']


##criando grafico por produto

agrupado_produto = df.groupby('produto')['total'].sum().reset_index(name='total')
agrupado_produto = agrupado_produto.sort_values('total', ascending=True)



##criando grafico por data

agrupado_data = df.groupby('data')['total'].sum().reset_index(name='total')




fig, (esquerda, direita) = plt.subplots(1,2,figsize=(12,5))

agrupado_data.plot(x='data',y='total', kind='bar', legend=False, color='orange', ax=esquerda)
agrupado_produto.plot(x='produto',y='total', kind = 'barh', legend = False, ax=direita)

plt.tight_layout()
plt.show()