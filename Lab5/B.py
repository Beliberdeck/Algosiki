import sys


# --- Ввод последовательности ---
# Считываем все числа до первого нуля.
# Ноль является признаком конца ввода и в дерево не попадает.
def read_seq():
    res = []
    for t in sys.stdin.read().split():
        v = int(t)
        if v == 0:
            break
        res.append(v)
    return res


# --- Построение двоичного дерева поиска ---
# Вершины храним в массивах: val — значения, L и R — индексы детей.
# cnt хранит число повторений ключа; -1 означает отсутствие ребёнка.
def build(seq):
    val, L, R, cnt = [], [], [], []
    # --- Вставка очередного ключа ---
    # Первый ключ становится корнем с индексом 0. Остальные ищут место от корня.
    # При совпадении ключа увеличиваем счётчик, не создавая новую вершину.
    for x in seq:
        if not val:
            val.append(x); L.append(-1); R.append(-1); cnt.append(1)
            continue
        cur = 0
        while True:
            if x == val[cur]:
                cnt[cur] += 1
                break
            # --- Выбор ветки и создание вершины ---
            # Меньший ключ ищем слева, больший — справа.
            # Если нужного ребёнка нет, создаём узел и привязываем его к родителю; иначе спускаемся дальше.
            nxt = L[cur] if x < val[cur] else R[cur]
            if nxt == -1:
                val.append(x); L.append(-1); R.append(-1); cnt.append(1)
                if x < val[cur]:
                    L[cur] = len(val) - 1
                else:
                    R[cur] = len(val) - 1
                break
            cur = nxt
    return val, L, R, cnt


# --- Симметричный обход дерева ---
# В стек откладываем вершины при спуске по левой ветке; затем извлекаем вершину и идём вправо.
# Так получаем индексы всех узлов в порядке возрастания ключей без рекурсии.
def inorder(L, R):
    res, st = [], []
    cur = 0 if L else -1
    while st or cur != -1:
        while cur != -1:
            st.append(cur)
            cur = L[cur]
        cur = st.pop()
        res.append(cur)
        cur = R[cur]
    return res

val, L, R, cnt = build(read_seq())
# --- Подсчёт высоты ---
# Сначала cur содержит корень, затем на каждой итерации — все вершины одного уровня.
# Собираем их детей в nxt, увеличиваем число уровней и переходим ниже; пустое дерево имеет высоту 0.
levels = 0
cur = [0] if L else []
while cur:
    levels += 1
    nxt = []
    for u in cur:
        if L[u] != -1: nxt.append(L[u])
        if R[u] != -1: nxt.append(R[u])
    cur = nxt
print(levels)
