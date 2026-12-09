import sys

numbers = sys.stdin.read().split()
n = int(numbers[0])                     # вершин
m = int(numbers[1])                     # рёбер

# Граф храним списками соседей.
neighbors = [[] for _ in range(n + 1)]
for i in range(m):
    a = int(numbers[2 + 2 * i])
    b = int(numbers[3 + 2 * i])
    # Ребро двустороннее, записываем оба направления.
    neighbors[a].append(b)
    neighbors[b].append(a)              

visited = [False] * (n + 1)
# Начинаем построение остова из вершины 1.
visited[1] = True
stack = [1]                            
# Храним рёбра, по которым впервые обнаружили новые вершины.
tree_edges = []                         

while stack:
    # Стек задаёт обход в глубину.
    current = stack.pop()
    for neighbor in neighbors[current]:
        # Не добавляем ранее посещённую вершину, чтобы не получить цикл.
        if not visited[neighbor]:
            visited[neighbor] = True
            stack.append(neighbor)
            # ребро идёт в дерево, если через него впервые добрались до соседа
            # Добавляем ребро открытия новой вершины в остов.
            tree_edges.append((current, neighbor))   

for a, b in tree_edges:
    print(a, b)