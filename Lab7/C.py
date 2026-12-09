import sys


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    # Матрица весов: строка — начало ребра, столбец — конец.
    graph = [[next(data) for _ in range(n)] for _ in range(n)]
    infinity = float('inf')
    # Расстояния неизвестны, кроме расстояния до начальной вершины.
    distances = [infinity] * n
    distances[start] = 0
    visited = [False] * n
    # previous хранит вершину, через которую получен лучший путь.
    previous = [-1] * n

    for _ in range(n):
        # берём вершину с самым коротким путём из тех, что ещё не разобрали
        # Выбираем ближайшую ещё не обработанную вершину.
        vertex = min(
            (v for v in range(n) if not visited[v]),
            key=distances.__getitem__,
        )
        if distances[vertex] == infinity or vertex == finish:
            break
        visited[vertex] = True
        for neighbor, weight in enumerate(graph[vertex]):
            # -1 обозначает отсутствие ребра, а не отрицательную длину.
            if weight < 0:
                continue
            # Сравниваем прежнее расстояние с длиной пути через текущую вершину.
            candidate = distances[vertex] + weight
            # нашли путь покороче — запоминаем, откуда пришли
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                # При улучшении пути заменяем и предшественника соседа.
                previous[neighbor] = vertex

    # Если расстояние осталось бесконечным, маршрута нет.
    if distances[finish] == infinity:
        print(-1)
        return
    # от финиша идём назад по previous до старта
    path = []
    vertex = finish
    # От конечной вершины идём назад по массиву предшественников.
    while vertex != -1:
        path.append(vertex + 1)
        vertex = previous[vertex]
    # Разворачиваем путь для вывода от начала к концу.
    print(*reversed(path))


if __name__ == "__main__":
    main()
