import requests

def buscar_cep(cep):
    url = f"https://viacep.com.br/ws/{cep}/json/"
    resposta = requests.get(url, timeout=10)
    resposta.raise_for_status()
    return resposta.json()

cep = input("Digite o CEP: ").strip().replace("-", "")

if len(cep) != 8 or not cep.isdigit():
    print("CEP inválido: digite 8 números.")
else:
    try:
        dados = buscar_cep(cep)
        if "erro" in dados:
            print("CEP não encontrado.")
        else:
            print(f'{dados["logradouro"]}, {dados["bairro"]}')
            print(f'{dados["localidade"]}/{dados["uf"]}')
    except requests.RequestException:
        print("Não consegui consultar. Verifique a internet.")