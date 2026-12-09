import sys

# считываем матрицу ориентированного графа
# единица на пересечении строки и столбца значит что между ними есть направленное ребро
numbers = sys.stdin.read().split()
n = int(numbers[0])

matrix = []
for row_index in range(n):
    begin = 1 + row_index * n
    matrix.append(list(map(int, numbers[begin:begin + n])))

# складываем значения в каждом столбце матрицы
# так узнаём сколько рёбер входит в каждую вершину
vhodnaya_stepen = [0] * n
for source in range(n):
    for target in range(n):
        vhodnaya_stepen[target] += matrix[source][target]

# собираем вершины в которые сейчас не входит ни одно ребро
# с них можно начинать удалять вершины из графа
svobodnye = []                      
for vertex in range(n):
    if vhodnaya_stepen[vertex] == 0:
        svobodnye.append(vertex)

# берём свободную вершину и убираем её исходящие рёбра из счётчиков соседей
# если у соседа входящая степень стала нулём, его тоже можно убрать
removed = 0
while svobodnye:
    current = svobodnye.pop()
    removed += 1
    for target in range(n):
        if matrix[current][target] == 1:
            vhodnaya_stepen[target] -= 1        
            if vhodnaya_stepen[target] == 0:
                svobodnye.append(target)        

# если получилось убрать все вершины, циклов нет
# если какие-то вершины остались, значит есть цикл
print(0 if removed == n else 1)