import sys

# считываем рёбра и отдельно список вершин который нам дали
# потом будем проверять можно ли считать этот список топологической сортировкой
def main():
    numbers = sys.stdin.buffer.read().split()
    n = int(numbers[0])
    m = int(numbers[1])

    edges_part = numbers[2:2 + 2 * m]
    permutation = numbers[2 + 2 * m:2 + 2 * m + n]

    # в position записываем на каком месте стоит каждая вершина
    # так потом не придётся искать её по всему списку
    position = [0] * (n + 1)
    for index, vertex in enumerate(permutation):
        position[int(vertex)] = index

    # проверяем каждое ребро, его начало должно стоять в списке раньше конца
    # если нашли нарушение выводим NO, если нет то YES
    for i in range(m):
        from_vertex = int(edges_part[2 * i])
        to_vertex = int(edges_part[2 * i + 1])
        if position[from_vertex] >= position[to_vertex]:
            print("NO")
            return

    print("YES")

main()