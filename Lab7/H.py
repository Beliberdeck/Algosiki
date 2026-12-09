import sys


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(data)
    # reachable[i][j] равно 1, если известен путь из i в j.
    reachable = [[next(data) for _ in range(n)] for _ in range(n)]
    # в Уоршелле на этом шаге разрешаем ходить через k
    # Разрешаем использовать вершину k как промежуточную (алгоритм Уоршелла).
    for k, via in enumerate(reachable):
        # row — достижимость всех вершин из некоторой исходной вершины i.
        for row in reachable:
            # если можем дойти до k, можем дойти и до всех вершин, доступных из k
            # Если из i нельзя попасть в k, через k новых путей не появится.
            if row[k]:
                for j, value in enumerate(via):
                    # Логическое ИЛИ: путь уже был или появился через k.
                    row[j] |= value

    for row in reachable:
        # Выводим очередную строку матрицы достижимости.
        print(*row)


if __name__ == "__main__":
    main()
