import sys


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    graph = [[next(data) for _ in range(n)] for _ in range(n)]
    infinity = float('inf')
    distances = [infinity] * n
    distances[start] = 0
    # visited отмечает вершины, чьи расстояния уже зафиксированы.
    visited = [False] * n

    for _ in range(n):
        # Дейкстра выбирает ближайшую необработанную вершину.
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
            # Релаксация проверяет, сократится ли путь до соседа через vertex.
            candidate = distances[vertex] + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate

    print(-1 if distances[finish] == infinity else distances[finish])


if __name__ == "__main__":
    main()
