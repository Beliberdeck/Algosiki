import sys
from collections import deque


# Принимает: аргументов нет, читает расписание автобусов, старт и финиш из ввода.
# Возвращает: None, печатает самое раннее время прибытия или -1.
def main():
    # считываем деревни, старт, финиш и расписание автобусов
    # для каждой деревни храним время выезда, куда едет автобус и когда приезжает
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    trips = [[] for _ in range(n)]
    trip_count = next(data)
    for _ in range(trip_count):
        village = next(data) - 1
        departure = next(data)
        destination = next(data) - 1
        arrival = next(data)
        trips[village].append((departure, destination, arrival))

    # сортируем автобусы по времени отправления
    # так можно брать подходящие рейсы с конца списка и не проверять все рейсы заново
    for routes in trips:
        routes.sort()

    # earliest хранит самое раннее время когда получилось добраться до каждой деревни
    # у стартовой деревни ставим 0, в остальных пока бесконечность
    infinity = float('inf')
    earliest = [infinity] * n
    earliest[start] = 0
    queue = deque([start])
    # достаём деревню из очереди и смотрим какие рейсы из неё доступны
    # если в деревню нашли способ попасть раньше, обработаем её снова чтобы проверить новые пересадки
    while queue:
        village = queue.popleft()
        routes = trips[village]
        # на автобус успеваем если он уходит не раньше чем мы приехали
        # проверенный рейс убираем из списка, потому что время его прибытия не меняется
        # если приехали раньше чем получалось до этого, обновляем время и добавляем деревню в очередь
        while routes and routes[-1][0] >= earliest[village]:
            _, destination, arrival = routes.pop()
            if arrival < earliest[destination]:
                earliest[destination] = arrival
                queue.append(destination)
    # выводим самое раннее время прибытия в конечную деревню
    # если до неё не получилось добраться, выводим -1
    print(-1 if earliest[finish] == infinity else earliest[finish])


if __name__ == "__main__":
    main()
