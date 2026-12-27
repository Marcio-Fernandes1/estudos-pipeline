import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('semana02/vendas.csv')

df['total'] = df['qtd'] * df['valor']

agrupado_data = df.groupby('data')['total'].sum().reset_index(name='total')

print(agrupado_data)

agrupado_data.plot(x='data',y='total', kind='bar', legend=False, color='orange')
plt.title('Total por Data')
plt.ylabel('Valor')
plt.tight_layout()
plt.savefig('semana03/agrupado_data.png')
plt.show()