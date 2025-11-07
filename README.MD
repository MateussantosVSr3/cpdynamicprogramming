# ✨💰 O Desafio das Moedas (Checkpoint)

Este repositório contém a implementação e análise de quatro algoritmos diferentes para resolver o "Problema da Troca de Moedas" (Coin Change Problem), um clássico problema de otimização.

---

### 👥 Integrantes do Grupo

* **RA:** [558436] - **Nome:** Mateus dos Santos da Silva
* **RA:** [556384] - **Nome:** André Giovane De Maria
* **RA:** [557132] - **Nome:** Nickolas Moreno Cardoso

---

## 1. Introdução e Contextualização do Problema

### O Problema da Troca de Moedas (Coin Change Problem)

O Problema da Troca de Moedas é um problema clássico da ciência da computação. O desafio é: dado um conjunto de denominações de moedas e um montante total, qual é a **menor quantidade de moedas** necessária para formar exatamente esse montante?

**Premissas:**
1.  **Montante (M):** Um valor inteiro positivo que queremos atingir.
2.  **Moedas:** Um vetor de valores inteiros positivos (ex: `[1, 3, 4]`).
3.  **Disponibilidade:** Podemos usar uma quantidade ilimitada de cada tipo de moeda.

**Objetivo:** Encontrar o número mínimo de moedas cuja soma seja igual a `M`. Se for impossível, devemos indicar isso (retornando -1).

### Natureza do Problema

Este é um **Problema de Otimização**. Não estamos apenas procurando *uma* solução (qualquer combinação de moedas), mas sim a **melhor** solução (a combinação com o *menor* número de moedas).

Problemas de otimização são candidatos ideais para técnicas como estratégias gulosas ou programação dinâmica. Como veremos, a estratégia gulosa falha, e a programação dinâmica se mostra a abordagem ideal.

---

## 2. Definição de Programação Dinâmica (PD)

A Programação Dinâmica (PD) é uma técnica de algorítmica para resolver problemas de otimização complexos, dividindo-os em subproblemas mais simples. Para que um problema possa ser resolvido com PD, ele deve possuir duas características fundamentais:

### 1. Subestrutura Ótima (Optimal Substructure)

Isso significa que a solução ótima para o problema principal pode ser construída a partir das soluções ótimas de seus subproblemas.

No nosso caso: A solução ótima para o montante `M` (vamos chamar de `minMoedas(M)`) depende da solução ótima de subproblemas menores. Se decidirmos usar uma moeda `c`, a solução será `1 + minMoedas(M - c)`. A solução ótima geral é o mínimo entre todas as moedas `c` disponíveis.

> `minMoedas(M) = 1 + min( minMoedas(M - c) )` para cada moeda `c` no vetor.

### 2. Subproblemas Sobrepostos (Overlapping Subproblems)

Isso significa que, ao resolver o problema de forma recursiva, os mesmos subproblemas são calculados várias e várias vezes.

Por exemplo, para calcular `minMoedas(5)` com moedas `[1, 3, 4]`:
* `minMoedas(5)` precisa de `minMoedas(4)`, `minMoedas(2)`, `minMoedas(1)`.
* Para calcular `minMoedas(4)`, ele também precisará de `minMoedas(3)`, `minMoedas(1)`, `minMoedas(0)`.
* Observe que `minMoedas(1)` é chamado por ambos.

A Programação Dinâmica (ou Memoização) armazena o resultado desses subproblemas sobrepostos em um cache ou tabela, evitando o reprocessamento e transformando uma solução exponencial em uma solução polinomial.

---

## 3. Análise Detalhada das Abordagens

### Função 1: Estratégia Gulosa (Iterativa) - `qtdeMoedas`

* **Conceito:** A abordagem gulosa (ou "gananciosa") é a mais intuitiva. A lógica é: "para chegar mais rápido ao objetivo, pegue sempre o maior 'passo' possível". O algoritmo ordena as moedas da maior para a menor e, a cada etapa, pega o maior número possível da maior moeda que ainda "cabe" no montante restante.

* **Análise Crítica:** Esta abordagem **não garante** a solução ótima para qualquer conjunto de moedas. Ela só funciona em sistemas "canônicos" (como o sistema de moedas do Dólar ou Real). Em sistemas não-canônicos, ela falha.

* **Demonstração (Fracasso):**
    * **Teste:** `M = 6`, `moedas = [1, 3, 4]`
    * **Solução Gulosa:**
        1.  Pega a maior moeda: `4`. (1 moeda usada)
        2.  Montante restante: `6 - 4 = 2`.
        3.  A moeda `3` não cabe.
        4.  Pega a moeda `1`. (2 moedas usadas)
        5.  Montante restante: `2 - 1 = 1`.
        6.  Pega a moeda `1`. (3 moedas usadas)
        7.  Montante restante: `0`.
        * **Resultado Guloso: 3 moedas** (`4 + 1 + 1`)
    * **Solução Ótima:**
        1.  Pega a moeda `3`.
        2.  Pega a moeda `3`.
        * **Resultado Ótimo: 2 moedas** (`3 + 3`)
    * **Conclusão:** A estratégia gulosa falhou em encontrar a solução ótima.

* **Complexidade:** $O(n \log n)$ (dominado pela ordenação das `n` moedas).

### Função 2: Recursiva Pura (Ingênua) - `qtdeMoedasRec`

