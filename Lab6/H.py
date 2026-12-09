import sys
from collections import deque

numbers = sys.stdin.read().split()
n = int(numbers[0])

matrix = []
for row_index in range(n):
    begin = 1 + row_index * n
    matrix.append(numbers[begin:begin + n])

start = int(numbers[1 + n * n]) - 1
finish = int(numbers[2 + n * n]) - 1

# Отличаем непосещённую вершину (-2) от старта без предшественника (-1).
NOT_VISITED = -2
# в predok записываем, откуда пришли, и заодно отмечаем посещение
predok = [NOT_VISITED] * n
# Старт уже посещён, но пришли в него не по ребру.
predok[start] = -1                     

# BFS обрабатывает вершины в порядке поступления в очередь.
queue = deque([start])                  
# BFS сначала разбирает вершины в одном шаге от старта, потом в двух и так дальше
while queue:
    # Берём самую раннюю добавленную вершину: FIFO.
    current = queue.popleft()
    for neighbor in range(n):
        if matrix[current][neighbor] == '1' and predok[neighbor] == NOT_VISITED:
            # При первом обнаружении запоминаем, из какой вершины пришли.
            predok[neighbor] = current  
            queue.append(neighbor)

# Если финиш не посещён, пути нет.
if predok[finish] == NOT_VISITED:
    print(-1)                           
elif start == finish:
    print(0)                            
else:
    path = []
    current = finish
    # по predok идём назад от финиша, потом переворачиваем список
    # Идём по предшественникам от финиша к старту.
    while current != -1:                
        path.append(current + 1)
        current = predok[current]
    # Разворачиваем обратный маршрут.
    path.reverse()                      
    # Количество рёбер на единицу меньше количества вершин пути.
    print(len(path) - 1)                
    print(*path)