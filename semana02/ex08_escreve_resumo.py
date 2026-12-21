import csv

def ler_csv(caminho):
    linhas = []
    with open(caminho, encoding="utf-8") as arquivo:
        for linha in csv.DictReader(arquivo):
            linhas.append(linha)
    return linhas    


def resumir(dados):
    valores = []
    for linha in dados:
        valores.append(float(linha["valor"]))
    return {                                   # entrega, não mostra
        "linhas": len(dados),
        "soma": round(sum(valores), 2),
        "media": round(sum(valores) / len(valores), 2),
        "minimo": min(valores),
        "maximo": max(valores),
    }

def salvar_resumo(resumo, caminho):
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["metrica", "valor"])     # cabeçalho
        for chave, valor in resumo.items():        # .items() = pares chave/valor
            escritor.writerow([chave, valor])       # uma linha por métrica

dados = ler_csv("semana02/vendas.csv")
resumo = resumir(dados)
print(resumo)                                        # confere na tela
salvar_resumo(resumo, "semana02/resumo.csv")