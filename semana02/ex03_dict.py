venda = {"produto": "chip", "valor": 10.5}  # chave → valor
print(venda["produto"])          # acessa pela chave, não pela posição
venda["qtd"] = 3                 # adiciona chave nova
print(venda.get("desconto", 0))  # chave que não existe: devolve 0 em vez de erro
for chave, valor in venda.items():
    print(chave, "=", valor)
print(venda["desconto"])