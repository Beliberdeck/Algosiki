import sys
from collections import deque


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    # Для каждой деревни храним список отправляющихся из неё рейсов.
    trips = [[] for _ in range(n)]
    for _ in range(next(data)):
        village, departure, destination, arrival = (
            next(data) - 1, next(data), next(data) - 1, next(data)
        )
        # Рейс: время отправления, пункт назначения и время прибытия.
        trips[village].append((departure, destination, arrival))

    # сортируем по времени выезда, чтобы брать доступные рейсы с конца
    for routes in trips:
        # Сортируем по времени отправления, чтобы брать доступные рейсы с конца списка.
        routes.sort()

    infinity = float('inf')
    # в earliest держим самое раннее найденное время приезда в село
    # earliest[v] — самое раннее известное время прибытия в деревню v.
    earliest = [infinity] * n
    # В начальной деревне пассажир находится с момента 0.
    earliest[start] = 0
    queue = deque([start])
    while queue:
        # Повторно обрабатываем деревню, если появилось более раннее время прибытия.
        village = queue.popleft()
        routes = trips[village]
        # Более раннее прибытие открывает доступ к новым рейсам.
        # Рейс доступен, если его отправление не раньше нашего прибытия.
        while routes and routes[-1][0] >= earliest[village]:
            # рейс после проверки убираем, время его прибытия всё равно то же
            # Удаляем уже рассмотренный рейс: его время прибытия фиксировано.
            _, destination, arrival = routes.pop()
            # Новый рейс полезен, только если позволяет прибыть раньше.
            if arrival < earliest[destination]:
                earliest[destination] = arrival
                # Раннее прибытие может открыть дополнительные пересадки.
                queue.append(destination)
    print(-1 if earliest[finish] == infinity else earliest[finish])


if __name__ == "__main__":
    main()
