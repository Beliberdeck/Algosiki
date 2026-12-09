import sys

# для каждой вершины заводим список её соседей
# так как граф неориентированный, каждое ребро записываем в обе стороны
# Принимает: аргументов нет, читает вершины и рёбра из ввода.
# Возвращает: None, печатает количество и состав компонент.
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

    # в visited держим отметки о том где уже были
    # в components складываем найденные группы связанных вершин
    visited = [False] * (n + 1)
    components = []                     

    # если в очередной вершине ещё не были, значит нашли новую компоненту
    # для неё создаём отдельный стек и список вершин
    for start in range(1, n + 1):
        if visited[start]:
            continue                    

        visited[start] = True
        stack = [start]
        component = []

        # достаём вершину из стека и записываем её в текущую компоненту
        # соседей которых ещё не посещали отмечаем и добавляем в стек
        while stack:
            current = stack.pop()
            component.append(current)
            for neighbor in neighbors[current]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)

        # сортируем номера всех вершин которые нашли в этой компоненте
        # потом добавляем её в список всех компонент
        component.sort()               
        components.append(component)

    # сначала выводим сколько компонент нашли
    # для каждой выводим её размер и номера вершин
    result = [str(len(components))]
    for component in components:
        result.append(str(len(component)))
        result.append(" ".join(map(str, component)))
    print("\n".join(result))

main()
