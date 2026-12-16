# Принимает матрицу. Возвращает True, если соединены все разные пары.
def polny(graf):
    for a in range(len(graf)):
        # до диагонали каждая пара встречается ровно один раз
        for b in range(a):
            if graf[a][b] == 0:
                return False
    return True


def main():
    vershin, reber = map(int, input().split())
    graf = [[0] * vershin for _ in range(vershin)]
    for _ in range(reber):
        a, b = map(int, input().split())
        # номера начинаются с 1, индексы с 0
        a -= 1
        b -= 1
        # повторное ребро просто запишет единицу в ту же клетку
        graf[a][b] = 1
        graf[b][a] = 1

    if polny(graf):
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    main()
