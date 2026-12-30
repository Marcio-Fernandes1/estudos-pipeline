"""
===============================================================================
AULA 01: COMO PROCESSAR CSV NO PYTHON PURO
===============================================================================
Tópicos cobertos:
1. Abertura de arquivos com open() e modos 'r', 'w', 'a'
2. Uso seguro do gerenciador de contexto 'with'
3. csv.DictReader: leitura de CSV onde cada linha vira um dicionário
4. Conversão obrigatória de str para float/int para realizar cálculos
5. Leitura e acumulação em listas com .append()
6. Gravando novos arquivos CSV com csv.writer e writerow() / writerows()
===============================================================================
"""

import csv

# --- EXEMPLE DE DADOS EM MEMÓRIA (Simulando um vendas.csv) ---
# Em SQL seria uma tabela com colunas: data, produto, qtd, valor

def exemplo_leitura_e_filtro(caminho_arquivo_entrada):
    """
    Equivalente SQL:
    SELECT data, produto, qtd, valor, (qtd * valor) AS total_item
    FROM vendas
    WHERE qtd >= 2;
    """
    vendas_filtradas = []
    faturamento_total = 0.0

    # 1. 'with' garante o fechamento automático do arquivo ao sair do bloco
    # 2. mode='r' indica modo de leitura (Read)
    # 3. newline='' é recomendação oficial do módulo csv para evitar linhas em branco
    with open(caminho_arquivo_entrada, mode='r', newline='', encoding='utf-8') as f_entrada:
        # DictReader usa a 1ª linha como chave do dicionário (ex: linha["produto"])
        leitor = csv.DictReader(f_entrada)
        
        for linha in leitor:
            # ATENÇÃO: Dados de CSV sempre chegam como texto (str).
            # É OBRIGATÓRIO converter para int() ou float() antes de fazer contas!
            qtd = int(linha['qtd'])
            valor = float(linha['valor'])
            
            # Filtro WHERE qtd >= 2
            if qtd >= 2:
                total_item = qtd * valor
                faturamento_total += total_item
                
                # Armazena os dados processados em uma lista
                vendas_filtradas.append({
                    'data': linha['data'],
                    'produto': linha['produto'],
                    'qtd': qtd,
                    'valor': valor,
                    'total_item': total_item
                })

    return vendas_filtradas, faturamento_total


def exemplo_escrita_csv(caminho_arquivo_saida, dados):
    """
    Grava os dados processados em um novo arquivo CSV.
    mode='w' cria o arquivo do zero (se já existir, SOBRESCREVE o conteúdo).
    mode='a' adicionaria ao final (Append).
    """
    with open(caminho_arquivo_saida, mode='w', newline='', encoding='utf-8') as f_saida:
        campos = ['data', 'produto', 'qtd', 'valor', 'total_item']
        escritor = csv.DictWriter(f_saida, fieldnames=campos)
        
        # Escreve a linha do cabeçalho
        escritor.writeheader()
        
        # Escreve todas as linhas da lista de uma só vez
        escritor.writerows(dados)
        print(f"Arquivo '{caminho_arquivo_saida}' gravado com sucesso!")


if __name__ == "__main__": 
    # Teste prático do fluxo
    # Criando um CSV temporário para demonstração
    #with open('exemplos_notebooklm/vendas_demo.csv', mode='w', newline='', encoding='utf-8') as f
    #    f.write("data,produto,qtd,valor\n")
    #    f.write("2026-12-01,cafe,2,5.00\n")
    #    f.write("2026-12-01,pao,1,8.00\n")
    #    f.write("2026-12-02,cafe,3,5.00\n")
    #    f.write("2026-12-02,queijo,1,30.00\n")

    dados, total = exemplo_leitura_e_filtro('semana04/vendas_grande.csv')
    print(f"Linhas filtradas (qtd >= 2): {len(dados)}")
    print(f"Faturamento Total Filtrado: R$ {total:,.2f}")
    
    exemplo_escrita_csv('exemplos_notebooklm/relatorio_vendas.csv', dados)
