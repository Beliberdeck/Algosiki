import sys

# считываем матрицу графа и номер стартовой вершины
# вычитаем из номера 1 чтобы получить индекс массива
numbers = sys.stdin.read().split()
n = int(numbers[0])
start = int(numbers[1]) - 1

matrix = []
for row_index in range(n):
    begin = 2 + row_index * n           
    matrix.append(numbers[begin:begin + n])     

# в visited будем отмечать вершины в которых уже были
# кидаем начальную вершину в стек и сразу отмечаем её
visited = [False] * n
visited[start] = True
stack = [start]                        
count = 0

# достаём из стека последнюю добавленную вершину и увеличиваем счётчик
# смотрим её соседей и добавляем тех в которых ещё не были
while stack:
    current = stack.pop()               
    count += 1
    for neighbor in range(n):
        if matrix[current][neighbor] == '1' and not visited[neighbor]:
            visited[neighbor] = True
            stack.append(neighbor)

# выводим количество найденных вершин вместе с начальной
# это и есть размер компоненты в которой находится старт
print(count)