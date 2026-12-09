import sys
from bisect import bisect_left, insort

# По условию после поиска преобразуем следующий добавляемый ключ по модулю.
MOD = 10 ** 9
MAXB = 1000  # максимальный размер блока

data = sys.stdin.buffer.read().split()
n = int(data[0])

# список блоков, внутри каждого числа отсортированы (так быстрее чем одно дерево)
buckets = []   # отсортированные блоки
maxes = []     # максимум каждого блока


# Вставляем ключ в подходящий отсортированный блок без дубликатов.
def add(x):
    if not buckets:
        buckets.append([x])
        maxes.append(x)
        return
    # двумя бинарными поисками находим сначала блок, потом место в нём
    # Бинарным поиском выбираем первый блок с максимумом не меньше x.
    i = bisect_left(maxes, x)
    if i == len(buckets):
        i -= 1
    b = buckets[i]
    # Ищем позицию вставки внутри блока.
    j = bisect_left(b, x)
    if j < len(b) and b[j] == x:
        return
    # Вставка в найденное место сохраняет порядок.
    b.insert(j, x)
    maxes[i] = b[-1]
    # блок стал слишком большой - пополам
    if len(b) > MAXB:
        # Разделение большого блока ограничивает стоимость вставок и сдвигов.
        half = len(b) // 2
        nb = b[half:]
        del b[half:]
        buckets.insert(i + 1, nb)
        maxes[i] = b[-1]
        maxes.insert(i + 1, nb[-1])


# Ищем минимальный ключ, который больше либо равен x.
def nxt(x):
    # ищем первый блок, где максимум хотя бы x
    i = bisect_left(maxes, x)
    if i == len(buckets):
        return -1
    b = buckets[i]
    # Первая подходящая позиция внутри блока и есть ответ.
    return b[bisect_left(b, x)]


out = []
y = 0
# last_query - надо ли прибавлять y к числу
last_query = False
pos = 1
for _ in range(n):
    op = data[pos]
    v = int(data[pos + 1])
    pos += 2
    if op == b"+":
        # Если предыдущая команда была поиском, учитываем ответ y.
        add((v + y) % MOD if last_query else v)
        last_query = False
    else:
        # Сохраняем результат поиска для следующей возможной вставки.
        y = nxt(v)
        out.append(y)
        last_query = True
print("\n".join(map(str, out)))
