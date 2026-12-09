import sys


def main():
    # --- Ввод графа ---
    # Считываем количество вершин, старт, финиш и матрицу весов.
    # Номера вершин переводим в индексы с нуля; -1 означает отсутствие ребра.
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    graph = [[next(data) for _ in range(n)] for _ in range(n)]
    # --- Подготовка алгоритма Дейкстры ---
    # Все расстояния сначала неизвестны (бесконечность), кроме расстояния до старта, равного 0.
    # visited отмечает вершины, для которых минимальное расстояние уже установлено.
    infinity = float('inf')
    distances = [infinity] * n
    distances[start] = 0
    visited = [False] * n

    # --- Выбор ближайшей вершины ---
    # На каждой итерации ищем непосещённую вершину с минимальным расстоянием.
    # Если она недостижима или совпадает с финишем, завершаем поиск.
    for _ in range(n):
        vertex = min(
            (v for v in range(n) if not visited[v]),
            key=distances.__getitem__,
        )
        if distances[vertex] == infinity or vertex == finish:
            break
        visited[vertex] = True
        # --- Релаксация рёбер ---
        # Пропускаем отсутствующие рёбра, затем вычисляем длину пути до соседа через текущую вершину.
        # Если этот путь короче известного, записываем новое расстояние.
        for neighbor, weight in enumerate(graph[vertex]):
            if weight < 0:
                continue
            candidate = distances[vertex] + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate

    # --- Вывод ответа ---
    # Выводим найденное расстояние до финиша.
    # Если оно осталось бесконечным, пути не существует — выводим -1.
    print(-1 if distances[finish] == infinity else distances[finish])


if __name__ == "__main__":
    main()
