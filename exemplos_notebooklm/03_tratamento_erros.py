"""
===============================================================================
AULA 03: TRATAMENTO DE ERROS E EXCEÇÕES EM PYTHON
===============================================================================
Tópicos cobertos:
1. Estrutura do bloco try / except / else / finally
2. Captura de exceções específicas (ValueError, FileNotFoundError, KeyError)
3. Boas práticas: evitando exceções genéricas (não use 'except:' cego)
4. Cláusula 'else': executa quando NENHUM erro ocorre no try
5. Cláusula 'finally': executa SEMPRE (ideal para fechar conexões)
6. Lançando exceções manualmente com 'raise'
===============================================================================
"""

import csv


def converter_valor_seguro(texto_valor):
    """
    Tenta converter um texto para número decimal (float).
    Trata ValueError se o texto for inválido (ex: 'R$ 10', 'null', 'N/A').
    """
    try:
        # Tenta a conversão direta
        valor_limpo = texto_valor.replace("R$", "").replace(",", ".").strip()
        return float(valor_limpo)
    except ValueError as e:
        print(f"⚠️ Erro de conversão: O valor '{texto_valor}' não é um número válido. ({e})")
        return 0.0


def ler_arquivo_com_tratamento(caminho):
    """
    Exemplo completo de leitura de arquivo com tratamento robusto de erros.
    """
    print(f"\n--- Tentando ler o arquivo: {caminho} ---")
    try:
        with open(caminho, mode='r', encoding='utf-8') as f:
            leitor = csv.DictReader(f)
            linhas = list(leitor)
            print(f"Sucesso! {len(linhas)} linhas lidas.")
            return linhas

    except FileNotFoundError:
        print(f"❌ Erro Crítico: O arquivo '{caminho}' não foi encontrado no disco.")
        return []

    except PermissionError:
        print(f"❌ Erro de Permissão: Sem acesso para ler o arquivo '{caminho}'.")
        return []

    except Exception as err:
        # Curinga genérico capturando qualquer outro erro inesperado
        print(f"❌ Erro Inesperado ao processar arquivo: {type(err).__name__} -> {err}")
        return []

    else:
        # Executado APENAS se a cláusula 'try' rodar sem nenhuma exceção
        print("ℹ️ Cláusula 'else': Processamento do arquivo concluído com sucesso.")

    finally:
        # Executado SEMPRE, independentemente de ter havido erro ou não
        print("ℹ️ Cláusula 'finally': Limpeza de recursos finalizada.")


def dividir_valores(faturamento, total_vendas):
    """
    Calcula a média de faturamento por venda.
    Trata divisão por zero.
    """
    try:
        if total_vendas < 0:
            raise ValueError("O número de vendas não pode ser negativo.")
        ticket_medio = faturamento / total_vendas
        return ticket_medio
    except ZeroDivisionError:
        print("⚠️ Alerta: Total de vendas é zero. Ticket médio indefinido (retornando 0.0).")
        return 0.0


if __name__ == "__main__":
    # Teste 1: Conversão tratada de strings
    print("1. Teste de Conversão Numérica:")
    print(" '15.50' ->", converter_valor_seguro("15.50"))
    print(" 'R$ 29,90' ->", converter_valor_seguro("R$ 29,90"))
    print(" 'texto_invalido' ->", converter_valor_seguro("texto_invalido"))

    # Teste 2: Tentar ler arquivo que não existe
    ler_arquivo_com_tratamento("arquivo_que_nao_existe.csv")

    # Teste 3: Divisão por zero
    print("\n2. Teste de Divisão:")
    print("Ticket Médio (R$ 1000 / 10 vendas):", dividir_valores(1000.0, 10))
    print("Ticket Médio (R$ 1000 / 0 vendas):", dividir_valores(1000.0, 0))
