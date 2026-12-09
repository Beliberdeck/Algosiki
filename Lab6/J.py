import sys

# считываем рёбра и отдельно список вершин который нам дали
# потом будем проверять можно ли считать этот список топологической сортировкой
# Принимает: аргументов нет, читает рёбра и порядок вершин из ввода.
# Возвращает: None, печатает YES или NO.
def main():
    numbers = list(map(int, sys.stdin.buffer.read().split()))
    n, m = numbers[:2]

    edges_part = numbers[2:2 + 2 * m]
    permutation = numbers[2 + 2 * m:2 + 2 * m + n]

    # в position записываем на каком месте стоит каждая вершина
    # так потом не придётся искать её по всему списку
    position = [0] * (n + 1)
    for index, vertex in enumerate(permutation):
        position[vertex] = index

    # проверяем каждое ребро, его начало должно стоять в списке раньше конца
    # если нашли нарушение выводим NO, если нет то YES
    for i in range(m):
        from_vertex = edges_part[2 * i]
        to_vertex = edges_part[2 * i + 1]
        if position[from_vertex] >= position[to_vertex]:
            print("NO")
            return

    print("YES")

main()
