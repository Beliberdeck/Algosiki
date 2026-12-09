import sys

# --- Ввод графа ---
# Считываем количество вершин и рёбер.
# Граф храним в списках смежности; каждое ребро добавляем в обе стороны.
numbers = sys.stdin.read().split()
n = int(numbers[0])
m = int(numbers[1])

neighbors = [[] for _ in range(n + 1)]
for i in range(m):
    a = int(numbers[2 + 2 * i])
    b = int(numbers[3 + 2 * i])
    neighbors[a].append(b)
    neighbors[b].append(a)              

# --- Подготовка остова ---
# Начинаем обход из вершины 1, помещаем её в стек и отмечаем посещённой.
# tree_edges хранит только рёбра, открывающие новые вершины.
visited = [False] * (n + 1)
visited[1] = True
stack = [1]                            
tree_edges = []                         

# --- Построение остовного дерева ---
# Берём вершину из стека и проверяем соседей.
# При первом посещении соседа сохраняем ребро к нему; повторные посещения исключаем.
while stack:
    current = stack.pop()
    for neighbor in neighbors[current]:
        if not visited[neighbor]:
            visited[neighbor] = True
            stack.append(neighbor)
            tree_edges.append((current, neighbor))   

# --- Вывод остова ---
# Выводим сохранённые рёбра по одному на строку.
# В связном графе остов соединяет все вершины и содержит n-1 ребро.
for a, b in tree_edges:
    print(a, b)