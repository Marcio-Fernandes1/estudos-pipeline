import csv

def ler_csv():
    with open("semana02/vendas.csv", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)  # usa a 1ª linha como chaves
        dados = list(leitor)
    return dados

def resumir_csv(dados):
    valores = []
    for linha in dados:  # 1. monte a lista valores (igual ao degrau 5, trocando linhas por dados)
        valores.append(float(linha["valor"]))
    # 2. imprima linhas, soma, média, mínimo e máximo
    print(f"Linhas: {len(dados)}")
    print(f"Soma: {sum(valores):.2f}")
    print(f"Média: {sum(valores)/len(valores):.2f}")
    print(f"Mínimo: {min(valores):.2f}")
    print(f"Máximo: {max(valores):.2f}")

