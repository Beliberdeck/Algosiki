import sys


def main():
    # --- Ввод матрицы расстояний ---
    # Считываем граф и номера начальной и конечной вершин.
    # Отсутствующее ребро (-1) заменяем бесконечностью, чтобы оно не стало частью короткого пути.
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    infinity = float('inf')
    distances = [
        [weight if weight >= 0 else infinity for weight in (next(data) for _ in range(n))]
        for _ in range(n)
    ]

    # --- Алгоритм Флойда ---
    # Внешний цикл перебирает промежуточную вершину k, два внутренних — начало i и конец j пути.
    # Проверяем расстояние i→k→j, складывая две известные части пути.
    # Если новый вариант короче, обновляем расстояние i→j.
    for k, via in enumerate(distances):
        for row in distances:
            to_k = row[k]
            for j, from_k in enumerate(via):
                candidate = to_k + from_k
                if candidate < row[j]:
                    row[j] = candidate

    # --- Вывод результата ---
    # После выполнения трёх циклов матрица хранит кратчайшие расстояния между всеми парами.
    # Берём элемент для заданных старта и финиша; бесконечность заменяем на -1.
    answer = distances[start][finish]
    print(-1 if answer == infinity else answer)


if __name__ == "__main__":
    main()
