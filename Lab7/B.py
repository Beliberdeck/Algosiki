import heapq
from sys import stdin


# Принимает список смежности и номер старта.
# Возвращает расстояния от старта до всех вершин.
def dijkstra(graf, nach):
    rasst = [float('inf')] * len(graf)
    rasst[nach] = 0
    kucha = [(0, nach)]

    while kucha:
        # Из кучи достаём вершину с наименьшим расстоянием.
        tek_rasst, versh = heapq.heappop(kucha)
        # пока эта запись лежала в куче, могли найти путь короче
        # тогда старую запись просто пропускаем
        if tek_rasst > rasst[versh]:
            continue

        for sosed, ves in graf[versh]:
            nov_rasst = tek_rasst + ves
            if nov_rasst < rasst[sosed]:
                rasst[sosed] = nov_rasst
                heapq.heappush(kucha, (nov_rasst, sosed))

    return rasst


def main():
    chitat = stdin.readline
    for _ in range(int(chitat())):
        vershin, reber = map(int, chitat().split())
        graf = [[] for _ in range(vershin)]
        for _ in range(reber):
            otkuda, kuda, ves = map(int, chitat().split())
            # дорога двусторонняя, поэтому добавляем её обоим соседям
            graf[otkuda].append((kuda, ves))
            graf[kuda].append((otkuda, ves))

        nach = int(chitat())
        rasst = dijkstra(graf, nach)
        for nom in range(vershin):
            if rasst[nom] == float('inf'):
                # так по условию обозначаем вершину, до которой не добрались
                rasst[nom] = 2009000999
        print(*rasst)


if __name__ == "__main__":
    main()
