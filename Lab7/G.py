import sys


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(data)
    # Граф полный: отрицательные значения здесь являются весами рёбер.
    distances = [[next(data) for _ in range(n)] for _ in range(n)]

    # во Флойде для каждой пары пробуем путь через k
    # Алгоритм Флойда допускает промежуточную вершину k.
    for k, via in enumerate(distances):
        for row in distances:
            # Первая часть маршрута — расстояние от исходной вершины до k.
            to_k = row[k]
            for j, from_k in enumerate(via):
                # Проверяем путь через k и сравниваем с ранее найденным.
                candidate = to_k + from_k
                # Сохраняем наименьший вес пути для каждой пары.
                if candidate < row[j]:
                    row[j] = candidate

    # если путь из вершины в себя ушёл в минус, есть отрицательный цикл
    # Отрицательная диагональ означает отрицательный цикл: вес пути можно уменьшать бесконечно.
    if any(row[i] < 0 for i, row in enumerate(distances)):
        print(-1)
        return
    # Ищем минимум среди расстояний между разными вершинами, исключая диагональ.
    print(min(
        (distance for i, row in enumerate(distances)
         for j, distance in enumerate(row) if i != j),
        default=-1,
    ))


if __name__ == "__main__":
    main()
