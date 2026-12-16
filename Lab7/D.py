# Принимает дороги и цены бензина. Возвращает минимальные затраты из первого города.
def dijkstra(graf, cena):
    gorodov = len(graf)
    byli = [False] * gorodov
    zatraty = [float('inf')] * gorodov
    # в первом городе мы уже стоим и пока ничего не потратили
    zatraty[0] = 0

    for _ in range(gorodov):
        # Ищем ближайшую непосещённую вершину.
        gorod = -1
        min_summa = float('inf')
        for nom in range(gorodov):
            if not byli[nom] and zatraty[nom] < min_summa:
                gorod = nom
                min_summa = zatraty[nom]

        # если никого не выбрали, до оставшихся уже не добраться
        if gorod == -1:
            break
        byli[gorod] = True

        # Бензин покупаем в городе, из которого выезжаем.
        summa = zatraty[gorod] + cena[gorod]
        for sosed in graf[gorod]:
            # если так выходит дешевле, запоминаем новую сумму
            if summa < zatraty[sosed]:
                zatraty[sosed] = summa

    return zatraty


def main():
    gorodov = int(input())
    cena = list(map(int, input().split()))
    dorog = int(input())
    graf = [[] for _ in range(gorodov)]
    for _ in range(dorog):
        otkuda, kuda = map(int, input().split())
        # ехать можно туда и обратно, а цена зависит от того, где заправились
        graf[otkuda - 1].append(kuda - 1)
        graf[kuda - 1].append(otkuda - 1)

    zatraty = dijkstra(graf, cena)
    if zatraty[gorodov - 1] == float('inf'):
        print(-1)
    else:
        print(zatraty[gorodov - 1])


if __name__ == "__main__":
    main()
