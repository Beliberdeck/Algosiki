import sys

# --- Ввод и хранение графа ---
# Считываем n и m, для каждой вершины создаём список соседей.
# Каждое ребро записываем в обоих направлениях.
def main():
    numbers = sys.stdin.buffer.read().split()
    n = int(numbers[0])
    m = int(numbers[1])

    neighbors = [[] for _ in range(n + 1)]      
    for i in range(m):
        a = int(numbers[2 + 2 * i])
        b = int(numbers[3 + 2 * i])
        neighbors[a].append(b)
        neighbors[b].append(a)          

    # --- Подготовка поиска компонент ---
    # Общий массив visited не позволяет одному узлу попасть в несколько компонент.
    # components хранит списки найденных групп.
    visited = [False] * (n + 1)
    components = []                     

    # --- Запуск нового обхода ---
    # Если очередная вершина ещё не посещена, начинаем отдельный DFS.
    # Создаём стек и список вершин текущей компоненты.
    for start in range(1, n):
        if visited[start]:
            continue                    

        visited[start] = True
        stack = [start]
        component = []

        # --- Обход компоненты ---
        # Извлекаем вершину из стека и записываем её в компоненту.
        # Непосещённых соседей отмечаем сразу при добавлении в стек.
        while stack:
            current = stack.pop()
            component.append(current)
            for neighbor in neighbors[current]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)

        # --- Завершение обхода ---
        # Сортируем найденные номера вершин компоненты.
        # Сохраняем компоненту в общий список результатов.
        component.sort()               
        components.append(component)

    # --- Вывод ответа ---
    # Сначала записываем число компонент.
    # Для каждой компоненты выводим размер и список вершин.
    result = [str(len(components))]
    for component in components:
        result.append(str(len(component)))
        result.append(" ".join(map(str, component)))
    print("\n".join(result))

main()