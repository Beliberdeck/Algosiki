# Принимает матрицу. Возвращает True, если граф простой и неориентированный.
def proverka(graf):
    vershin = len(graf)
    for otkuda in range(vershin):
        # единица на диагонали значит, что ребро ведёт в ту же вершину
        if graf[otkuda][otkuda] == 1:
            return False

        # сравниваем клетки по разные стороны диагонали один раз
        for kuda in range(otkuda):
            if graf[otkuda][kuda] != graf[kuda][otkuda]:
                return False
    return True


def main():
    vershin = int(input())
    graf = []
    for _ in range(vershin):
        graf.append(list(map(int, input().split())))

    if proverka(graf):
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    main()
