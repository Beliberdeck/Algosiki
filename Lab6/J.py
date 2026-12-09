import sys

def main():
    numbers = sys.stdin.buffer.read().split()
    n = int(numbers[0])
    m = int(numbers[1])

    # Выделяем пары вершин, описывающие рёбра.
    edges_part = numbers[2:2 + 2 * m]
    permutation = numbers[2 + 2 * m:2 + 2 * m + n]

    # position подсказывает, где вершина стоит в данном порядке
    # position[v] — позиция вершины v в предложенной перестановке.
    position = [0] * (n + 1)
    # Записываем позиции всех вершин для сравнения за O(1).
    for index, vertex in enumerate(permutation):
        position[int(vertex)] = index

    for i in range(m):
        from_vertex = int(edges_part[2 * i])
        to_vertex = int(edges_part[2 * i + 1])
        # начало каждой дуги должно стоять раньше её конца
        # Начало каждого ребра должно стоять раньше его конца.
        if position[from_vertex] >= position[to_vertex]:
            print("NO")
            return

    # Если ни одно ребро не нарушило порядок, сортировка корректна.
    print("YES")

main()