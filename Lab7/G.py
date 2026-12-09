import sys


def main():
    # --- Ввод взвешенного графа ---
    # Считываем количество вершин и матрицу весов полного графа.
    # Отрицательные числа здесь являются допустимыми весами рёбер.
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(data)
    distances = [[next(data) for _ in range(n)] for _ in range(n)]

    # --- Алгоритм Флойда ---
    # Последовательно разрешаем использовать каждую вершину k как промежуточную.
    # Для каждой пары i, j проверяем, уменьшится ли расстояние при проходе через k.
    # Сохраняем меньший из двух вариантов.
    for k, via in enumerate(distances):
        for row in distances:
            to_k = row[k]
            for j, from_k in enumerate(via):
                candidate = to_k + from_k
                if candidate < row[j]:
                    row[j] = candidate

    # --- Проверка отрицательного цикла ---
    # Если расстояние от какой-либо вершины до неё самой стало отрицательным, существует отрицательный цикл.
    # Повторяя такой цикл, можно уменьшать вес маршрута без ограничения, поэтому выводим -1.
    if any(row[i] < 0 for i, row in enumerate(distances)):
        print(-1)
        return
    # --- Поиск минимального расстояния ---
    # Если отрицательных циклов нет, сравниваем кратчайшие расстояния между различными вершинами.
    # Диагональ не учитываем, выводим минимальное значение.
    print(min(
        (distance for i, row in enumerate(distances)
         for j, distance in enumerate(row) if i != j),
        default=-1,
    ))


if __name__ == "__main__":
    main()
