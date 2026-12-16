# Принимает матрицу. Возвращает два списка номеров — истоки и стоки.
def nayti(graf):
    vershin = len(graf)
    istoki = []
    stoki = []
    for versh in range(vershin):
        vhod = 0
        vyhod = 0
        for sosed in range(vershin):
            # по столбцу смотрим, кто пришёл, по строке — куда ушли
            vhod += graf[sosed][versh]
            vyhod += graf[versh][sosed]

        # две отдельные проверки, потому что вершина может попасть в оба списка
        if vhod == 0:
            istoki.append(versh + 1)
        if vyhod == 0:
            stoki.append(versh + 1)
    return istoki, stoki


def main():
    vershin = int(input())
    graf = []
    for _ in range(vershin):
        graf.append(list(map(int, input().split())))

    istoki, stoki = nayti(graf)
    print(len(istoki))
    for nom in istoki:
        print(nom)
    print(len(stoki))
    for nom in stoki:
        print(nom)


if __name__ == "__main__":
    main()
