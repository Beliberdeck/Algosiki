# Принимает матрицу весов. Обновляет её и возвращает расстояния между всеми парами вершин.
def floyd(rasst):
    vershin = len(rasst)
    # пробуем пройти от начала до конца через промежуточную вершину
    # сначала выбираем cherez, потом проверяем все пары otkuda и kuda
    for cherez in range(vershin):
        for otkuda in range(vershin):
            for kuda in range(vershin):
                nov_rasst = rasst[otkuda][cherez] + rasst[cherez][kuda]
                # допустим, было 10, а в обход получается 3 + 4, тогда оставляем 7
                if nov_rasst < rasst[otkuda][kuda]:
                    rasst[otkuda][kuda] = nov_rasst
    return rasst


def main():
    vershin, nach, kon = map(int, input().split())
    # вершины в условии идут с 1, а в списке с 0
    # например, вершину 3 ищем по индексу 2
    nach -= 1
    kon -= 1

    graf = []
    for _ in range(vershin):
        graf.append(list(map(int, input().split())))

    for otkuda in range(vershin):
        for kuda in range(vershin):
            if graf[otkuda][kuda] == -1:
                # иначе Флойд примет -1 за выгодную дорогу
                graf[otkuda][kuda] = float('inf')
        graf[otkuda][otkuda] = 0

    # Флойд считает все пары, а мы потом берём только строку nach и столбец kon
    rasst = floyd(graf)
    if rasst[nach][kon] == float('inf'):
        print(-1)
    else:
        print(rasst[nach][kon])


if __name__ == "__main__":
    main()
