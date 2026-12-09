import sys


# Принимает: аргументов нет, читает матрицу весов из ввода.
# Возвращает: None, печатает вес самого короткого пути между разными вершинами или -1.
def main():
    # считываем число вершин и матрицу весов
    # тут отрицательные числа тоже веса рёбер, а не обозначение отсутствующего ребра
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(data)
    distances = [[next(data) for _ in range(n)] for _ in range(n)]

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

    # смотрим на диагональ матрицы, там расстояния из вершины в неё саму
    # если где-то получилось меньше нуля, есть отрицательный цикл
    # по нему можно ходить снова и снова уменьшая вес пути, поэтому выводим -1
    if any(row[i] < 0 for i, row in enumerate(distances)):
        print(-1)
        return
    # если отрицательных циклов нет, ищем самое маленькое расстояние между разными вершинами
    # диагональ пропускаем чтобы не учитывать путь из вершины в неё саму
    shortest = float('inf')
    for i, row in enumerate(distances):
        for j, distance in enumerate(row):
            if i != j and distance < shortest:
                shortest = distance

    print(-1 if shortest == float('inf') else shortest)


if __name__ == "__main__":
    main()
