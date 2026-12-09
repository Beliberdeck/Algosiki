import sys
from collections import deque

n, start_x, start_y, finish_x, finish_y = map(int, sys.stdin.read().split())

# Восемь смещений задают все ходы коня.
hody_konya = [(1, 2), (2, 1), (-1, 2), (-2, 1),
              (1, -2), (2, -1), (-1, -2), (-2, -1)]

# если клетка есть в predok, мы уже знаем, откуда туда прыгнули
# Словарь хранит посещённые клетки и предшественников.
predok = {(start_x, start_y): None}
# Клетки — вершины графа, возможные ходы — рёбра.
queue = deque([(start_x, start_y)])

# BFS сначала проверяет клетки, до которых меньше ходов
while queue:
    # BFS перебирает клетки по возрастанию числа ходов.
    x, y = queue.popleft()
    if (x, y) == (finish_x, finish_y):
        break                          
    for dx, dy in hody_konya:
        new_x = x + dx
        new_y = y + dy
        # Отбрасываем ходы за пределы доски.
        inside = 1 <= new_x <= n and 1 <= new_y <= n
        if inside and (new_x, new_y) not in predok:
            # При первом посещении запоминаем предыдущую клетку.
            predok[(new_x, new_y)] = (x, y)
            queue.append((new_x, new_y))

path = []
cell = (finish_x, finish_y)
# от финиша идём назад по клеткам, из которых прыгали
# Восстанавливаем путь с конечной клетки по предшественникам.
while cell is not None:
    path.append(cell)
    cell = predok[cell]
# Переворачиваем путь для правильного порядка вывода.
path.reverse()

print(len(path) - 1)                   
for x, y in path:                       
    print(x, y)