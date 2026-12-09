import sys


# читаем числа пока не встретим ноль
# сам ноль в дерево не добавляем
def read_seq():
    res = []
    for t in sys.stdin.read().split():
        v = int(t)
        if v == 0:
            break
        res.append(v)
    return res


# дерево храним в массивах, val это сами числа, L и R это индексы детей
# в cnt записываем сколько раз встретилось число, -1 значит что ребёнка нет
def build(seq):
    val, L, R, cnt = [], [], [], []
    # первое число будет корнем, остальные начинаем искать от него
    # если такое число уже есть, просто увеличиваем его счётчик
    for x in seq:
        if not val:
            val.append(x); L.append(-1); R.append(-1); cnt.append(1)
            continue
        cur = 0
        while True:
            if x == val[cur]:
                cnt[cur] += 1
                break
            # если число меньше текущего идём налево, если больше направо
            # если там пусто добавляем новую вершину, иначе идём дальше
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


# спускаемся влево и складываем вершины в стек, потом достаём их и идём вправо
# так числа будут идти по возрастанию и рекурсия не нужна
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

# сначала записываем корень, потом его детей и так далее
# если потом идти по этому списку с конца, то дети будут обработаны раньше родителей
def bfs(L, R):
    order = [0] if L else []
    for u in order:
        if L[u] != -1: order.append(L[u])
        if R[u] != -1: order.append(R[u])
    return order



val, L, R, cnt = build(read_seq())
# считаем высоты снизу вверх, высоты детей к этому моменту уже известны
# если разница высот больше 1, дерево не сбалансировано
# иначе высота вершины это высота самого высокого ребёнка плюс 1
h = [0] * len(val)
ok = True
for u in reversed(bfs(L, R)):
    hl = h[L[u]] if L[u] != -1 else 0
    hr = h[R[u]] if R[u] != -1 else 0
    if abs(hl - hr) > 1:
        ok = False
        break
    h[u] = 1 + max(hl, hr)
print("YES" if ok else "NO")
