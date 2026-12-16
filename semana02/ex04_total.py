lista = [{"produto": "chip", "valor": 10.5, "qtd": 3},  # chave → valor
          {"produto": "celular", "valor": 20.0, "qtd": 2},  # adiciona no fim
          {"produto": "tablet", "valor": 7.25, "qtd": 1}] # adiciona no fim

for item in lista:
    print(item["produto"], item["valor"], item["qtd"])

def total(lista):
    soma = 0
    for item in lista:
        soma += item["valor"] * item["qtd"]
    return soma

print(total(lista))