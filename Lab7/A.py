import sys


def main():
    # считываем количество вершин, старт, финиш и матрицу весов
    # вычитаем 1 из номеров чтобы получить индексы, -1 в матрице значит что ребра нет
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    graph = [[next(data) for _ in range(n)] for _ in range(n)]
    # в distances пока ставим бесконечность, а у старта 0
    # в visited отмечаем вершины для которых уже нашли кратчайший путь
    infinity = float('inf')
    distances = [infinity] * n
    distances[start] = 0
    visited = [False] * n

    # ищем вершину с самым маленьким расстоянием среди тех которые ещё не обработали
    # если дошли до финиша или дальше пути нет, заканчиваем поиск
    for _ in range(n):
        vertex = min(
            (v for v in range(n) if not visited[v]),
            key=distances.__getitem__,
        )
        if distances[vertex] == infinity or vertex == finish:
            break
        visited[vertex] = True
        # смотрим соседей и считаем сколько будет стоить путь до них через текущую вершину
        # если получилось меньше чем было в distances, записываем новое расстояние
        for neighbor, weight in enumerate(graph[vertex]):
            if weight < 0:
                continue
            candidate = distances[vertex] + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate

    # выводим найденное расстояние до финиша
    # если оно так и осталось бесконечностью, пути нет и выводим -1
    print(-1 if distances[finish] == infinity else distances[finish])


if __name__ == "__main__":
    main()
