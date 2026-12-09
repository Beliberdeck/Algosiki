import sys

numbers = sys.stdin.read().split()
n = int(numbers[0])
m = int(numbers[1])


# в DSU lider хранит родителя, в начале каждый сам себе корень
# DSU: сначала каждая вершина — лидер отдельной группы.
lider = list(range(n + 1))

# Поднимаемся по ссылкам до представителя компоненты.
def find_lider(vertex):
    while lider[vertex] != vertex:
        # перепрыгиваем через родителя, чтобы в следующий раз путь был короче
        # Сжатие пути ускоряет будущий поиск лидера.
        lider[vertex] = lider[lider[vertex]]
        vertex = lider[vertex]
    return vertex

# До обработки рёбер есть n отдельных компонент.
groups = n
for i in range(m):
    a = int(numbers[2 + 2 * i])
    b = int(numbers[3 + 2 * i])
    lider_a = find_lider(a)
    lider_b = find_lider(b)
    # Разные лидеры означают разные компоненты.
    if lider_a != lider_b:
        lider[lider_a] = lider_b        
        # Объединение двух компонент уменьшает их число на один.
        groups -= 1

# одна компонента и n - 1 рёбер — это дерево
# Связный неориентированный граф с n-1 ребром является деревом.
is_tree = (m == n - 1) and (groups == 1)
print("YES" if is_tree else "NO")