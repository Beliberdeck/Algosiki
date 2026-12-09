import sys

numbers = sys.stdin.read().split()
n = int(numbers[0])

matrix = []
for row_index in range(n):
    begin = 1 + row_index * n
    matrix.append(list(map(int, numbers[begin:begin + n])))

# Входящая степень — число рёбер, направленных в вершину.
vhodnaya_stepen = [0] * n
for source in range(n):
    for target in range(n):
        # Суммируем элементы столбца матрицы.
        vhodnaya_stepen[target] += matrix[source][target]

# для алгоритма Кана собираем вершины без входящих рёбер
# Вершины с нулевой входящей степенью можно удалить первыми (алгоритм Кана).
svobodnye = []                      
for vertex in range(n):
    if vhodnaya_stepen[vertex] == 0:
        svobodnye.append(vertex)

# Считаем, сколько вершин удалось исключить.
removed = 0
while svobodnye:
    # Удаляем вершину без входящих рёбер.
    current = svobodnye.pop()
    removed += 1
    # убрали вершину — вычитаем её рёбра из входных степеней соседей
    for target in range(n):
        if matrix[current][target] == 1:
            # Удаление ребра уменьшает входящую степень его конца.
            vhodnaya_stepen[target] -= 1        
            # Новый исток тоже можно исключить.
            if vhodnaya_stepen[target] == 0:
                svobodnye.append(target)        

# если убрать все вершины не получилось, остался цикл
print(0 if removed == n else 1)