* **Conceito:** Esta é a tradução direta da definição de subestrutura ótima em código. A função explora todas as possibilidades: para um montante `M`, ela se chama recursivamente para `M - moeda` para cada moeda no vetor. Ela retorna o mínimo desses resultados, somado a 1 (pela moeda que acabou de ser usada).

* **Análise de Desempenho:**
    * **Árvore de Recursão:** Para `M = 4`, `moedas = [1, 2]`:
        ```
              Rec(4)
             /      \
          Rec(3)     Rec(2)
         /      \    /     \
      Rec(2)  Rec(1) Rec(1) Rec(0)
      /    \
    ...    ...
        ```
    * **Reprocessamento:** Observe como `Rec(2)` e `Rec(1)` são chamados múltiplas vezes em ramos diferentes da árvore. Cada uma dessas chamadas recalcula o mesmo valor do zero, levando a um "efeito cascata" de reprocessamento.
    * **Complexidade:** Esta abordagem tem uma complexidade de tempo **exponencial**, $O(n^M)$. Ela é computacionalmente inviável para valores de `M` relativamente pequenos.

### Função 3: Recursiva com Memoização (Top-Down) - `qtdeMoedasRecMemo`

* **Conceito:** A Memoização é uma técnica de otimização que armazena os resultados de chamadas de função caras (subproblemas) e os retorna diretamente do cache quando a mesma entrada ocorre novamente. Usamos um dicionário (ou array) `memo` para guardar os resultados de `minMoedas(i)` assim que são calculados.

* **Ligação com a PD:** A Memoização é uma forma de Programação Dinâmica "Top-Down" (de cima para baixo). Ela começa com o problema original (`M`) e quebra-o recursivamente, mas só calcula os subproblemas que são realmente necessários para a solução.

* **Melhoria na Eficiência:** A Memoização "poda" a árvore de recursão. Na segunda vez que `Rec(2)` (do exemplo anterior) é chamado, a função não executa: ela simplesmente retorna o valor `memo[2]` em $O(1)$. Isso elimina o reprocessamento e reduz a complexidade de exponencial para polinomial.

* **Complexidade:** $O(M \times n)$. Cada estado (de `0` a `M`) é calculado exatamente uma vez. Para calcular um estado, iteramos pelas `n` moedas.

### Função 4: Programação Dinâmica (Bottom-Up) - `qtdeMoedasPD`

* **Conceito:** Esta é a abordagem "Bottom-Up" (de baixo para cima) clássica da PD. Em vez de começar do topo (`M`) e descer, ela começa da base (`0`) e sobe.
    * Criamos uma tabela (vetor) `dp` de tamanho `M + 1`.
    * O índice `i` desta tabela representa um montante.
    * O valor `dp[i]` armazena a **solução ótima (o número mínimo de moedas) para o montante `i`**.

* **Fluxo do Algoritmo:**
    1.  Inicializamos `dp[0] = 0` (0 moedas para o montante 0) e o resto com `inf` (impossível).
    2.  Iteramos de `i = 1` até `M`.
    3.  Para cada `i`, tentamos "formar" esse montante `i` usando cada `moeda`.
    4.  A fórmula de transição é: `dp[i] = min(dp[i], 1 + dp[i - moeda])`.
    5.  Isso significa: "O mínimo de moedas para `i` é o menor valor entre o que já tenho ou (1 moeda + o mínimo que eu já calculei para o montante `i - moeda`)".
    6.  Ao final, `dp[M]` contém a resposta para o problema original.

* **Vantagem sobre Memoização:** A abordagem Bottom-Up é geralmente um pouco mais rápida na prática, pois evita a sobrecarga (overhead) de chamadas recursivas do sistema. Ela é puramente iterativa.

* **Complexidade:** $O(M \times n)$. (Dois loops aninhados).

---

## 4. Conclusão

### Resumo Comparativo

| Abordagem | Tipo | Garante Ótimo? | Complexidade de Tempo (O) |
| :--- | :--- | :---: | :--- |
| 1. Gulosa | Iterativa | **Não** | $O(n \log n)$ |
| 2. Recursiva Pura | Recursiva | Sim | $O(n^M)$ (Exponencial) |
| 3. Memoização | PD (Top-Down) | **Sim** | $O(M \times n)$ (Polinomial) |
| 4. PD Bottom-Up | Iterativa | **Sim** | $O(M \times n)$ (Polinomial) |

*(Onde `n = len(moedas)` e `M = montante`)*

### Escolha Ótima

O algoritmo mais eficiente e robusto para resolver o Problema da Troca de Moedas é a **Programação Dinâmica (Bottom-Up)**, seguida de perto pela **Memoização (Top-Down)**.

Ambas têm a mesma complexidade de tempo assintótica ($O(M \times n)$) e garantem a solução ótima. A versão Bottom-Up é frequentemente preferida por ser iterativa e não ter o risco de estourar a pilha de recursão em casos extremos (embora a Memoização seja, para alguns, mais fácil de traduzir da fórmula recursiva).

### Reflexão

Este desafio demonstra vividamente a importância da Programação Dinâmica. Ele nos mostra como:
1.  A solução "óbvia" (Gulosa) pode estar errada.
2.  A solução "força bruta" (Recursiva Pura) é computacionalmente inviável.
3.  Ao identificar os pilares da PD (Subestrutura Ótima e Subproblemas Sobrepostos), podemos usar Memoização (Top-Down) ou PD Tabular (Bottom-Up) para transformar um problema exponencial em um problema polinomial, encontrando a solução ótima de forma eficiente.