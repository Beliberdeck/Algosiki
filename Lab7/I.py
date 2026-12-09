import sys


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, m = next(data), next(data)
    infinity = float('inf')
    # До построения графа прямых дорог между зданиями не известно.
    distances = [[infinity] * n for _ in range(n)]
    for i, row in enumerate(distances):
        # От здания до самого себя расстояние равно нулю.
        row[i] = 0
    for _ in range(m):
        u, v, length = next(data) - 1, next(data) - 1, next(data)
        # если дорог между двумя зданиями несколько, берём самую короткую
        # При нескольких дорогах между парой зданий сохраняем самую короткую.
        if length < distances[u][v]:
            # Дороги двусторонние, поэтому матрица симметрична.
            distances[u][v] = distances[v][u] = length

    # Флойд считает короткие пути между всеми парами зданий
    # Флойд: последовательно учитываем каждое здание как промежуточное.
    for k, via in enumerate(distances):
        for row in distances:
            # Расстояние от рассматриваемого здания до промежуточного.
            to_k = row[k]
            for j, from_k in enumerate(via):
                # Считаем длину пути через промежуточное здание.
                candidate = to_k + from_k
                # Обновляем расстояние, если через другое здание получается короче.
                if candidate < row[j]:
                    row[j] = candidate

    # сравниваем самые дальние здания и выбираем, где это расстояние меньше. При равенстве берём меньший номер
    # Для каждого здания берём его самое дальнее кратчайшее расстояние; минимизируем этот максимум.
    best = min(range(n), key=lambda building: max(distances[building]))
    # При равенстве min оставляет первое здание, а +1 возвращает нумерацию с единицы.
    print(best + 1)


if __name__ == "__main__":
    main()
