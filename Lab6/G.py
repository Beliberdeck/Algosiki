import sys

# --- Ввод графа ---
# Получаем число вершин и рёбер.
# Для проверки дерева нужно установить связность и проверить число рёбер.
numbers = sys.stdin.read().split()
n = int(numbers[0])
m = int(numbers[1])


# --- Система непересекающихся множеств ---
# Изначально каждая вершина образует свою компоненту и является её лидером.
# Массив lider хранит ссылки на представителей групп.
lider = list(range(n + 1))

# --- Поиск представителя ---
# Поднимаемся по родительским ссылкам до корня группы.
# Сжатие пути сокращает эти цепочки для ускорения следующих поисков.
def find_lider(vertex):
    while lider[vertex] != vertex:
        lider[vertex] = lider[lider[vertex]]
        vertex = lider[vertex]
    return vertex

# --- Объединение компонент ---
# Для каждого ребра находим лидеров его концов.
# Если лидеры разные, объединяем группы и уменьшаем число компонент.
groups = n
for i in range(m):
    a = int(numbers[2 + 2 * i])
    b = int(numbers[3 + 2 * i])
    lider_a = find_lider(a)
    lider_b = find_lider(b)
    if lider_a != lider_b:
        lider[lider_a] = lider_b        
        groups -= 1

# --- Проверка дерева ---
# Неориентированный граф является деревом, если он связен и имеет n-1 ребро.
# groups == 1 означает, что все вершины принадлежат одной компоненте.
is_tree = (m == n - 1) and (groups == 1)
print("YES" if is_tree else "NO")