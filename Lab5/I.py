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
            # такое число уже было, просто увеличиваем счетчик
            if x == val[cur]:
                cnt[cur] += 1
                break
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

# Обход по уровням позволяет затем обработать детей раньше родителей.
def bfs(L, R):
    order = [0] if L else []
    # order работает как очередь BFS: дописываем детей в конец и потом до них доходим
    for u in order:
        if L[u] != -1: order.append(L[u])
        if R[u] != -1: order.append(R[u])
    return order



val, L, R, cnt = build(read_seq())
# высоты считаем с конца (с самых нижних вершин)
# В h храним вычисленную высоту поддерева каждой вершины.
h = [0] * len(val)
ok = True
# Обратный порядок гарантирует, что высоты детей уже известны.
for u in reversed(bfs(L, R)):
    # Высота пустого поддерева равна 0.
    hl = h[L[u]] if L[u] != -1 else 0
    hr = h[R[u]] if R[u] != -1 else 0
    # разница высот больше 1 - значит не сбалансировано
    if abs(hl - hr) > 1:
        ok = False
        break
    # Высота равна единице плюс высота большего поддерева.
    h[u] = 1 + max(hl, hr)
print("YES" if ok else "NO")
