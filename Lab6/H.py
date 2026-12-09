import sys
from collections import deque

# --- Ввод графа ---
# Считываем матрицу смежности, начальную и конечную вершины.
# Номера вершин преобразуем в индексы с нуля.
numbers = sys.stdin.read().split()
n = int(numbers[0])

matrix = []
for row_index in range(n):
    begin = 1 + row_index * n
    matrix.append(numbers[begin:begin + n])

start = int(numbers[1 + n * n]) - 1
finish = int(numbers[2 + n * n]) - 1

# --- Подготовка BFS ---
# predok хранит предшественника, -2 означает отсутствие посещения.
# Для старта записываем -1, поскольку он не имеет предшественника.
NOT_VISITED = -2
predok = [NOT_VISITED] * n
predok[start] = -1                     

# --- Обход в ширину ---
# Извлекаем вершины из начала очереди и добавляем новых соседей в конец.
# Первое посещение соседа даёт кратчайший по числу рёбер путь; сохраняем предшественника.
queue = deque([start])                  
while queue:
    current = queue.popleft()
    for neighbor in range(n):
        if matrix[current][neighbor] == '1' and predok[neighbor] == NOT_VISITED:
            predok[neighbor] = current  
            queue.append(neighbor)

# --- Проверка достижимости ---
# Если финиш не посещён, выводим -1.
# Если старт совпадает с финишем, длина пути равна нулю.
if predok[finish] == NOT_VISITED:
    print(-1)                           
elif start == finish:
    print(0)                            
else:
    # --- Восстановление маршрута ---
    # Идём от финиша назад по predok до старта.
    # Разворачиваем список и выводим число рёбер и последовательность вершин.
    path = []
    current = finish
    while current != -1:                
        path.append(current + 1)
        current = predok[current]
    path.reverse()                      
    print(len(path) - 1)                
    print(*path)