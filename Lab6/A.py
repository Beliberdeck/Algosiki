import sys

# --- Ввод графа ---
# Считываем размер и формируем матрицу смежности.
# Строки обозначают исходящие рёбра, столбцы — входящие.
numbers = sys.stdin.read().split()
size = int(numbers[0])                 

matrix = []
for row_index in range(size):
    begin = 1 + row_index * size        
    row = list(map(int, numbers[begin:begin + size]))
    matrix.append(row)

# --- Проверка матрицы ---
# Проверяем диагональ на отсутствие петель и сравниваем a[i][j] с a[j][i].
# Если хотя бы одна проверка не выполнена, выводим NO, иначе YES.
is_ok = True
for i in range(size):
    if matrix[i][i] != 0:             
        is_ok = False
    for j in range(size):
        if matrix[i][j] != matrix[j][i]: 
            is_ok = False

print("YES" if is_ok else "NO")