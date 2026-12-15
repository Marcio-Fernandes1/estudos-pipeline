def km_para_milhas(km_milhas):
    """Converts kilometers to miles."""
    return km_milhas * 0.621371

def c_para_f(celsius):
    """Converts Celsius to Fahrenheit."""
    return (celsius * 9/5) + 32

def kg_para_libras(kg):
    """Converts kilograms to pounds."""
    return kg * 2.20462

while True:
    print("Escolha uma opção:")
    print("1. Converter km para milhas")
    print("2. Converter Celsius para Fahrenheit")
    print("3. Converter kg para libras")
    print("4. Sair")

    opcao = input("Digite o número da opção desejada: ")

    if opcao == "1":
        km = float(input("Digite a distância em quilômetros: "))
        milhas = km_para_milhas(km)
        print(f"{km} km é igual a {milhas:.2f} milhas.")
    elif opcao == "2":
        celsius = float(input("Digite a temperatura em Celsius: "))
        fahrenheit = c_para_f(celsius)
        print(f"{celsius}°C é igual a {fahrenheit:.2f}°F.")
    elif opcao == "3":
        kg = float(input("Digite o peso em quilogramas: "))
        libras = kg_para_libras(kg)
        print(f"{kg} kg é igual a {libras:.2f} libras.")
    elif opcao == "4":
        print("Saindo do programa.")
        break
    else:
        print("Opção inválida. Tente novamente.")