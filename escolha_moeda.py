import sys
from typing import List, Dict

# Usamos float('inf') para representar um valor impossível de se alcançar.
# Isso é matematicamente mais limpo do que -1 para cálculos de 'min()'.
# As funções principais farão a conversão de 'inf' para -1 na saída.

def qtdeMoedas(M: int, moedas: List[int]) -> int:
    """
    Calcula a quantidade de moedas usando uma estratégia gulosa (Greedy).

    ATENÇÃO: Esta abordagem é INEFICIENTE e NÃO GARANTE a solução ótima
    para o problema geral de troca de moedas. Ela só funciona para
    conjuntos "canônicos" de moedas (como [1, 5, 10, 25]).

    O que a função faz:
    Tenta formar o montante M usando a maior moeda possível a cada passo.

    Parâmetros:
    - M (int): O montante alvo (inteiro positivo).
    - moedas (List[int]): Lista dos valores das moedas disponíveis.

    Valor de Retorno:
    - int: A quantidade de moedas calculada pela estratégia gulosa.
    - Retorna -1 se a estratégia gulosa não conseguir formar o montante exato.

    Complexidade (n = número de moedas):
    - O(n log n): Dominado pela ordenação das moedas.
    - Ω(n log n): A ordenação é o passo principal.
    - Θ(n log n): Complexidade média e de pior caso.
    """
    moedas.sort(reverse=True)  # Ordena da maior para a menor
    qtde_total = 0
    montante_restante = M

    for moeda in moedas:
        if montante_restante >= moeda:
            qtde_desta_moeda = montante_restante // moeda
            qtde_total += qtde_desta_moeda
            montante_restante %= moeda

    # Se sobrar algum resíduo, a estratégia gulosa falhou em formar o valor
    if montante_restante == 0:
        return qtde_total
    else:
        return -1


def qtdeMoedasRec(M: int, moedas: List[int]) -> int:
    """
    Calcula a menor quantidade de moedas usando recursão pura (força bruta).

    O que a função faz:
    Explora todas as combinações possíveis de moedas recursivamente
    para encontrar o mínimo.

    Parâmetros:
    - M (int): O montante alvo (inteiro positivo).
    - moedas (List[int]): Lista dos valores das moedas disponíveis.

    Valor de Retorno:
    - int: A menor quantidade de moedas.
    - Retorna -1 se for impossível formar o montante.

    Complexidade (n = número de moedas, M = montante):
    - O(n^M): Pior caso exponencial. A árvore de recursão pode ter
               profundidade M e fator de ramificação n.
    - Ω(1): Melhor caso (ex: M=0).
    - Θ(n^M): Complexidade de pior caso.
    """
    # Caso base: Montante é 0, 0 moedas necessárias.
    if M == 0:
        return 0

    # Caso base: Montante negativo, impossível.
    if M < 0:
        return float('inf')

    min_moedas = float('inf')

    # Tenta subtrair cada moeda do montante M
    for moeda in moedas:
        # Chamada recursiva para o subproblema (M - moeda)
        resultado = qtdeMoedasRec(M - moeda, moedas)

        # Se o resultado for válido (não 'inf'),
        # considera esta solução (1 moeda + resultado do subproblema)
        if resultado != float('inf'):
            min_moedas = min(min_moedas, 1 + resultado)

    # Converte 'inf' para -1 na saída final
    return min_moedas if min_moedas != float('inf') else -1


def qtdeMoedasRecMemo(M: int, moedas: List[int]) -> int:
    """
    Calcula a menor quantidade de moedas usando recursão com memoização (Top-Down).

    O que a função faz:
    Otimiza a abordagem recursiva pura armazenando os resultados
    de subproblemas já resolvidos em um cache (memo).

    Parâmetros:
    - M (int): O montante alvo (inteiro positivo).
    - moedas (List[int]): Lista dos valores das moedas disponíveis.

    Valor de Retorno:
    - int: A menor quantidade de moedas.
    - Retorna -1 se for impossível formar o montante.

    Complexidade (n = número de moedas, M = montante):
    - O(M * n): Cada subproblema de 0 a M é resolvido apenas uma vez.
                Para cada subproblema, iteramos pelas 'n' moedas.
    - Ω(M * n): Precisamos preencher o cache.
    - Θ(M * n): Complexidade média e de pior caso.
    """
    memo = {} # Dicionário usado como cache

    def _qtdeMoedasRecMemo(M_atual: int) -> float:
        """Função auxiliar interna para gerenciar o cache."""
        
        # Caso base: Montante é 0, 0 moedas necessárias.
        if M_atual == 0:
            return 0

        # Caso base: Montante negativo, impossível.
        if M_atual < 0:
            return float('inf')

        # Verifica se o resultado já está no cache
        if M_atual in memo:
            return memo[M_atual]

        min_moedas = float('inf')

        # Tenta subtrair cada moeda do montante M_atual
        for moeda in moedas:
            resultado = _qtdeMoedasRecMemo(M_atual - moeda)

            if resultado != float('inf'):
                min_moedas = min(min_moedas, 1 + resultado)

        # Armazena o resultado no cache antes de retornar
        memo[M_atual] = min_moedas
        return min_moedas

    # Chama a função auxiliar
    resultado_final = _qtdeMoedasRecMemo(M)
    
    # Converte 'inf' para -1 na saída final
    return resultado_final if resultado_final != float('inf') else -1


