# Принимает матрицу весов. Обновляет её и возвращает расстояния между всеми парами вершин.
def floyd(rasst):
    zdaniy = len(rasst)
    # пробуем пройти от начала до конца через промежуточную вершину
    # сначала выбираем cherez, потом проверяем все пары otkuda и kuda
    for cherez in range(zdaniy):
        for otkuda in range(zdaniy):
            for kuda in range(zdaniy):
                nov_rasst = rasst[otkuda][cherez] + rasst[cherez][kuda]
                # допустим, было 10, а в обход получается 3 + 4, тогда оставляем 7
                if nov_rasst < rasst[otkuda][kuda]:
                    rasst[otkuda][kuda] = nov_rasst
    return rasst


def main():
    zdaniy, dorog = map(int, input().split())
    graf = [[float('inf')] * zdaniy for _ in range(zdaniy)]
    for zdanie in range(zdaniy):
        # до своего же здания идти не надо
        graf[zdanie][zdanie] = 0

    for _ in range(dorog):
        zdanie, sosed, dlina = map(int, input().split())
        zdanie -= 1
        sosed -= 1
        # Из нескольких дорог оставляем самую короткую.
        if dlina < graf[zdanie][sosed]:
            graf[zdanie][sosed] = dlina
            graf[sosed][zdanie] = dlina

    rasst = floyd(graf)

    # Выбираем здание, от которого до самого дальнего идти меньше всего.
    stolovaya = 0
    for zdanie in range(1, zdaniy):
        # max берёт самый дальний корпус в строке
        # если у двух зданий максимум одинаковый, оставляем первое
        if max(rasst[zdanie]) < max(rasst[stolovaya]):
            stolovaya = zdanie
    # stolovaya — индекс, а в ответе нужен номер здания
    print(stolovaya + 1)


if __name__ == "__main__":
    main()
