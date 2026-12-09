import sys


def main():
    # --- Ввод графа ---
    # Считываем число вершин, старт, финиш и матрицу весов.
    # -1 обозначает отсутствие ребра; нумерацию переводим в индексы с нуля.
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    graph = [[next(data) for _ in range(n)] for _ in range(n)]
    # --- Подготовка Дейкстры ---
    # Начальное расстояние до старта равно 0, до остальных — бесконечности.
    # visited отмечает обработанные вершины, previous хранит предшественников на кратчайшем пути.
    infinity = float('inf')
    distances = [infinity] * n
    distances[start] = 0
    visited = [False] * n
    previous = [-1] * n

    # --- Поиск ближайшей вершины ---
    # Выбираем непосещённую вершину с минимальным расстоянием.
    # Если дошли до финиша или оставшиеся вершины недостижимы, останавливаемся.
    for _ in range(n):
        vertex = min(
            (v for v in range(n) if not visited[v]),
            key=distances.__getitem__,
        )
        if distances[vertex] == infinity or vertex == finish:
            break
        visited[vertex] = True
        # --- Обновление расстояний и предшественников ---
        # Проверяем все исходящие рёбра и вычисляем путь через текущую вершину.
        # При улучшении расстояния запоминаем также вершину, из которой пришли.
        for neighbor, weight in enumerate(graph[vertex]):
            if weight < 0:
                continue
            candidate = distances[vertex] + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = vertex

    # --- Проверка результата ---
    # Если расстояние до финиша осталось бесконечным, пути нет.
    # В таком случае выводим -1 и завершаем программу.
    if distances[finish] == infinity:
        print(-1)
        return
    # --- Восстановление маршрута ---
    # От финиша идём назад по массиву previous до начальной вершины.
    # Разворачиваем полученный список и выводим номера с единицы.
    path = []
    vertex = finish
    while vertex != -1:
        path.append(vertex + 1)
        vertex = previous[vertex]
    print(*reversed(path))


if __name__ == "__main__":
    main()
