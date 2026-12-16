# Принимает матрицу, индекс вершины и цвета. Возвращает True, если нашёл цикл.
def dfs(graf, versh, cvet):
    # 0 — ещё не были, 1 — сейчас внутри обхода, 2 — уже закончили
    cvet[versh] = 1
    for sosed in range(len(graf)):
        if graf[versh][sosed] == 1:
            # попали в вершину из текущей цепочки вызовов
            if cvet[sosed] == 1:
                return True
            if cvet[sosed] == 0:
                if dfs(graf, sosed, cvet):
                    return True

    cvet[versh] = 2
    return False


def main():
    vershin = int(input())
    graf = []
    for _ in range(vershin):
        graf.append(list(map(int, input().split())))

    # цикл может быть и в той части графа, куда из первой вершины не попасть
    cvet = [0] * vershin
    for versh in range(vershin):
        if cvet[versh] == 0:
            if dfs(graf, versh, cvet):
                print(1)
                return
    print(0)


if __name__ == "__main__":
    main()
