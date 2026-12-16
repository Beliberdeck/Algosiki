from collections import deque


# Принимает матрицу и индекс старта. Возвращает расстояния и предшественников.
def bfs(graf, nach):
    rasst = [-1] * len(graf)
    pred = [-1] * len(graf)
    rasst[nach] = 0
    ochered = deque([nach])

    while ochered:
        # первым достаём того, кто дольше всех ждёт
        versh = ochered.popleft()
        for sosed in range(len(graf)):
            if graf[versh][sosed] == 1 and rasst[sosed] == -1:
                rasst[sosed] = rasst[versh] + 1
                pred[sosed] = versh
                ochered.append(sosed)
    return rasst, pred


def main():
    vershin = int(input())
    graf = []
    for _ in range(vershin):
        graf.append(list(map(int, input().split())))
    nach, kon = map(int, input().split())
    rasst, pred = bfs(graf, nach - 1)
    kon -= 1
    print(rasst[kon])

    # если пути нет или мы уже на месте, достаточно одного числа
    if rasst[kon] > 0:
        put = []
        versh = kon
        while versh != -1:
            put.append(versh + 1)
            versh = pred[versh]
        put.reverse()
        print(*put)


if __name__ == "__main__":
    main()
