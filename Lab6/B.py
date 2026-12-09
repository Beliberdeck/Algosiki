import sys

numbers = sys.stdin.read().split()
size = int(numbers[0])

matrix = []
for row_index in range(size):
    begin = 1 + row_index * size
    matrix.append(list(map(int, numbers[begin:begin + size])))

# Истоки не имеют входящих рёбер, стоки не имеют исходящих.
istoki = []     
stoki = []      

# по столбцу смотрим, кто входит в вершину, по строке — куда она ведёт
# Для каждой вершины проверяем столбец и строку матрицы.
for vertex in range(size):
    has_incoming = False
    for other in range(size):
        # Столбец показывает входящие рёбра.
        if matrix[other][vertex] == 1:
            has_incoming = True

    has_outgoing = False
    for other in range(size):
        # Строка показывает исходящие рёбра.
        if matrix[vertex][other] == 1:
            has_outgoing = True

    # у истока ничего не входит, из стока ничего не выходит
    if not has_incoming:
        # При выводе возвращаемся к нумерации с единицы.
        istoki.append(vertex + 1)
    if not has_outgoing:
        stoki.append(vertex + 1)

# Выводим сначала число и номера истоков, затем стоков.
print(len(istoki))
for vertex in istoki:
    print(vertex)
print(len(stoki))
for vertex in stoki:
    print(vertex)