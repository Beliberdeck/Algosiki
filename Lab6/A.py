import sys

numbers = sys.stdin.read().split()
size = int(numbers[0])                 

# Строка i описывает исходящие рёбра из вершины i.
matrix = []
for row_index in range(size):
    begin = 1 + row_index * size        
    row = list(map(int, numbers[begin:begin + size]))
    matrix.append(row)

is_ok = True
# проверяем две вещи: петель нет, а каждое ребро видно в обе стороны
# Проверяем все вершины и пары вершин.
for i in range(size):
    # Ненулевой элемент на диагонали — запрещённая петля.
    if matrix[i][i] != 0:             
        is_ok = False
    for j in range(size):
        # Неориентированный граф должен иметь ребро в обоих направлениях.
        if matrix[i][j] != matrix[j][i]: 
            is_ok = False

print("YES" if is_ok else "NO")