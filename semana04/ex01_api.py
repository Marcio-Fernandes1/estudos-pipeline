import requests                      # biblioteca que fala com APIs

url = "https://viacep.com.br/ws/20040002/json/"
resposta = requests.get(url, timeout=10)   # GET = pedir dados (tipo um SELECT)
print(resposta.status_code)          # 200

dados = resposta.json()              # JSON vira dicionário
print(dados["logradouro"])           # Praça da Sé
print(dados["localidade"])           # São Paulo
print(f'{dados["localidade"]}/{dados["uf"]}')   # São Paulo/SP

print(dados)