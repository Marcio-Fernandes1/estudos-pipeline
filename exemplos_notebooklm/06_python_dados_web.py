"""
===============================================================================
AULA 06: PYTHON PARA DADOS DA WEB E APIS
===============================================================================
Tópicos cobertos:
1. O que é uma API REST e requisições HTTP (GET)
2. Uso da biblioteca 'requests': requests.get(url, timeout=10)
3. Validação de Status Code (200 OK) e raise_for_status()
4. Decodificação de JSON para dicionário Python: resposta.json()
5. Acesso seguro a chaves com .get('chave', 'valor_padrao')
6. Tratamento de exceções de rede (requests.RequestException)
7. Exemplo prático: enriquecendo dados de CEP com a API pública ViaCEP
===============================================================================
"""

import requests
import pandas as pd


def consultar_cep_viacep(cep):
    """
    Realiza uma requisição GET para a API ViaCEP e retorna o dicionário com os dados.
    """
    # Higienização simples do CEP
    cep_limpo = str(cep).replace("-", "").replace(".", "").strip()
    if len(cep_limpo) != 8 or not cep_limpo.isdigit():
        print(f"⚠️ CEP inválido: '{cep}'. O CEP deve conter exatamente 8 dígitos.")
        return None

    url = f"https://viacep.com.br/ws/{cep_limpo}/json/"
    print(f"🌐 Fazendo requisição GET para: {url}")

    try:
        # Timeout de 10 segundos evita que o script trave infinitamente se o servidor cair
        resposta = requests.get(url, timeout=10)
        
        # Lança HTTPError se o status code for 4xx ou 5xx
        resposta.raise_for_status()
        
        # Converte o corpo do JSON da resposta em um dicionário Python
        dados = resposta.json()
        
        # A API do ViaCEP retorna {"erro": "true"} se o CEP não existir no banco
        if "erro" in dados and dados["erro"] == "true":
            print(f"⚠️ CEP {cep_limpo} não encontrado na base do ViaCEP.")
            return None
            
        return dados

    except requests.HTTPError as err_http:
        print(f"❌ Erro HTTP na requisição: {err_http}")
        return None
    except requests.RequestException as err_net:
        print(f"❌ Erro de Conexão/Rede: {err_net}")
        return None


def enriquecer_dataframe_com_ceps():
    """
    Simula uma tabela de clientes com CEPs e busca os endereços completos na Web.
    Equivalente a um 'JOIN' entre sua tabela local e o banco da API pública!
    """
    print("\n=== ENRIQUECENDO TABELA LOCAL COM DADOS DA WEB ===")
    clientes = pd.DataFrame({
        "cliente": ["Ana", "Carlos", "Beatriz"],
        "cep": ["01001000", "20040002", "99999999"]  # 01001000=SP, 20040002=RJ, 99999999=Inválido
    })

    logradouros = []
    bairros = []
    cidades = []
    estados = []

    for idx, linha in clientes.iterrows():
        info_cep = consultar_cep_viacep(linha["cep"])
        if info_cep:
            logradouros.append(info_cep.get("logradouro", "N/A"))
            bairros.append(info_cep.get("bairro", "N/A"))
            cidades.append(info_cep.get("localidade", "N/A"))
            estados.append(info_cep.get("uf", "N/A"))
        else:
            logradouros.append("Não Encontrado")
            bairros.append("Não Encontrado")
            cidades.append("Não Encontrado")
            estados.append("Não Encontrado")

    # Adiciona as novas colunas trazidas da API ao DataFrame
    clientes["logradouro"] = logradouros
    clientes["bairro"] = bairros
    clientes["cidade"] = cidades
    clientes["uf"] = estados

    print("\n--- Resultado Final da Tabela Enriquecida ---")
    print(clientes)


if __name__ == "__main__":
    # Teste isolado da consulta de CEP
    info_se = consultar_cep_viacep("01001-000")
    if info_se:
        print("\nDados recebidos da API:")
        print(f"Logradouro: {info_se.get('logradouro')}")
        print(f"Bairro:     {info_se.get('bairro')}")
        print(f"Cidade/UF:  {info_se.get('localidade')}/{info_se.get('uf')}")

    # Teste de integração com DataFrame
    enriquecer_dataframe_com_ceps()
