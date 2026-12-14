import sys


# в v хранится число, в l и r ссылки на левого и правого ребёнка
# None значит что ребёнка нет, root это корень дерева
class Node:
    __slots__ = ("v", "l", "r")

    def __init__(self, v):
        self.v = v
        self.l = None
        self.r = None


root = None


# сравниваем x с текущим числом и идём влево или вправо
# если нашли число возвращаем True, если дошли до пустого места False
def search(x):
    cur = root
    while cur and cur.v != x:
        cur = cur.l if x < cur.v else cur.r
    return cur is not None


# если дерево пустое, то первое число будет корнем
# дальше спускаемся по дереву пока не найдём свободное место, одинаковые числа не добавляем
def add(x):
    global root
    if root is None:
        root = Node(x)
        return True
    cur = root
    while True:
        if x == cur.v:
            return False
        if x < cur.v:
            if cur.l is None:
                cur.l = Node(x)
                return True
            cur = cur.l
        else:
            if cur.r is None:
                cur.r = Node(x)
                return True
            cur = cur.r


# ищем число и заодно запоминаем родителя чтобы потом поменять его ссылку
# если числа в дереве нет, то ничего не удаляем
def delete(x):
    global root
    parent, cur = None, root
    while cur and cur.v != x:
        parent = cur
        cur = cur.l if x < cur.v else cur.r
    if cur is None:
        return False
    # если у вершины два ребёнка, берём самое большое число из левой ветки
    # ставим его на место удаляемого, а старую вершину с этим числом потом убираем
    if cur.l and cur.r:
        pp, m = cur, cur.l
        while m.r:
            pp, m = m, m.r
        cur.v = m.v
        parent, cur = pp, m
    # у удаляемой вершины теперь максимум один ребёнок, его ставим на её место
    # если удаляем корень то меняем root, если детей нет то ставим None
    child = cur.l if cur.l else cur.r
    if parent is None:
        root = child
    elif parent.l is cur:
        parent.l = child
    else:
        parent.r = child
    return True


# идём сначала влево, потом выводим саму вершину и идём вправо
# в стеке ещё храним глубину, она нужна чтобы понять сколько точек ставить
def print_tree(out):
    st = []
    cur, level = root, 0
    levels = []
    while st or cur:
        while cur:
            st.append((cur, level))
            cur = cur.l
            level += 1
        cur, level = st.pop()
        out.append("." * level + str(cur.v))
        cur = cur.r
        level += 1


# читаем команды по очереди и вызываем нужную функцию
# ответы собираем в список и в конце всё выводим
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
