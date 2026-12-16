# 1) print x return: sem return, a função devolve None
def dobro_print(n):
    print(n * 2)      # só mostra na tela

def dobro_return(n):
    return n * 2      # entrega o valor para quem chamou

x = dobro_print(5)    # mostra 10, mas x recebe None
y = dobro_return(5)   # y recebe 10
print(x, y)           # None 10

# 2) input() sempre devolve texto: converter antes de fazer conta
km = float(input("Km: "))
print(km * 0.621371)

# 3) while True só termina com break
while True:
    opcao = input("Digite 0 para sair: ")
    if opcao == "0":  # aspas: input devolve texto
        break