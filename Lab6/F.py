import sys

# --- Ввод графа ---
# Считываем размер и матрицу смежности ориентированного графа.
# Единица обозначает направленное ребро от строки к столбцу.
numbers = sys.stdin.read().split()
n = int(numbers[0])

matrix = []
for row_index in range(n):
    begin = 1 + row_index * n
    matrix.append(list(map(int, numbers[begin:begin + n])))

# --- Подсчёт входящих степеней ---
# Для каждой вершины суммируем элементы её столбца.
# Входящая степень показывает, сколько рёбер заканчивается в вершине.
vhodnaya_stepen = [0] * n
for source in range(n):
    for target in range(n):
        vhodnaya_stepen[target] += matrix[source][target]

# --- Подготовка алгоритма Кана ---
# Собираем все вершины с нулевой входящей степенью.
# Именно их можно исключить из графа в первую очередь.
svobodnye = []                      
for vertex in range(n):
    if vhodnaya_stepen[vertex] == 0:
        svobodnye.append(vertex)

# --- Последовательное удаление ---
# Извлекаем свободную вершину и уменьшаем степени концов её исходящих рёбер.
# Если степень соседа стала нулевой, его тоже можно исключить.
removed = 0
while svobodnye:
    current = svobodnye.pop()
    removed += 1
    for target in range(n):
        if matrix[current][target] == 1:
            vhodnaya_stepen[target] -= 1        
            if vhodnaya_stepen[target] == 0:
                svobodnye.append(target)        

# --- Проверка цикла ---
# Если удалось удалить все вершины, граф ацикличен.
# Иначе осталась часть графа, которую нельзя удалить из-за цикла.
print(0 if removed == n else 1)