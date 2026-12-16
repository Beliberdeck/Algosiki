# Принимает матрицу смежности. Обновляет её и возвращает матрицу достижимости.
def floyd(graf):
    vershin = len(graf)
    for cherez in range(vershin):
        for otkuda in range(vershin):
            # если до промежуточной вершины не дойти, этот вариант пропускаем
            if graf[otkuda][cherez] == 1:
                # если обе части пути есть, значит и весь маршрут есть
                for kuda in range(vershin):
                    if graf[cherez][kuda] == 1:
                        # нам важно только то, что дойти можно, длину не считаем
                        graf[otkuda][kuda] = 1
    return graf


def main():
    vershin = int(input())
    graf = []
    for _ in range(vershin):
        graf.append(list(map(int, input().split())))

    otvet = floyd(graf)
    for stroka in otvet:
        print(*stroka)


if __name__ == "__main__":
    main()
