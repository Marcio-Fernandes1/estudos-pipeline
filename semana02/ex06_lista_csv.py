import csv

linhas = [] # lista vazia para armazenar as linhas do CSV
with open("semana02/vendas.csv", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        linhas.append(linha)

print(len(linhas))  # imprime a quantidade de linhas lidas
print(linhas[0])    # imprime a primeira linha
print(linhas[0]['produto']) # imprime o valor da coluna 'produto' da primeira linha

total = 0
for linha in linhas:                 # percorre a caixa que você encheu
    total += float(linha["valor"])   # texto vira número antes de somar

print(f"Soma: {total:.2f}")          # :.2f = 2 casas decimais
print(f"Média: {total/len(linhas):.2f}")  # média = soma / quantidade

valores = []
for linha in linhas:
    valores.append(float(linha["valor"]))  # só os números, já convertidos

print(valores)
print(f"Mínimo: {min(valores):.2f}")
print(f"Máximo: {max(valores):.2f}")