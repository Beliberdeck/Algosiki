import sys


# Узел хранит ключ v и ссылки l, r на левого и правого ребёнка.
class Node:
    __slots__ = ("v", "l", "r")

    def __init__(self, v):
        self.v = v
        self.l = None
        self.r = None


# Изначально дерево пустое, корня нет.
root = None


# На каждом шаге поиска отбрасываем неподходящее поддерево.
def search(x):
    cur = root
    while cur and cur.v != x:
        cur = cur.l if x < cur.v else cur.r
    # None означает, что ключа нет; иначе нашли нужный узел.
    return cur is not None


def add(x):
    global root
    # При первой вставке создаём корень.
    if root is None:
        root = Node(x)
        return True
    cur = root
    # меньше текущего ключа — идём влево, больше — вправо
    while True:
        # Дубликаты не добавляем.
        if x == cur.v:
            return False
        if x < cur.v:
            # Пустая левая ссылка — место для нового меньшего ключа.
            if cur.l is None:
                cur.l = Node(x)
                return True
            cur = cur.l
        else:
            # Аналогично вставляем больший ключ в свободную правую ветку.
            if cur.r is None:
                cur.r = Node(x)
                return True
            cur = cur.r


# Ищем удаляемый узел и перестраиваем ссылки, сохраняя порядок дерева.
def delete(x):
    global root
    parent, cur = None, root
    # запоминаем родителя, чтобы потом поправить ссылку на ребёнка
    while cur and cur.v != x:
        parent = cur
        cur = cur.l if x < cur.v else cur.r
    if cur is None:
        return False
    # если у вершины два сына то меняем значение с макс. слева и удаляем уже его
    if cur.l and cur.r:
        # меняем значение с максимумом левого поддерева и удаляем этот максимум
        pp, m = cur, cur.l
        # Максимум левого поддерева находится в крайней правой вершине.
        while m.r:
            pp, m = m, m.r
        # Копируем ключ предшественника, затем удалим исходный узел предшественника.
        cur.v = m.v
        parent, cur = pp, m
    # теперь у cur максимум один ребенок подвязываем его к родителю
    child = cur.l if cur.l else cur.r
    # При удалении корня меняем root.
    if parent is None:
        root = child
    # Перенаправляем именно ту ссылку, которая вела к удалённому узлу.
    elif parent.l is cur:
        parent.l = child
    else:
        parent.r = child
    return True


def print_tree(out):
    # тоже без рекурсии левое, потом сам узел с точками, потом правое
    # обход left, текущий, right
    st = []
    cur, level = root, 0
    levels = []
    while st or cur:
        while cur:
            # кладём в стек узел и его глубину, пока идём влево
            st.append((cur, level))
            cur = cur.l
            level += 1
        cur, level = st.pop()
        # Количество точек равно глубине вершины.
        out.append("." * level + str(cur.v))
        cur = cur.r
        level += 1


out = []
for line in sys.stdin.read().split("\n"):
    p = line.split()
    if not p:
        continue
    c = p[0]
    if c == "ADD":
        out.append("DONE" if add(int(p[1])) else "ALREADY")
    elif c == "DELETE":
        out.append("DONE" if delete(int(p[1])) else "CANNOT")
    elif c == "SEARCH":
        out.append("YES" if search(int(p[1])) else "NO")
    elif c == "PRINTTREE":
        print_tree(out)
print("\n".join(out))
