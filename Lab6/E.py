from sys import stdin


# Принимает списки соседей, старт и отметки. Возвращает вершины одной группы.
def dfs(graf, nach, byli):
    # вместо глубокой рекурсии держим свой стек
    stek = [nach]
    byli[nach] = True
    gruppa = []
    while stek:
        versh = stek.pop()
        gruppa.append(versh)
        for sosed in graf[versh]:
            if not byli[sosed]:
                # ставим отметку сейчас, чтобы не добавить соседа дважды
                byli[sosed] = True
                stek.append(sosed)
    return gruppa


def main():
    vershin, reber = map(int, stdin.readline().split())
    graf = [[] for _ in range(vershin + 1)]
    for _ in range(reber):
        a, b = map(int, stdin.readline().split())
        # дорога в обе стороны, поэтому записываем обоих соседей
        graf[a].append(b)
        graf[b].append(a)

    # нулевую ячейку пропускаем, номера уже совпадают с индексами
    byli = [False] * (vershin + 1)
    gruppy = []
    for nach in range(1, vershin + 1):
        if not byli[nach]:
            gruppa = dfs(graf, nach, byli)
            gruppa.sort()
            gruppy.append(gruppa)

    print(len(gruppy))
    for gruppa in gruppy:
        print(len(gruppa))
        print(*gruppa)


if __name__ == "__main__":
    main()
