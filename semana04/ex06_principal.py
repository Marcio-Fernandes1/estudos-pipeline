from ex05_arquivo import ler_arquivo   # nome do arquivo, sem .py

linhas = ler_arquivo("semana02/vendas.csv")  # guarda o que a função entrega
print(len(linhas), "linhas")
print(linhas[0])                   # primeira linha: o cabeçalho