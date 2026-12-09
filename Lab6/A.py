import sys

# считываем размер графа и его матрицу смежности
# строка показывает куда можно пойти из вершины, столбец откуда в неё можно попасть
numbers = sys.stdin.read().split()
size = int(numbers[0])                 

matrix = []
for row_index in range(size):
    begin = 1 + row_index * size        
    row = list(map(int, numbers[begin:begin + size]))
    matrix.append(row)

# смотрим чтобы на диагонали были нули, то есть не было петель
# если a[i][j] не равно a[j][i], значит ребро есть только в одну сторону и ответ NO
is_ok = True
for i in range(size):
    if matrix[i][i] != 0:             
        is_ok = False
    for j in range(size):
        if matrix[i][j] != matrix[j][i]: 
            is_ok = False

print("YES" if is_ok else "NO")