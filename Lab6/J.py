from sys import stdin


# Принимает рёбра и перестановку. Возвращает True, если порядок подходит.
def proverka(rebra, poryadok):
    # mesto[вершина] показывает, на каком месте она стоит
    mesto = [0] * (len(poryadok) + 1)
    for nom in range(len(poryadok)):
        versh = poryadok[nom]
        mesto[versh] = nom

    for otkuda, kuda in rebra:
        # стрелка должна идти строго слева направо
        if mesto[otkuda] >= mesto[kuda]:
            return False
    return True


def main():
    vershin, kol_reber = map(int, stdin.readline().split())
    rebra = []
    for _ in range(kol_reber):
        otkuda, kuda = map(int, stdin.readline().split())
        rebra.append((otkuda, kuda))
    poryadok = list(map(int, stdin.read().split()))

    if proverka(rebra, poryadok):
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    main()
