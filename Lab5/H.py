import sys


# Считываем числа до первого нуля; сам ноль в дерево не входит.
def read_seq():
    res = []
    for t in sys.stdin.read().split():
        v = int(t)
        if v == 0:
            break
        res.append(v)
    return res


# Вставляем ключи в исходном порядке: от порядка вставки зависит форма дерева.
def build(seq):
    # дерево храним в масивах, L и R это номера детей (-1 если ребенка нет)
    # val — ключи, L и R — индексы детей, cnt — число повторений.
    val, L, R, cnt = [], [], [], []
    for x in seq:
        # Первый элемент становится корнем (индекс 0).
        if not val:
            val.append(x); L.append(-1); R.append(-1); cnt.append(1)
            continue
        # Поиск места для нового ключа начинаем с корня.
        cur = 0
        while True:
            if x == val[cur]:
                cnt[cur] += 1
                break
            # меньшие ключи ищем слева, большие справа
            # Меньшие ключи находятся слева, большие — справа.
            nxt = L[cur] if x < val[cur] else R[cur]
            # Свободное место найдено: создаём вершину и привязываем её к родителю.
            if nxt == -1:
                val.append(x); L.append(-1); R.append(-1); cnt.append(1)
                if x < val[cur]:
                    L[cur] = len(val) - 1
                else:
                    R[cur] = len(val) - 1
                break
            # Ребёнок уже есть, поэтому продолжаем спуск по выбранной ветке.
            cur = nxt
    return val, L, R, cnt


# Симметричный обход возвращает индексы в порядке возрастания ключей.
def inorder(L, R):
    # обход без рекурсии
    res, st = [], []
    cur = 0 if L else -1
    # Продолжаем, пока есть текущая вершина или отложенные вершины в стеке.
    while st or cur != -1:
        while cur != -1:
            # Запоминаем вершину, чтобы вернуться к ней после обхода левой ветки.
            st.append(cur)
            cur = L[cur]
        # Левая ветка закончилась, обрабатываем саму вершину.
        cur = st.pop()
        res.append(cur)
        # После текущей вершины переходим к правому поддереву.
        cur = R[cur]
    return res




val, L, R, cnt = build(read_seq())
# если ровно одна ссылка равна -1, у узла один ребёнок
# Ровно одна из ссылок на детей должна отсутствовать.
print("\n".join(str(val[u]) for u in inorder(L, R) if (L[u] == -1) != (R[u] == -1)))
