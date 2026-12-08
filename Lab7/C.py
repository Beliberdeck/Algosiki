import sys


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    graph = [[next(data) for _ in range(n)] for _ in range(n)]
    infinity = float('inf')
    distances = [infinity] * n
    distances[start] = 0
    visited = [False] * n
    previous = [-1] * n

    for _ in range(n):
        # Дейкстра выбирает вершину с минимальным предварительным расстоянием.
        vertex = min(
            (v for v in range(n) if not visited[v]),
            key=distances.__getitem__,
        )
        if distances[vertex] == infinity or vertex == finish:
            break
        visited[vertex] = True
        for neighbor, weight in enumerate(graph[vertex]):
            if weight < 0:
                continue
            candidate = distances[vertex] + weight
            # При улучшении расстояния запоминаем, через какую вершину пришли.
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = vertex

    if distances[finish] == infinity:
        print(-1)
        return
    # Собираем путь от финиша к старту по цепочке previous.
    path = []
    vertex = finish
    while vertex != -1:
        path.append(vertex + 1)
        vertex = previous[vertex]
    print(*reversed(path))


if __name__ == "__main__":
    main()
