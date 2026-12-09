import sys


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    # Матрица хранит веса направленных рёбер, -1 означает отсутствие ребра.
    graph = [[next(data) for _ in range(n)] for _ in range(n)]
    infinity = float('inf')
    # Сначала все расстояния неизвестны и считаются бесконечными.
    distances = [infinity] * n
    # Путь от начальной вершины до неё самой имеет нулевой вес.
    distances[start] = 0
    # в visited отмечаем тех, до кого уже нашли кратчайший путь
    # Отмечаем вершины с уже установленным кратчайшим расстоянием.
    visited = [False] * n

    for _ in range(n):
        # берём ближайшую вершину из тех, что ещё не разобрали
        # Выбираем необработанную вершину с минимальным известным расстоянием.
        vertex = min(
            (v for v in range(n) if not visited[v]),
            key=distances.__getitem__,
        )
        # Завершаем поиск, если достижимых вершин не осталось или достигли финиша.
        if distances[vertex] == infinity or vertex == finish:
            break
        visited[vertex] = True
        for neighbor, weight in enumerate(graph[vertex]):
            # Пропускаем отсутствующие рёбра; нулевой вес разрешён.
            if weight < 0:
                continue
            # проверяем, не выйдет ли короче дойти до соседа через vertex
            # Релаксация: вычисляем длину маршрута через текущую вершину.
            candidate = distances[vertex] + weight
            # Обновляем расстояние, только если новый путь короче известного.
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate

    print(-1 if distances[finish] == infinity else distances[finish])


if __name__ == "__main__":
    main()
