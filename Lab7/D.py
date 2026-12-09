import sys
from heapq import heappop, heappush


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(data)
    # Цена топлива зависит от города отправления.
    prices = [next(data) for _ in range(n)]
    graph = [[] for _ in range(n)]
    for _ in range(next(data)):
        u, v = next(data) - 1, next(data) - 1
        # Дороги двусторонние, хотя стоимость проезда может различаться.
        graph[u].append(v)
        graph[v].append(u)

    infinity = float('inf')
    distances = [infinity] * n
    # Начинаем в первом городе, пока деньги на проезд не потрачены.
    distances[0] = 0
    queue = [(0, 0)]
    # достаём из кучи город с самой дешёвой записью
    while queue:
        # Выбираем город с минимальной накопленной стоимостью.
        cost, city = heappop(queue)
        # если уже знаем, как доехать дешевле, пропускаем запись
        # Пропускаем устаревшие записи, если нашёлся более дешёвый маршрут.
        if cost != distances[city]:
            continue
        # Когда извлекаем конечный город, его минимальная стоимость уже определена.
        if city == n - 1:
            print(cost)
            return
        # для всех соседей цена выезда одна и та же, берём её из prices[city]
        # Для поездки в любого соседа покупаем один бак в текущем городе.
        candidate = cost + prices[city]
        for neighbor in graph[city]:
            # Сохраняем более дешёвый способ добраться до соседнего города.
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heappush(queue, (candidate, neighbor))
    print(-1)


if __name__ == "__main__":
    main()
