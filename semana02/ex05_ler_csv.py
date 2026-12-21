import csv  # módulo padrão do Python, não precisa instalar

# with fecha o arquivo sozinho no fim do bloco
with open("semana02/vendas.csv", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)  # usa a 1ª linha como chaves
    for linha in leitor:
        print(linha)                  # cada linha vira um dict
        print(type(linha["valor"]))   # repare no tipo