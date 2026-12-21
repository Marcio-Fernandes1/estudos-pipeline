import csv

def ler_csv(caminho):
    linhas = []
    with open(caminho, encoding="utf-8") as arquivo:
        for linha in csv.DictReader(arquivo):
            linhas.append(linha)
    return linhas            # entrega a caixa cheia para quem chamou

def resumir(dados):
    valores = []
    for linha in dados:  # 1. monte a lista valores (igual ao degrau 5, trocando linhas por dados)
        valores.append(float(linha["valor"]))
    # 2. imprima linhas, soma, média, mínimo e máximo
    print(f"Linhas: {len(dados)}")
    print(f"Soma: {sum(valores):.2f}")
    print(f"Média: {sum(valores)/len(valores):.2f}")
    print(f"Mínimo: {min(valores):.2f}")
    print(f"Máximo: {max(valores):.2f}")

# fora das funções (sem recuo): aqui é que tudo roda
dados = ler_csv("semana02/vendas.csv")
resumir(dados)