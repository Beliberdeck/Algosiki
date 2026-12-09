import sys


# Принимает: аргументов нет, читает матрицу смежности из ввода.
# Возвращает: None, печатает матрицу достижимости.
def main():
    # считываем размер и матрицу из нулей и единиц
    # по ней будем искать между какими вершинами вообще можно пройти, не обязательно напрямую
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(data)
    reachable = [[next(data) for _ in range(n)] for _ in range(n)]
    # пробуем добраться из i в j через промежуточную вершину k
    # если до k можно дойти, добавляем все пути которые доступны из k
    # старые пути при этом никуда не пропадают, для этого используем логическое ИЛИ
    for k, via in enumerate(reachable):
        for row in reachable:
            if row[k]:
                for j, value in enumerate(via):
                    if value:
                        row[j] = 1

    for row in reachable:
        # выводим каждую строку получившейся матрицы
        # 1 значит что путь между вершинами есть, 0 что его нет
        print(*row)


if __name__ == "__main__":
    main()
