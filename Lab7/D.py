import sys
from heapq import heappop, heappush


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(data)
    prices = [next(data) for _ in range(n)]
    graph = [[] for _ in range(n)]
    for _ in range(next(data)):
        u, v = next(data) - 1, next(data) - 1
        graph[u].append(v)
        graph[v].append(u)

    infinity = float('inf')
    distances = [infinity] * n
    distances[0] = 0
    queue = [(0, 0)]
    # Куча выбирает следующую запись с минимальной стоимостью.
    while queue:
        cost, city = heappop(queue)
        # Запись устарела, если найден более дешёвый путь в город.
        if cost != distances[city]:
            continue
        if city == n - 1:
            print(cost)
            return
        # Переезд к любому соседу оплачивается по цене выезда из city.
        candidate = cost + prices[city]
        for neighbor in graph[city]:
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heappush(queue, (candidate, neighbor))
    print(-1)


if __name__ == "__main__":
    main()
