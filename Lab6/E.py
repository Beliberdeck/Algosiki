import sys

def main():
    numbers = sys.stdin.buffer.read().split()
    n = int(numbers[0])
    m = int(numbers[1])

    # Список смежности хранит соседей; индекс 0 не используется.
    neighbors = [[] for _ in range(n + 1)]      
    for i in range(m):
        a = int(numbers[2 + 2 * i])
        b = int(numbers[3 + 2 * i])
        # Неориентированное ребро добавляем в обоих направлениях.
        neighbors[a].append(b)
        neighbors[b].append(a)          

    # Общие отметки нужны, чтобы разные обходы не пересекались.
    visited = [False] * (n + 1)
    # Храним списки вершин найденных компонент.
    components = []                     

    for start in range(1, n):
        # Пропускаем вершину, компонента которой уже известна.
        if visited[start]:
            continue                    

        # из новой вершины собираем DFS-ом всю её компоненту
        visited[start] = True
        stack = [start]
        component = []

        while stack:
            # Достаём вершину из стека для обработки её соседей.
            current = stack.pop()
            # Каждая достигнутая вершина входит в текущую компоненту.
            component.append(current)
            for neighbor in neighbors[current]:
                # отмечаем сразу при добавлении в стек
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)

        # По условию номера вершин компоненты выводим по возрастанию.
        component.sort()               
        components.append(component)

    # Сначала выводим количество компонент, затем их размеры и вершины.
    result = [str(len(components))]
    for component in components:
        result.append(str(len(component)))
        result.append(" ".join(map(str, component)))
    print("\n".join(result))

main()