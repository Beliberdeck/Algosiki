import sys
from heapq import heappop, heappush


# Принимает: аргументов нет, читает цены топлива и список дорог из ввода.
# Возвращает: None, печатает минимальную стоимость поездки или -1.
def main():
    # считываем сколько городов, цены бензина и дороги между городами
    # дороги двусторонние, но цена проезда зависит от того из какого города выезжаем
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(data)
    prices = [next(data) for _ in range(n)]
    graph = [[] for _ in range(n)]
    road_count = next(data)
    for _ in range(road_count):
        u = next(data) - 1
        v = next(data) - 1
        graph[u].append(v)
        graph[v].append(u)

    # в distances записываем минимальную известную стоимость поездки до каждого города
    # в начале мы в первом городе и ещё ничего не потратили
    # в куче храним пары из стоимости и номера города
    infinity = float('inf')
    distances = [infinity] * n
    distances[0] = 0
    queue = [(0, 0)]
    # достаём из кучи город до которого дешевле всего добраться и пропускаем старые записи
    # если достали последний город, значит нашли самую дешёвую поездку
    while queue:
        cost, city = heappop(queue)
        if cost != distances[city]:
            continue
        if city == n - 1:
            print(cost)
            return
        # чтобы доехать до любого соседа, покупаем один бак по цене текущего города
        # если получилась стоимость меньше прежней, обновляем её и добавляем город в кучу
        candidate = cost + prices[city]
        for neighbor in graph[city]:
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heappush(queue, (candidate, neighbor))
    # если куча закончилась, а до последнего города так и не добрались, значит пути нет
    # в таком случае выводим -1
    print(-1)


if __name__ == "__main__":
    main()
