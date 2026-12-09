import sys


def main():
    # --- Подготовка матрицы расстояний ---
    # Считываем количество зданий и дорог, создаём матрицу с бесконечными расстояниями.
    # Расстояние от здания до него самого равно 0.
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, m = next(data), next(data)
    infinity = float('inf')
    distances = [[infinity] * n for _ in range(n)]
    for i, row in enumerate(distances):
        row[i] = 0
    # --- Заполнение матрицы дорог ---
    # Дороги двусторонние, поэтому вес записываем в обе стороны.
    # Если между зданиями несколько дорог, оставляем самую короткую.
    for _ in range(m):
        u, v, length = next(data) - 1, next(data) - 1, next(data)
        if length < distances[u][v]:
            distances[u][v] = distances[v][u] = length

    # --- Алгоритм Флойда ---
    # Проверяем возможность сократить путь между каждой парой зданий через промежуточное k.
    # Обновляем матрицу, если сумма двух частей пути меньше прежнего расстояния.
    for k, via in enumerate(distances):
        for row in distances:
            to_k = row[k]
            for j, from_k in enumerate(via):
                candidate = to_k + from_k
                if candidate < row[j]:
                    row[j] = candidate

    # --- Выбор места для столовой ---
    # Для каждого здания определяем максимальное расстояние до остальных.
    # Выбираем здание с минимальным таким максимумом; при равенстве берём меньший номер.
    # При выводе возвращаемся к нумерации с единицы.
    best = min(range(n), key=lambda building: max(distances[building]))
    print(best + 1)


if __name__ == "__main__":
    main()
