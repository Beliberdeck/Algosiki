import sys
from collections import deque

# считываем матрицу смежности и номера старта и финиша
# вычитаем из номеров 1 чтобы работать с индексами массива
numbers = sys.stdin.read().split()
n = int(numbers[0])

matrix = []
for row_index in range(n):
    begin = 1 + row_index * n
    matrix.append(numbers[begin:begin + n])

start = int(numbers[1 + n * n]) - 1
finish = int(numbers[2 + n * n]) - 1

# в predok храним откуда пришли в каждую вершину, -2 значит ещё не посещали
# у старта предшественника нет, поэтому ставим -1
NOT_VISITED = -2
predok = [NOT_VISITED] * n
predok[start] = -1                     

# достаём вершины из начала очереди и добавляем новых соседей в конец
# так сначала проверяются ближайшие вершины, а при первом посещении запоминаем откуда пришли
queue = deque([start])                  
while queue and predok[finish] == NOT_VISITED:
    current = queue.popleft()
    for neighbor in range(n):
        if matrix[current][neighbor] == '1' and predok[neighbor] == NOT_VISITED:
            predok[neighbor] = current  
            queue.append(neighbor)

# если до финиша не дошли, выводим -1
# если старт и финиш совпадают, ходить никуда не надо и ответ 0
if predok[finish] == NOT_VISITED:
    print(-1)                           
elif start == finish:
    print(0)                            
else:
    # идём от финиша назад по predok пока не дойдём до старта
    # переворачиваем список чтобы путь шёл в нужную сторону
    path = []
    current = finish
    while current != -1:                
        path.append(current + 1)
        current = predok[current]
    path.reverse()                      
    print(len(path) - 1)                
    print(*path)