def qtdeMoedasPD(M: int, moedas: List[int]) -> int:
    """
    Calcula a menor quantidade de moedas usando Programação Dinâmica (Bottom-Up).

    O que a função faz:
    Constrói uma tabela (array) `dp` de baixo para cima, onde `dp[i]`
    armazena a quantidade mínima de moedas para formar o montante `i`.

    Parâmetros:
    - M (int): O montante alvo (inteiro positivo).
    - moedas (List[int]): Lista dos valores das moedas disponíveis.

    Valor de Retorno:
    - int: A menor quantidade de moedas.
    - Retorna -1 se for impossível formar o montante.

    Complexidade (n = número de moedas, M = montante):
    - O(M * n): Dois loops aninhados (loop externo de 1 a M,
                loop interno de tamanho n).
    - Ω(M * n): Precisamos preencher a tabela inteira.
    - Θ(M * n): Complexidade média e de pior caso.
    """
    # Cria a tabela de DP. dp[i] = min moedas para o montante i.
    # Inicializa com 'inf' (impossível) e dp[0] = 0 (0 moedas para montante 0).
    dp = [float('inf')] * (M + 1)
    dp[0] = 0

    # Itera por todos os montantes de 1 até M
    for i in range(1, M + 1):
        # Para cada montante 'i', tenta usar cada moeda
        for moeda in moedas:
            # Se a moeda for menor ou igual ao montante atual
            if i - moeda >= 0:
                # A solução para 'i' pode ser 1 (moeda atual) +
                # a solução já calculada para (i - moeda).
                dp[i] = min(dp[i], 1 + dp[i - moeda])

    # O resultado final está em dp[M]
    resultado_final = dp[M]
    
    # Converte 'inf' para -1 na saída final
    return resultado_final if resultado_final != float('inf') else -1


# CHAMADAS EXEMPLO DE TESTE
print("--- Teste do Desafio das Moedas ---")

M_teste = 6
moedas_teste = [1, 3, 4]

print(f"Montante: {M_teste}, Moedas: {moedas_teste}\n")

# 1. Teste Guloso (Deve falhar: 4 + 1 + 1 = 3 moedas)
resultado_guloso = qtdeMoedas(M_teste, moedas_teste)
print(f"1. Gulosa (Iterativa):   {resultado_guloso} moedas")

# 2. Teste Recursivo Puro (Lento, mas correto: 3 + 3 = 2 moedas)
# resultado_rec = qtdeMoedasRec(M_teste, moedas_teste)
# print(f"2. Recursiva Pura:       {resultado_rec} moedas")
# NOTA: Descomente para testar, mas pode ser lento para M grande.

# 3. Teste Recursivo com Memoização (Top-Down)
resultado_memo = qtdeMoedasRecMemo(M_teste, moedas_teste)
print(f"3. Memoização (Top-Down):  {resultado_memo} moedas (Ótimo)")

# 4. Teste Programação Dinâmica (Bottom-Up)
resultado_pd = qtdeMoedasPD(M_teste, moedas_teste)
print(f"4. PD (Bottom-Up):       {resultado_pd} moedas (Ótimo)")

print("\n--- Teste de Impossibilidade ---")
M_impossivel = 7
moedas_impossiveis = [3, 5]
print(f"Montante: {M_impossivel}, Moedas: {moedas_impossiveis}\n")
print(f"PD (Bottom-Up):       {qtdeMoedasPD(M_impossivel, moedas_impossiveis)} moedas")