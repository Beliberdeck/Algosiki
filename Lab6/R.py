import sys

tokens = sys.stdin.read().split()
rows = int(tokens[0])                   
cols = int(tokens[1])                   
grid = tokens[2:2 + rows]               

# Отмечаем клетки, уже отнесённые к некоторому куску.
visited = [[False] * cols for _ in range(rows)]
# Считаем отдельные компоненты из символов #.
pieces = 0                              

# Клетки связаны по общей стороне, не по диагонали.
moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]

for start_row in range(rows):
    for start_col in range(cols):
        if grid[start_row][start_col] == '#' and not visited[start_row][start_col]:
            # нашли ещё не отмеченную клетку с # — нашли новый кусок
            # Новая непосещённая занятая клетка означает новый кусок.
            pieces += 1
            visited[start_row][start_col] = True
            # DFS обойдёт все занятые клетки текущего куска.
            stack = [(start_row, start_col)]

            # обходим весь кусок стеком, двигаемся только через общую сторону
            while stack:
                # Берём клетку из стека и проверяем соседей.
                row, col = stack.pop()
                for dr, dc in moves:
                    new_row = row + dr
                    new_col = col + dc
                    # Проверяем границы карты.
                    inside = 0 <= new_row < rows and 0 <= new_col < cols
                    if inside and grid[new_row][new_col] == '#' and not visited[new_row][new_col]:
                        # Отмечаем сразу, чтобы не добавить клетку в стек дважды.
                        visited[new_row][new_col] = True
                        stack.append((new_row, new_col))

print(pieces)