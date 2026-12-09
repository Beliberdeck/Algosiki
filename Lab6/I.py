import sys
from collections import deque

# считываем размер доски и координаты двух клеток
# считаем каждую клетку вершиной графа, а ход коня ребром
n, start_x, start_y, finish_x, finish_y = map(int, sys.stdin.read().split())

# записываем все 8 вариантов хода коня в виде смещений по x и y
# потом будем проверять что новая клетка не выходит за пределы доски
hody_konya = [(1, 2), (2, 1), (-1, 2), (-2, 1),
              (1, -2), (2, -1), (-1, -2), (-2, -1)]

# в predok храним клетки в которых уже были и откуда в них пришли
# начальную клетку сразу добавляем в очередь, её предшественник None
start = (start_x, start_y)
finish = (finish_x, finish_y)
predok = {start: None}
queue = deque([start])

# BFS перебирает клетки сначала за один ход, потом за два и так далее
# если нашли новую клетку, запоминаем откуда пришли и добавляем её в очередь
while queue:
    x, y = queue.popleft()
    if (x, y) == finish:
        break                          
    for dx, dy in hody_konya:
        new_x = x + dx
        new_y = y + dy
        inside = 1 <= new_x <= n and 1 <= new_y <= n
        if inside and (new_x, new_y) not in predok:
            predok[(new_x, new_y)] = (x, y)
            queue.append((new_x, new_y))

# от конечной клетки идём назад по предшественникам до начальной
# переворачиваем путь, выводим количество ходов и все координаты
path = []
cell = finish
while cell is not None:
    path.append(cell)
    cell = predok[cell]
path.reverse()

print(len(path) - 1)                   
for x, y in path:                       
    print(x, y)
