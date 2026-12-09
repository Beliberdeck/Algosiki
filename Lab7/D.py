import sys
from heapq import heappop, heappush


def main():
    # --- Ввод городов и дорог ---
    # Считываем число городов и цены бензина в каждом городе.
    # Дороги двусторонние, но стоимость выезда зависит от города отправления.
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(data)
    prices = [next(data) for _ in range(n)]
    graph = [[] for _ in range(n)]
    for _ in range(next(data)):
        u, v = next(data) - 1, next(data) - 1
        graph[u].append(v)
        graph[v].append(u)

    # --- Подготовка поиска ---
    # distances хранит минимальную известную стоимость поездки до каждого города.
    # Стартуем из первого города с нулевой стоимостью; остальные считаем недостижимыми.
    # В куче храним пары (стоимость, город).
    infinity = float('inf')
    distances = [infinity] * n
    distances[0] = 0
    queue = [(0, 0)]
    # --- Выбор самого дешёвого маршрута ---
    # Извлекаем из кучи город с минимальной стоимостью и пропускаем устаревшие записи.
    # Когда извлекаем последний город, найденная стоимость минимальна.
    while queue:
        cost, city = heappop(queue)
        if cost != distances[city]:
            continue
        if city == n - 1:
            print(cost)
            return
        # --- Переходы по дорогам ---
        # Для выезда в любой соседний город нужно купить один бак по цене текущего города.
        # Если суммарная стоимость меньше известной, обновляем расстояние и добавляем запись в кучу.
        candidate = cost + prices[city]
        for neighbor in graph[city]:
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heappush(queue, (candidate, neighbor))
    # --- Недостижимая цель ---
    # Если куча опустела, но до последнего города не добрались, маршрута нет.
    # Выводим -1.
    print(-1)


if __name__ == "__main__":
    main()
