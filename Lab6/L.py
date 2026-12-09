import sys

# считываем количество вершин и рёбер
# для каждой вершины храним список соседей, ребро добавляем в обе стороны
numbers = sys.stdin.read().split()
n = int(numbers[0])
m = int(numbers[1])

neighbors = [[] for _ in range(n + 1)]
for i in range(m):
    a = int(numbers[2 + 2 * i])
    b = int(numbers[3 + 2 * i])
    neighbors[a].append(b)
    neighbors[b].append(a)              

# начинаем из вершины 1, кладём её в стек и отмечаем посещённой
# в tree_edges будем складывать только рёбра по которым нашли новые вершины
visited = [False] * (n + 1)
visited[1] = True
stack = [1]                            
tree_edges = []                         

# достаём вершину из стека и смотрим её соседей
# если в соседе ещё не были, добавляем ребро в ответ, иначе пропускаем чтобы не сделать цикл
while stack:
    current = stack.pop()
    for neighbor in neighbors[current]:
        if not visited[neighbor]:
            visited[neighbor] = True
            stack.append(neighbor)
            tree_edges.append((current, neighbor))   

# выводим рёбра по которым впервые попали в новые вершины
# если граф связный, таких рёбер будет n-1
for a, b in tree_edges:
    print(a, b)