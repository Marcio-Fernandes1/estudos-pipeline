"""
===============================================================================
AULA 02: MÓDULOS E ESTRUTURA EM PYTHON
===============================================================================
Tópicos cobertos:
1. O que são módulos em Python (.py como arquivo importável)
2. Formas de importação: 'import modulo' vs 'from modulo import funcao'
3. Organização de código: funções utilitárias vs código de execução
4. A variável especial __name__
5. O bloco de controle 'if __name__ == "__main__":'
===============================================================================
"""

import sys
import math

# --- 1. FUNÇÕES REUTILIZÁVEIS (A "Biblioteca" do seu script) ---

def calcular_desconto(valor, percentual):
    """Calcula o valor do desconto aplicado."""
    if percentual < 0 or percentual > 100:
        raise ValueError("O percentual de desconto deve estar entre 0 e 100.")
    return valor * (percentual / 100)


def formatar_moeda(valor):
    """Formatador de exibição financeira."""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def analisar_linha_venda(produto, valor, quantidade):
    """Processa métricas de um item vendido."""
    subtotal = valor * quantidade
    return {
        "produto": produto.title(),
        "subtotal": subtotal,
        "media_unidade": subtotal / quantidade if quantidade > 0 else 0
    }


# --- 2. EXPLICAÇÃO DO 'if __name__ == "__main__":' ---
"""
Quando o Python executa um arquivo diretamente pelo terminal (ex: python script.py),
a variável interna __name__ recebe o valor especial "__main__".

Se este mesmo arquivo for importado por outro script (ex: import script),
a variável __name__ recebe o nome do arquivo ("02_modulos_e_estrutura").

O bloco abaixo serve para colocar códigos de TESTE ou EXECUÇÃO PRINCIPAL que só
devem rodar quando o arquivo for executado diretamente, evitando que rodem
sem querer durante uma importação!
"""

if __name__ == "__main__":
    print("=== EXECUTANDO O MÓDULO DIRETAMENTE ===")
    print(f"Nome do módulo atual (__name__): {__name__}")
    
    # Testando as funções utilitárias
    preco_original = 150.00
    desconto = calcular_desconto(preco_original, 15)
    preco_final = preco_original - desconto
    
    print(f"Preço Original: {formatar_moeda(preco_original)}")
    print(f"Desconto (15%): {formatar_moeda(desconto)}")
    print(f"Preço Final:    {formatar_moeda(preco_final)}")
    
    # Métrica de venda
    item = analisar_linha_venda("café especial", 25.50, 4)
    print("\nItem processado:", item)
