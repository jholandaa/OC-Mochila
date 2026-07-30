# Implementação em Otimização Combinatória

## Identificação do aluno
 Juliana Holanda

---

## Introdução

Este trabalho foi desenvolvido para a disciplina **Tópicos Especiais em Computação**
(2026.1), do curso de Análise e Desenvolvimento de Sistemas do IFPI Campus Picos,
ministrada pelo Prof. João Paulo.

O objetivo é aplicar uma estratégia algorítmica da Otimização Combinatória à
resolução de uma categoria clássica de problema. Foi escolhido o **Problema da
Mochila 0/1 (0/1 Knapsack Problem)**, resolvido por meio de uma **heurística
gulosa (greedy)**.

O Problema da Mochila é um problema de otimização combinatória **NP-difícil**:
dado um conjunto de itens, cada um com peso e valor, e uma mochila com
capacidade limitada, deseja-se escolher o subconjunto de itens que maximize o
valor total transportado sem exceder a capacidade da mochila. Diferente da
variante fracionária, na versão 0/1 cada item deve ser levado por completo ou
não ser levado.

Como estratégia algorítmica, optou-se por uma **heurística** (não um método
exato). Heurísticas não garantem a solução ótima, mas encontram boas soluções
em tempo computacional reduzido — o que é especialmente vantajoso quando o
número de itens é grande, já que o método exato por programação dinâmica tem
complexidade pseudo-polinomial O(n·capacidade), e o método por força bruta é
exponencial O(2^n).

---

## Desenvolvimento

### Dados do problema
Cada item é representado por uma tupla `(nome, peso, valor)`. No exemplo
implementado:

| Item      | Peso | Valor |
|-----------|------|-------|
| Notebook  | 3    | 2000  |
| Câmera    | 2    | 1500  |
| Livro     | 1    | 100   |
| Fone      | 1    | 300   |
| Tablet    | 2    | 900   |
| Garrafa   | 1    | 50    |
| Casaco    | 2    | 200   |

Capacidade da mochila: **6** (unidades de peso).

### Função objetivo
Maximizar o valor total dos itens selecionados:

```
maximizar  Σ (valor_i * x_i)
```

### Variáveis de decisão
```
x_i ∈ {0, 1}   para cada item i
(1 = item incluído na mochila, 0 = item não incluído)
```

### Restrições
```
Σ (peso_i * x_i) <= capacidade
```

### Linguagem de programação e bibliotecas
- **Linguagem:** Python 3
- **Bibliotecas:** nenhuma biblioteca externa; apenas recursos nativos da
  linguagem (funções `sorted` e estruturas de dados básicas).

### Detalhes da implementação da estratégia
A heurística gulosa segue os passos:

1. Para cada item, calcula-se a razão **valor/peso**, que representa o quanto
   de valor cada unidade de peso daquele item agrega.
2. Os itens são ordenados de forma decrescente por essa razão.
3. Percorre-se a lista ordenada, adicionando um item à mochila sempre que
   ainda houver capacidade disponível para o seu peso.
4. O processo é guloso porque cada decisão (incluir ou não um item) é tomada
   localmente, com base apenas na razão valor/peso, sem reconsiderar escolhas
   já feitas — por isso não há garantia de otimalidade global.

**Complexidade:** O(n log n), dominada pela etapa de ordenação dos itens.

### Instruções de execução
1. Ter o Python 3 instalado.
2. Clonar o repositório:
   ```
   git clone <link-do-repositorio>
   ```
3. Executar o script:
   ```
   python3 knapsack_greedy.py
   ```
4. A saída no terminal mostrará os itens escolhidos, o peso total utilizado e
   o valor total obtido.

---

## Conclusão

A heurística gulosa se mostrou uma abordagem simples e rápida para o Problema
da Mochila 0/1, produzindo uma solução de boa qualidade no exemplo testado
(valor total de 3800, utilizando toda a capacidade disponível de 6). A
principal dificuldade encontrada foi compreender que a solução gulosa,
embora eficiente, não garante o ótimo global — em alguns conjuntos de itens,
a escolha baseada apenas na razão valor/peso pode deixar de fora uma
combinação de itens que produziria um valor total maior. Como trabalho
futuro, seria interessante comparar o resultado da heurística com o método
exato de programação dinâmica, a fim de medir o quão distante a solução
gulosa fica do valor ótimo (gap de otimalidade).

---

## Referências

- CORMEN, T. H. et al. *Introduction to Algorithms*. 3. ed. MIT Press, 2009.
- MARTELLO, S.; TOTH, P. *Knapsack Problems: Algorithms and Computer
  Implementations*. John Wiley & Sons, 1990.
- GOLDBARG, M. C.; LUNA, H. P. L. *Otimização Combinatória e Programação
  Linear: Modelos e Algoritmos*. Rio de Janeiro: Elsevier, 2005.
