import sys
from collections import deque

# --- Входные данные ---
# Считываем размер доски и координаты начальной и конечной клеток.
# Каждая клетка считается вершиной графа, ход коня — ребром.
n, start_x, start_y, finish_x, finish_y = map(int, sys.stdin.read().split())

# --- Возможные переходы ---
# Перечисляем восемь возможных смещений коня по координатам.
# При обходе будем отбрасывать ходы за пределы доски.
hody_konya = [(1, 2), (2, 1), (-1, 2), (-2, 1),
              (1, -2), (2, -1), (-1, -2), (-2, -1)]

# --- Подготовка BFS ---
# Словарь predok хранит посещённые клетки и предшественников.
# Начальную клетку сразу помещаем в очередь.
predok = {(start_x, start_y): None}
queue = deque([(start_x, start_y)])

# --- Поиск кратчайшего маршрута ---
# BFS перебирает клетки в порядке возрастания числа ходов.
# Для каждой подходящей новой клетки запоминаем предыдущую и добавляем её в очередь.
while queue:
    x, y = queue.popleft()
    if (x, y) == (finish_x, finish_y):
        break                          
    for dx, dy in hody_konya:
        new_x = x + dx
        new_y = y + dy
        inside = 1 <= new_x <= n and 1 <= new_y <= n
        if inside and (new_x, new_y) not in predok:
            predok[(new_x, new_y)] = (x, y)
            queue.append((new_x, new_y))

# --- Восстановление пути ---
# Идём от конечной клетки по предшественникам до начальной.
# Разворачиваем путь и выводим число ходов и координаты клеток.
path = []
cell = (finish_x, finish_y)
while cell is not None:
    path.append(cell)
    cell = predok[cell]
path.reverse()

print(len(path) - 1)                   
for x, y in path:                       
    print(x, y)