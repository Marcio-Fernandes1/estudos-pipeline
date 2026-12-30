def ler_arquivo(caminho):
    try:
        with open(caminho, encoding='utf-8') as arquivo:
            return arquivo.readlines()
    except FileNotFoundError:
        print('arquivo nao encontrado',caminho)
        return[]
