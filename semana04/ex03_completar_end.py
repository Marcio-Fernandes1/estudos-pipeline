import requests
import pandas as pd

def buscar_cep(cep):
    url = f'https://viacep.com.br/ws/{cep.replace('-','')}/json/'
    resposta = requests.get(url, timeout=10)
    resposta.raise_for_status()
    return resposta.json()

def completar_endereco(df):
    enderecos = {}
    for cep in df['cep'].unique():
        enderecos[cep] = buscar_cep(cep)
    for coluna in ['logradouro','bairro','uf']:
        df[coluna] = df['cep'].map(lambda cep: enderecos[cep].get(coluna,''))
    return df

vendas = pd.read_csv('semana04/vendas_grande.csv')
vendas = completar_endereco(vendas)
vendas.to_csv('semana04/vendas_com_endereco.csv', index=False, encoding= 'utf-8-sig')
