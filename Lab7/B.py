import sys
from heapq import heappop, heappush


# Принимает: функцию readline, которая читает одну строку входа.
# Возвращает: None, печатает расстояния для одного графа.
def solve_graph(readline):
    # для каждой вершины храним её соседей с весами рёбер, ребро записываем в обе стороны
    # чтобы сэкономить память, вес и номер соседа упаковываем в одно число
    # номер занимает младшие 16 бит, вес записываем в старшие
    n, m = map(int, readline().split())
    graph = [[] for _ in range(n)]
    for _ in range(m):
        u, v, weight = map(int, readline().split())
        graph[u].append((weight << 16) | v)
        graph[v].append((weight << 16) | u)

    # у старта ставим расстояние 0, остальным большое число из условия
    # в кучу кладём пары из расстояния и номера вершины, так можно быстро достать ближайшую
    start = int(readline())
    unreachable = 2009000999
    distances = [unreachable] * n
    distances[start] = 0
    queue = [(0, start)]
    # heappop достаёт запись с самым маленьким расстоянием
    # если после добавления этой записи уже нашли путь короче, просто пропускаем её
    while queue:
        distance, vertex = heappop(queue)
        if distance != distances[vertex]:
            continue
        # через маску 0xFFFF достаём номер соседа, а сдвигом на 16 бит получаем вес ребра
        # если путь через текущую вершину короче, обновляем расстояние и кладём новую пару в кучу
        for edge in graph[vertex]:
            neighbor = edge & 0xFFFF
            candidate = distance + (edge >> 16)
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heappush(queue, (candidate, neighbor))
    # выводим расстояния до всех вершин по порядку
    # у тех до которых не дошли остаётся 2009000999
    print(" ".join(map(str, distances)))


# Принимает: аргументов нет, читает число наборов, рёбра и старт для каждого набора из ввода.
# Возвращает: None, печатает расстояния от старта до всех вершин.
def main():
    # считываем сколько графов нам дали
    # для каждого отдельно запускаем solve_graph
    readline = sys.stdin.buffer.readline
    for _ in range(int(readline())):
        solve_graph(readline)


if __name__ == "__main__":
    main()
