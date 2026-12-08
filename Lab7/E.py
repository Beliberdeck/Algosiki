import sys
from collections import deque


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    trips = [[] for _ in range(n)]
    for _ in range(next(data)):
        village, departure, destination, arrival = (
            next(data) - 1, next(data), next(data) - 1, next(data)
        )
        trips[village].append((departure, destination, arrival))

    for routes in trips:
        routes.sort()

    infinity = float('inf')
    earliest = [infinity] * n
    earliest[start] = 0
    queue = deque([start])
    while queue:
        village = queue.popleft()
        routes = trips[village]
        # Более раннее прибытие открывает доступ к новым рейсам.
        while routes and routes[-1][0] >= earliest[village]:
            _, destination, arrival = routes.pop()
            if arrival < earliest[destination]:
                earliest[destination] = arrival
                queue.append(destination)
    print(-1 if earliest[finish] == infinity else earliest[finish])


if __name__ == "__main__":
    main()
