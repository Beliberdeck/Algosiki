import sys
from bisect import bisect_left, insort

# числа храним небольшими отсортированными кусками, отдельно держим максимум каждого
# после запроса поиска следующее добавляемое число считаем по модулю 10^9
MOD = 10 ** 9
MAXB = 1000

data = sys.stdin.buffer.read().split()
n = int(data[0])

buckets = []
maxes = []


# бинарным поиском находим нужный блок, потом место внутри него
# если число уже есть ничего не делаем, если нет вставляем его на нужную позицию
def add(x):
    if not buckets:
        buckets.append([x])
        maxes.append(x)
        return
    i = bisect_left(maxes, x)
    if i == len(buckets):
        i -= 1
    b = buckets[i]
    j = bisect_left(b, x)
    if j < len(b) and b[j] == x:
        return
    b.insert(j, x)
    maxes[i] = b[-1]
    # если в блоке стало слишком много чисел, делим его на две части
    # обновляем максимумы чтобы поиск блоков продолжал работать
    if len(b) > MAXB:
        half = len(b) // 2
        nb = b[half:]
        del b[half:]
        buckets.insert(i + 1, nb)
        maxes[i] = b[-1]
        maxes.insert(i + 1, nb[-1])


# ищем первый блок в котором может быть число не меньше x
# внутри него бинарным поиском находим ответ, если блока нет возвращаем -1
def nxt(x):
    i = bisect_left(maxes, x)
    if i == len(buckets):
        return -1
    b = buckets[i]
    return b[bisect_left(b, x)]


# в y запоминаем ответ последнего поиска, а ещё смотрим какая команда была перед вставкой
# если перед ней был поиск, добавляем (v+y) mod 10^9, ответы на поиски выводим в конце
out = []
y = 0
last_query = False
pos = 1
for _ in range(n):
    op = data[pos]
    v = int(data[pos + 1])
    pos += 2
    if op == b"+":
        add((v + y) % MOD if last_query else v)
        last_query = False
    else:
        y = nxt(v)
        out.append(y)
        last_query = True
print("\n".join(map(str, out)))
