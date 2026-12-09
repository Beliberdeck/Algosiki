import sys
from collections import deque

# считываем размеры и карту лабиринта, 0 это проход а 1 это стена
# идём из левого верхнего угла в правый нижний
numbers = sys.stdin.read().split()
n = int(numbers[0])                     
m = int(numbers[1])                     

maze = []
for row_index in range(n):
    begin = 2 + row_index * m
    maze.append(list(map(int, numbers[begin:begin + m])))

# в dist храним расстояния до клеток, -1 значит что ещё не дошли
# у начальной клетки ставим 0 и добавляем её в очередь, ходим только по четырём сторонам
dist = [[-1] * m for _ in range(n)]
dist[0][0] = 0                         
queue = deque([(0, 0)])

moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]

# берём очередную клетку и смотрим её соседей по четырём сторонам
# если сосед внутри карты, не стена и ещё не посещён, записываем расстояние на 1 больше текущего
while queue:
    row, col = queue.popleft()
    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc
        inside = 0 <= new_row < n and 0 <= new_col < m
        if inside and maze[new_row][new_col] == 0 and dist[new_row][new_col] == -1:
            dist[new_row][new_col] = dist[row][col] + 1
            queue.append((new_row, new_col))

# смотрим какое расстояние получилось в конечной клетке
# если до неё не дошли, там так и останется -1
print(dist[n - 1][m - 1])