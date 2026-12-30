texto = input("Valor da venda: ")   # sempre chega como texto

try:                                # tente fazer isto
    valor = float(texto)            # falha se não for número
    print("Com frete:", valor + 10)
except ValueError:                  # se falhar na conversão, cai aqui
    print("Digite um número, ex: 19.90")

print("Fim")                        # roda nos dois casos