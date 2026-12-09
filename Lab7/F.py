import sys


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    infinity = float('inf')
    # Заменяем отсутствие ребра бесконечностью, чтобы оно не стало коротким путём.
    distances = [
        [weight if weight >= 0 else infinity for weight in (next(data) for _ in range(n))]
        for _ in range(n)
    ]

    # во Флойде по очереди пробуем каждую вершину k как пересадку
    # Внешний цикл Флойда перебирает промежуточную вершину k.
    for k, via in enumerate(distances):
        # row — строка расстояний от очередной исходной вершины i.
        for row in distances:
            # Берём расстояние от i до промежуточной вершины k.
            to_k = row[k]
            # Проверяем все конечные вершины j; from_k — расстояние от k до j.
            for j, from_k in enumerate(via):
                # смотрим, не короче ли пройти через k
                # Длина обходного пути i → k → j равна сумме двух частей.
                candidate = to_k + from_k
                # Если обход короче прежнего пути, обновляем матрицу.
                if candidate < row[j]:
                    row[j] = candidate

    # После трёх циклов матрица содержит кратчайшие расстояния между всеми парами.
    answer = distances[start][finish]
    print(-1 if answer == infinity else answer)


if __name__ == "__main__":
    main()
