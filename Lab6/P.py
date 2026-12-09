import sys
from collections import deque

numbers = sys.stdin.read().split()
n = int(numbers[0])                     
m = int(numbers[1])                     

# Лабиринт: 0 — проход, 1 — стена.
maze = []
for row_index in range(n):
    begin = 2 + row_index * m
    maze.append(list(map(int, numbers[begin:begin + m])))

# в dist считаем шаги от входа, -1 значит, что ещё не дошли
# -1 означает, что клетка пока недостижима.
dist = [[-1] * m for _ in range(n)]
# Расстояние от старта до себя равно нулю.
dist[0][0] = 0                         
queue = deque([(0, 0)])

# Разрешены только четыре перехода по сторонам клетки.
moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]

# в BFS первый найденный путь до клетки самый короткий
while queue:
    # Берём клетку с минимальным числом шагов среди ожидающих.
    row, col = queue.popleft()
    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc
        # Проверяем границы лабиринта.
        inside = 0 <= new_row < n and 0 <= new_col < m
        if inside and maze[new_row][new_col] == 0 and dist[new_row][new_col] == -1:
            # Первое посещение в BFS даёт кратчайшее расстояние.
            dist[new_row][new_col] = dist[row][col] + 1
            queue.append((new_row, new_col))

# Ответ — расстояние до правой нижней клетки или -1.
print(dist[n - 1][m - 1])