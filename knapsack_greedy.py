"""
Implementação em Otimização Combinatória
Problema: Mochila 0/1 (0/1 Knapsack Problem)
Estratégia algorítmica: Heurística Gulosa (Greedy Heuristic)

Autor: Juliana Holanda
Disciplina: Tópicos Especiais em Computação - IFPI Campus Picos
"""

# ---------------------------------------------------------------------------
# DESCRIÇÃO DO PROBLEMA
# ---------------------------------------------------------------------------
# O Problema da Mochila 0/1 consiste em selecionar um subconjunto de itens,
# cada um com um peso (weight) e um valor (value), de forma a MAXIMIZAR o
# valor total transportado sem ULTRAPASSAR a capacidade máxima da mochila.
# Cada item só pode ser escolhido inteiramente (1) ou não escolhido (0),
# não sendo permitido fracionar itens.
#
# Função objetivo:      maximizar  soma(valor_i * x_i)
# Restrição:             soma(peso_i * x_i) <= capacidade
# Variáveis de decisão:  x_i pertence a {0, 1} para cada item i
#
# O método exato (programação dinâmica ou branch and bound) garante a
# solução ótima, mas tem custo computacional maior. Aqui aplicamos uma
# HEURÍSTICA GULOSA: ordenamos os itens pela razão valor/peso (o quanto
# de valor cada unidade de peso "traz") e vamos inserindo os itens na
# mochila, do mais "eficiente" para o menos eficiente, enquanto houver
# capacidade disponível. Essa estratégia é rápida (O(n log n), dominada
# pela ordenação) mas não garante a solução ótima em todos os casos.
# ---------------------------------------------------------------------------


def knapsack_greedy(items, capacity):
    """
    Resolve o problema da mochila 0/1 usando uma heurística gulosa.

    Parâmetros:
        items (list of tuples): cada item é (nome, peso, valor)
        capacity (int/float): capacidade máxima da mochila

    Retorna:
        selected (list): itens escolhidos
        total_value (float): valor total obtido
        total_weight (float): peso total utilizado
    """
    # Passo 1: calcular a razão valor/peso de cada item
    # (quanto maior a razão, mais "vantajoso" o item é por unidade de peso)
    items_with_ratio = [
        (name, weight, value, value / weight) for name, weight, value in items
    ]

    # Passo 2: ordenar os itens em ordem decrescente de razão valor/peso
    items_sorted = sorted(items_with_ratio, key=lambda x: x[3], reverse=True)

    selected = []
    total_value = 0
    total_weight = 0

    # Passo 3: percorrer os itens ordenados, incluindo na mochila
    # enquanto ainda houver capacidade disponível (abordagem gulosa:
    # decisão local, sem reavaliar escolhas já feitas)
    for name, weight, value, ratio in items_sorted:
        if total_weight + weight <= capacity:
            selected.append((name, weight, value))
            total_weight += weight
            total_value += value

    return selected, total_value, total_weight


def main():
    # -----------------------------------------------------------------
    # EXEMPLO DO PROBLEMA
    # Cada item representa um objeto que se deseja levar em uma mochila,
    # com seu respectivo peso (kg) e valor (unidades monetárias).
    # -----------------------------------------------------------------
    items = [
        ("Notebook", 3, 2000),
        ("Câmera",   2, 1500),
        ("Livro",    1,  100),
        ("Fone",     1,  300),
        ("Tablet",   2,  900),
        ("Garrafa",  1,   50),
        ("Casaco",   2,  200),
    ]

    capacity = 6  # capacidade máxima da mochila (kg)

    selected, total_value, total_weight = knapsack_greedy(items, capacity)

    print("=== Problema da Mochila 0/1 - Heurística Gulosa ===\n")
    print(f"Capacidade da mochila: {capacity}\n")
    print("Itens escolhidos:")
    for name, weight, value in selected:
        print(f"  - {name}: peso={weight}, valor={value}")

    print(f"\nPeso total utilizado: {total_weight}")
    print(f"Valor total obtido:   {total_value}")


if __name__ == "__main__":
    main()
