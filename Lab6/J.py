import sys

# --- Ввод и выделение данных ---
# Считываем число вершин, рёбер, сами рёбра и предложенную перестановку.
# Перестановку будем проверять на соответствие направлению рёбер.
def main():
    numbers = sys.stdin.buffer.read().split()
    n = int(numbers[0])
    m = int(numbers[1])

    edges_part = numbers[2:2 + 2 * m]
    permutation = numbers[2 + 2 * m:2 + 2 * m + n]

    # --- Запоминание позиций ---
    # position[v] содержит индекс вершины v в предложенной перестановке.
    # Это позволяет проверить порядок пары вершин за постоянное время.
    position = [0] * (n + 1)
    for index, vertex in enumerate(permutation):
        position[int(vertex)] = index

    # --- Проверка топологического порядка ---
    # Для каждого направленного ребра его начало должно находиться раньше конца.
    # При первом нарушении выводим NO, если нарушений нет — YES.
    for i in range(m):
        from_vertex = int(edges_part[2 * i])
        to_vertex = int(edges_part[2 * i + 1])
        if position[from_vertex] >= position[to_vertex]:
            print("NO")
            return

    print("YES")

main()