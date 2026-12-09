import sys

# считываем число вершин и рёбер
# дальше будем проверять связность графа и количество рёбер
numbers = sys.stdin.read().split()
n = int(numbers[0])
m = int(numbers[1])


# в начале каждая вершина сама себе лидер и находится в своей группе
# в lider храним ссылки по которым можно найти главную вершину группы
lider = list(range(n + 1))

# идём по ссылкам пока не найдём лидера группы
# по пути сокращаем цепочку ссылок чтобы потом искать быстрее
# Принимает: номер вершины.
# Возвращает: номер лидера её группы. По пути сокращает цепочку в lider.
def find_lider(vertex):
    while lider[vertex] != vertex:
        lider[vertex] = lider[lider[vertex]]
        vertex = lider[vertex]
    return vertex

# смотрим лидеров двух концов каждого ребра
# если они разные, объединяем их группы и уменьшаем число компонент на 1
groups = n
for i in range(m):
    a = int(numbers[2 + 2 * i])
    b = int(numbers[3 + 2 * i])
    lider_a = find_lider(a)
    lider_b = find_lider(b)
    if lider_a != lider_b:
        lider[lider_a] = lider_b        
        groups -= 1

# для дерева нужны две вещи: все вершины связаны и рёбер ровно n-1
# groups == 1 значит что все вершины попали в одну группу
is_tree = (m == n - 1) and (groups == 1)
print("YES" if is_tree else "NO")
