# Принимает расписание и индекс старта. Возвращает самое раннее время прибытия в каждую деревню.
def dijkstra(reisy, nach):
    dereven = len(reisy)
    byli = [False] * dereven
    # vremya[nom] хранит время, когда мы раньше всего можем попасть в деревню nom
    vremya = [float('inf')] * dereven
    vremya[nach] = 0

    for _ in range(dereven):
        # берём деревню, куда доберёмся раньше всего из ещё не разобранных
        derevnya = -1
        min_vremya = float('inf')
        for nom in range(dereven):
            if not byli[nom] and vremya[nom] < min_vremya:
                derevnya = nom
                min_vremya = vremya[nom]

        # в остальные деревни уже ни на чём не доедем
        if derevnya == -1:
            break
        byli[derevnya] = True

        # На автобус можно сесть даже в минуту отправления.
        for otpr, sosed, prib in reisy[derevnya]:
            if vremya[derevnya] <= otpr and prib < vremya[sosed]:
                # автобус приезжает по расписанию, прибавлять время в пути не надо
                vremya[sosed] = prib

    return vremya


def main():
    # первые четыре числа могут быть на разных строках, соберём их вместе
    dannye = []
    while len(dannye) < 4:
        dannye.extend(map(int, input().split()))
    dereven, nach, kon, reisov = dannye
    reisy = [[] for _ in range(dereven)]
    for _ in range(reisov):
        otkuda, otpr, kuda, prib = map(int, input().split())
        reisy[otkuda - 1].append((otpr, kuda - 1, prib))

    vremya = dijkstra(reisy, nach - 1)
    if vremya[kon - 1] == float('inf'):
        print(-1)
    else:
        print(vremya[kon - 1])


if __name__ == "__main__":
    main()
