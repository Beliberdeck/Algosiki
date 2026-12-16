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
    vershin = int(input())
    graf = []
    for _ in range(vershin):
        graf.append(list(map(int, input().split())))

    rasst = floyd(graf)
    minimum = float('inf')
    for otkuda in range(vershin):
        # Отрицательное расстояние до себя означает отрицательный цикл.
        # такой круг можно проходить снова и снова, каждый раз уменьшая длину пути
        if rasst[otkuda][otkuda] < 0:
            print(-1)
            return
        for kuda in range(vershin):
            # путь из вершины в неё же не берём, нам нужны две разные вершины
            if otkuda != kuda and rasst[otkuda][kuda] < minimum:
                minimum = rasst[otkuda][kuda]

    if minimum == float('inf'):
        print(-1)
    else:
        print(minimum)


if __name__ == "__main__":
    main()
