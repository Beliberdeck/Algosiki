import sys
from heapq import heappop, heappush


def solve_graph(readline):
    n, m = map(int, readline().split())
    # Список смежности экономит память на разреженном графе.
    graph = [[] for _ in range(n)]
    for _ in range(m):
        u, v, weight = map(int, readline().split())
        # сдвигаем вес в старшие биты и складываем вес и соседа в одно число
        graph[u].append((weight << 16) | v)
        # Неориентированное ребро храним в обоих направлениях.
        graph[v].append((weight << 16) | u)

    start = int(readline())
    # Специальное число из условия для недостижимых вершин.
    unreachable = 2009000999
    distances = [unreachable] * n
    # Начальная вершина получает расстояние 0.
    distances[start] = 0
    # из heapq достаём вершину с самым маленьким расстоянием в куче
    queue = [(0, start)]
    while queue:
        # Куча возвращает пару с минимальным расстоянием без перебора всех вершин.
        distance, vertex = heappop(queue)
        # если уже нашли путь короче, пропускаем старую запись
        if distance != distances[vertex]:
            continue
        # Младшие 16 бит хранят номер вершины (n <= 60000).
        for edge in graph[vertex]:
            # Маска 0xFFFF оставляет младшие 16 бит, то есть номер соседа.
            neighbor = edge & 0xFFFF
            # сдвигаем вправо на 16 бит и получаем вес ребра
            candidate = distance + (edge >> 16)
            # Релаксация: проверяем, стал ли путь до соседа короче.
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                # Добавляем улучшенное расстояние в кучу; старые записи отсеются при извлечении.
                heappush(queue, (candidate, neighbor))
    print(" ".join(map(str, distances)))


def main():
    readline = sys.stdin.buffer.readline
    # Независимо обрабатываем каждый граф из входных данных.
    for _ in range(int(readline())):
        solve_graph(readline)


if __name__ == "__main__":
    main()
