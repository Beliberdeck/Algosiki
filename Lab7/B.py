import sys
from heapq import heappop, heappush


def solve_graph(readline):
    # --- Построение списка смежности ---
    # Считываем число вершин и рёбер; неориентированное ребро записываем в обе стороны.
    # Для экономии памяти объединяем вес и номер соседа в одно число.
    # Младшие 16 бит содержат номер соседа, старшие — вес ребра.
    n, m = map(int, readline().split())
    graph = [[] for _ in range(n)]
    for _ in range(m):
        u, v, weight = map(int, readline().split())
        graph[u].append((weight << 16) | v)
        graph[v].append((weight << 16) | u)

    # --- Подготовка Дейкстры с кучей ---
    # Задаём старт и начальные расстояния: 0 до старта и специальное большое число до остальных.
    # Куча хранит пары (расстояние, вершина) и позволяет быстро извлекать ближайшую вершину.
    start = int(readline())
    unreachable = 2009000999
    distances = [unreachable] * n
    distances[start] = 0
    queue = [(0, start)]
    # --- Извлечение ближайшей вершины ---
    # heappop извлекает запись с минимальным расстоянием.
    # Если запись устарела и уже найден более короткий путь, пропускаем её.
    while queue:
        distance, vertex = heappop(queue)
        if distance != distances[vertex]:
            continue
        # --- Релаксация соседей ---
        # Маска 0xFFFF извлекает номер соседа, сдвиг вправо на 16 бит — вес ребра.
        # При улучшении расстояния обновляем distances и добавляем новую пару в кучу.
        for edge in graph[vertex]:
            neighbor = edge & 0xFFFF
            candidate = distance + (edge >> 16)
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heappush(queue, (candidate, neighbor))
    # --- Вывод результата ---
    # Выводим расстояния до всех вершин по порядку.
    # Для недостижимых вершин сохраняется число 2009000999, заданное условием.
    print(" ".join(map(str, distances)))


def main():
    # --- Обработка нескольких графов ---
    # Считываем количество наборов входных данных.
    # Каждый граф решаем независимо.
    readline = sys.stdin.buffer.readline
    for _ in range(int(readline())):
        solve_graph(readline)


if __name__ == "__main__":
    main()
