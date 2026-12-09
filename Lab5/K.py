import sys
from bisect import bisect_left, insort

# --- Параметры структуры ---
# После запроса поиска следующая вставка преобразуется по модулю 10^9.
# Числа храним в небольших отсортированных блоках, отдельно запоминаем максимумы блоков.
MOD = 10 ** 9
MAXB = 1000

data = sys.stdin.buffer.read().split()
n = int(data[0])

buckets = []
maxes = []


# --- Вставка в отсортированный блок ---
# Бинарным поиском по максимумам выбираем блок, затем ищем позицию внутри него.
# Если ключ уже существует, ничего не добавляем; иначе вставляем его с сохранением порядка.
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
    # --- Разделение большого блока ---
    # Если блок превысил лимит, делим его пополам и обновляем список максимумов.
    # Это уменьшает количество элементов, которые приходится сдвигать при дальнейших вставках.
    if len(b) > MAXB:
        half = len(b) // 2
        nb = b[half:]
        del b[half:]
        buckets.insert(i + 1, nb)
        maxes[i] = b[-1]
        maxes.insert(i + 1, nb[-1])


# --- Поиск ближайшего не меньшего ключа ---
# Находим первый блок, максимум которого не меньше x, затем первый подходящий ключ в нём.
# Если подходящих блоков нет, возвращаем -1.
def nxt(x):
    i = bisect_left(maxes, x)
    if i == len(buckets):
        return -1
    b = buckets[i]
    return b[bisect_left(b, x)]


# --- Выполнение запросов ---
# Запоминаем последний ответ y и признак предыдущего запроса поиска.
# Для вставки сразу после поиска применяем (v+y) mod 10^9; ответы поиска собираем для вывода.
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
