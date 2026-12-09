import sys

numbers = sys.stdin.read().split()
n = int(numbers[0])
# Переводим номер вершины в индекс массива.
start = int(numbers[1]) - 1

matrix = []
for row_index in range(n):
    begin = 2 + row_index * n           
    matrix.append(numbers[begin:begin + n])     

# Отметки предотвращают повторное посещение вершин.
visited = [False] * n
visited[start] = True
# DFS хранит ещё не обработанные вершины в стеке.
stack = [start]                        
count = 0

# стеком обходим всё, куда можно дойти из start
while stack:
    # Берём последнюю добавленную вершину, принцип LIFO.
    current = stack.pop()               
    # Каждая извлечённая вершина принадлежит компоненте старта.
    count += 1
    for neighbor in range(n):
        # Переходим только по существующему ребру к новому соседу.
        if matrix[current][neighbor] == '1' and not visited[neighbor]:
            # отмечаем соседа сразу, чтобы не положить его в стек дважды
            visited[neighbor] = True
            stack.append(neighbor)

print(count)