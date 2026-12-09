import sys


# Принимает: аргументов нет, читает число зданий и список дорог с длинами из ввода.
# Возвращает: None, печатает номер здания для столовой.
def main():
    # считываем количество зданий и дорог
    # заполняем матрицу бесконечностью, а расстояние от здания до самого себя ставим 0
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, m = next(data), next(data)
    infinity = float('inf')
    distances = [[infinity] * n for _ in range(n)]
    for i, row in enumerate(distances):
        row[i] = 0
    # каждую дорогу записываем в обе стороны
    # если между двумя зданиями есть несколько дорог, оставляем самую короткую
    for _ in range(m):
        u, v, length = next(data) - 1, next(data) - 1, next(data)
        if length < distances[u][v]:
            distances[u][v] = distances[v][u] = length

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

    # для каждого здания смотрим какое самое большое расстояние от него до остальных
    # выбираем здание у которого это расстояние меньше всего, при равенстве берём первое
    # прибавляем 1 чтобы вывести номер здания, а не индекс
    longest_paths = [max(row) for row in distances]
    best = longest_paths.index(min(longest_paths))
    print(best + 1)


if __name__ == "__main__":
    main()
