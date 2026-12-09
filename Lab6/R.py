import sys

# считываем размеры и саму карту
# решётка это занятая клетка, точка это пустая
tokens = sys.stdin.read().split()
rows = int(tokens[0])                   
cols = int(tokens[1])                   
grid = tokens[2:2 + rows]               

# в visited будем отмечать клетки в которых уже были
# pieces это количество найденных кусков, соседями считаем только клетки с общей стороной
visited = [[False] * cols for _ in range(rows)]
pieces = 0                              

moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]

# перебираем все клетки карты, если нашли решётку в которой ещё не были, это новый кусок
# увеличиваем счётчик и запускаем из неё DFS
for start_row in range(rows):
    for start_col in range(cols):
        if grid[start_row][start_col] == '#' and not visited[start_row][start_col]:
            pieces += 1
            visited[start_row][start_col] = True
            stack = [(start_row, start_col)]

            # достаём клетку из стека и смотрим соседей в четырёх направлениях
            # если сосед занят, внутри карты и ещё не посещён, отмечаем его и кладём в стек
            while stack:
                row, col = stack.pop()
                for dr, dc in moves:
                    new_row = row + dr
                    new_col = col + dc
                    inside = 0 <= new_row < rows and 0 <= new_col < cols
                    if inside and grid[new_row][new_col] == '#' and not visited[new_row][new_col]:
                        visited[new_row][new_col] = True
                        stack.append((new_row, new_col))

# после обхода всей карты каждый кусок посчитан ровно один раз
# выводим pieces, это количество всех найденных кусков
print(pieces)