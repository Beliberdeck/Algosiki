import sys
from collections import deque


def main():
    # --- Ввод расписания ---
    # Считываем деревни, начальный и конечный пункты и все автобусные рейсы.
    # Для каждой деревни храним время отправления, пункт назначения и время прибытия каждого рейса.
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    trips = [[] for _ in range(n)]
    for _ in range(next(data)):
        village, departure, destination, arrival = (
            next(data) - 1, next(data), next(data) - 1, next(data)
        )
        trips[village].append((departure, destination, arrival))

    # --- Сортировка рейсов ---
    # Располагаем рейсы по возрастанию времени отправления.
    # Так можно извлекать доступные рейсы с конца списка, не перебирая каждый раз всё расписание.
    for routes in trips:
        routes.sort()

    # --- Начальные времена прибытия ---
    # earliest хранит самое раннее известное время прибытия в каждую деревню.
    # В стартовой деревне мы находимся с момента 0, остальные пока недостижимы.
    infinity = float('inf')
    earliest = [infinity] * n
    earliest[start] = 0
    queue = deque([start])
    # --- Обработка доступных деревень ---
    # Достаём из очереди деревню, для которой известно время прибытия.
    # Повторная обработка нужна, если в неё удалось попасть раньше и открылись новые пересадки.
    while queue:
        village = queue.popleft()
        routes = trips[village]
        # --- Проверка рейсов и пересадок ---
        # Уехать можно на автобусе, отправляющемся не раньше нашего прибытия.
        # Обработанный рейс удаляем: его время прибытия не меняется.
        # При улучшении времени прибытия добавляем деревню назначения в очередь.
        while routes and routes[-1][0] >= earliest[village]:
            _, destination, arrival = routes.pop()
            if arrival < earliest[destination]:
                earliest[destination] = arrival
                queue.append(destination)
    # --- Вывод ответа ---
    # Выводим самое раннее время прибытия в конечную деревню.
    # Если подходящих рейсов не существует, выводим -1.
    print(-1 if earliest[finish] == infinity else earliest[finish])


if __name__ == "__main__":
    main()
