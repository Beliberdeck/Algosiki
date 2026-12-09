import sys


# Принимает: аргументов нет, читает матрицу весов, старт и финиш из ввода.
# Возвращает: None, печатает вершины кратчайшего пути или -1.
def main():
    # считываем количество вершин, старт, финиш и матрицу весов
    # вычитаем 1 из номеров чтобы получить индексы, -1 в матрице значит что ребра нет
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    graph = [[next(data) for _ in range(n)] for _ in range(n)]
    # у старта расстояние 0, у остальных бесконечность
    # visited нужен чтобы не обрабатывать вершины повторно, previous чтобы запомнить откуда пришли
    infinity = float('inf')
    distances = [infinity] * n
    distances[start] = 0
    visited = [False] * n
    previous = [-1] * n

    # из ещё не обработанных вершин выбираем ту до которой сейчас самое маленькое расстояние
    # если она финиш или дальше идти некуда, выходим из цикла
    for _ in range(n):
        vertex = -1
        best_distance = infinity
        for v in range(n):
            if not visited[v] and distances[v] < best_distance:
                vertex = v
                best_distance = distances[v]

        if vertex == -1 or vertex == finish:
            break
        visited[vertex] = True
        # проверяем можно ли добраться до соседа дешевле через текущую вершину
        # если да, меняем расстояние и в previous записываем откуда пришли
        for neighbor, weight in enumerate(graph[vertex]):
            if weight < 0:
                continue
            candidate = distances[vertex] + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = vertex

    # если расстояние до финиша осталось бесконечным, значит пути нет
    # выводим -1 и заканчиваем работу программы
    if distances[finish] == infinity:
        print(-1)
        return
    # идём от финиша назад по previous пока не дойдём до старта
    # переворачиваем список и выводим номера вершин с единицы
    path = []
    vertex = finish
    while vertex != -1:
        path.append(vertex + 1)
        vertex = previous[vertex]
    print(*reversed(path))


if __name__ == "__main__":
    main()
