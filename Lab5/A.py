import sys


# --- Представление узла ---
# Каждая вершина хранит ключ v и ссылки l, r на двух детей.
# None обозначает отсутствие ребёнка; root хранит корень всего дерева.
class Node:
    __slots__ = ("v", "l", "r")

    def __init__(self, v):
        self.v = v
        self.l = None
        self.r = None


root = None


# --- Поиск ключа ---
# Сравниваем x с текущим ключом и переходим в подходящее поддерево.
# Возвращаем True при совпадении, False при достижении пустой ссылки.
def search(x):
    cur = root
    while cur and cur.v != x:
        cur = cur.l if x < cur.v else cur.r
    return cur is not None


# --- Вставка ключа ---
# Если дерево пустое, создаём корень; иначе спускаемся от корня по правилу BST.
# Дубликат не добавляем, новый ключ записываем в первую подходящую пустую ссылку.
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


# --- Поиск удаляемой вершины ---
# Ищем ключ так же, как при обычном поиске, дополнительно запоминая родителя.
# Если ключ отсутствует, возвращаем False и не меняем дерево.
def delete(x):
    global root
    parent, cur = None, root
    while cur and cur.v != x:
        parent = cur
        cur = cur.l if x < cur.v else cur.r
    if cur is None:
        return False
    # --- Удаление вершины с двумя детьми ---
    # Находим максимум левого поддерева, идя по его правой ветке.
    # Копируем его ключ в удаляемый узел; теперь нужно удалить сам максимум, у которого не более одного ребёнка.
    if cur.l and cur.r:
        pp, m = cur, cur.l
        while m.r:
            pp, m = m, m.r
        cur.v = m.v
        parent, cur = pp, m
    # --- Перестройка связей ---
    # Удаляем узел с нулём или одним ребёнком, перенаправляя ссылку его родителя.
    # Если удаляется корень, заменяем root; при отсутствии детей ссылка станет None.
    child = cur.l if cur.l else cur.r
    if parent is None:
        root = child
    elif parent.l is cur:
        parent.l = child
    else:
        parent.r = child
    return True


# --- Вывод дерева ---
# Обходим левое поддерево, текущий узел и правое поддерево с помощью стека.
# Вместе с узлом храним его глубину; столько точек ставим перед ключом.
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


# --- Обработка команд ---
# Читаем команды ADD, DELETE, SEARCH и PRINTTREE по порядку.
# Накапливаем ответы и выводим их в требуемом формате.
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
