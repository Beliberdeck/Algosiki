import sys


# Принимает: аргументов нет, читает матрицу весов, старт и финиш из ввода.
# Возвращает: None, печатает длину кратчайшего пути или -1.
def main():
    # считываем матрицу весов и номера старта и финиша
    # вместо -1 ставим бесконечность чтобы отсутствие ребра не считалось коротким путём
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    infinity = float('inf')
    distances = []
    for _ in range(n):
        row = []
        for _ in range(n):
            weight = next(data)
            row.append(infinity if weight < 0 else weight)
        distances.append(row)

    # k это промежуточная вершина через которую пробуем пройти
    # для каждой пары вершин складываем расстояние до k и от k до конца
    # если путь через k короче, заменяем старое расстояние
    for k, via in enumerate(distances):
        for row in distances:
            to_k = row[k]
            for j, from_k in enumerate(via):
                candidate = to_k + from_k
                if candidate < row[j]:
                    row[j] = candidate

    # после Флойда в матрице лежат кратчайшие расстояния между всеми парами
    # берём расстояние от старта до финиша, если оно бесконечное выводим -1
    answer = distances[start][finish]
    print(-1 if answer == infinity else answer)


if __name__ == "__main__":
    main()
