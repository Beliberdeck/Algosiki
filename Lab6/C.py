import sys

# --- Ввод графа ---
# Получаем число вершин и рёбер.
# Каждое ребро представлено парой номеров его концов.
numbers = sys.stdin.read().split()
n = int(numbers[0])                     
m = int(numbers[1])                     

# --- Учёт рёбер ---
# Петли пропускаем, концы каждого ребра упорядочиваем по возрастанию.
# Множество автоматически исключает дубликаты и обратные пары.
unique_edges = set()                    
for i in range(m):
    first_konets = int(numbers[2 + 2 * i])         
    second_konets = int(numbers[3 + 2 * i])         
    if first_konets != second_konets:                          
        unique_edges.add((min(first_konets, second_konets), max(first_konets, second_konets)))

# --- Проверка полноты ---
# В полном графе соединены все пары различных вершин: требуется n(n-1)/2 рёбер.
# Сравниваем это число с количеством уникальных рёбер.
needed = n * (n - 1) // 2               
print("YES" if len(unique_edges) == needed else "NO")