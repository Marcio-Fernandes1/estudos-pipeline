import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('semana02/vendas.csv')

df['total'] = df['qtd'] * df['valor']

agrupado_produto = df.groupby('produto')['total'].sum().reset_index(name='total')

print(agrupado_produto)

agrupado_produto.plot(x='produto',y='total', kind = 'bar', legend = False)
plt.title('Total por Produto')
plt.ylabel('Valor')
plt.tight_layout()
plt.savefig('semana03/agrupado_prod.png')
plt.show()