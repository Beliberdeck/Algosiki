# Принимает матрицу весов и индекс старта.
# Возвращает расстояния от старта и список предшественников.
def dijkstra(graf, nach):
    vershin = len(graf)
    pred = [-1] * vershin
    # пока знаем только расстояние до себя — это 0
    # до остальных ставим бесконечность, пока не найдём путь
    byli = [False] * vershin
    rasst = [float('inf')] * vershin
    rasst[nach] = 0

    for _ in range(vershin):
        # Ищем ближайшую непосещённую вершину.
        versh = -1
        min_rasst = float('inf')
        for nom in range(vershin):
            if not byli[nom] and rasst[nom] < min_rasst:
                versh = nom
                min_rasst = rasst[nom]

        # если никого не выбрали, до оставшихся уже не добраться
        if versh == -1:
            break
        byli[versh] = True

        # Проверяем, короче ли путь через выбранную вершину.
        for nom in range(vershin):
            # -1 значит, что дороги нет, а по ребру с весом 0 пройти можно
            if graf[versh][nom] >= 0:
                nov_rasst = rasst[versh] + graf[versh][nom]
                if nov_rasst < rasst[nom]:
                    rasst[nom] = nov_rasst
                    # теперь в эту вершину выгоднее идти из versh, запоминаем, откуда пришли
                    pred[nom] = versh

    return rasst, pred


def main():
    vershin, nach, kon = map(int, input().split())
    # вершины в условии идут с 1, а в списке с 0
    # например, вершину 3 ищем по индексу 2
    nach -= 1
    kon -= 1

    graf = []
    for _ in range(vershin):
        graf.append(list(map(int, input().split())))

    rasst, pred = dijkstra(graf, nach)
    if rasst[kon] == float('inf'):
        print(-1)
    else:
        # Идём от финиша назад, затем разворачиваем путь.
        put = []
        versh = kon
        while versh != -1:
            # возвращаем обычный номер вершины для вывода
            put.append(versh + 1)
            versh = pred[versh]
        put.reverse()
        print(*put)


if __name__ == "__main__":
    main()
