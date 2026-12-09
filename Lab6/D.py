import sys

# --- Ввод графа ---
# Считываем количество вершин, старт и матрицу смежности.
# Номер старта переводим в индекс с нуля.
numbers = sys.stdin.read().split()
n = int(numbers[0])
start = int(numbers[1]) - 1

matrix = []
for row_index in range(n):
    begin = 2 + row_index * n           
    matrix.append(numbers[begin:begin + n])     

# --- Подготовка DFS ---
# Массив visited отмечает уже обнаруженные вершины.
# В стек помещаем старт и отмечаем его посещённым.
visited = [False] * n
visited[start] = True
stack = [start]                        
count = 0

# --- Обход в глубину ---
# Извлекаем последнюю добавленную вершину и увеличиваем счётчик.
# Всех непосещённых соседей отмечаем и добавляем в стек, чтобы не обходить дважды.
while stack:
    current = stack.pop()               
    count += 1
    for neighbor in range(n):
        if matrix[current][neighbor] == '1' and not visited[neighbor]:
            visited[neighbor] = True
            stack.append(neighbor)

# --- Результат ---
# Счётчик равен числу вершин, достижимых из старта.
# В него входит и сама начальная вершина.
print(count)