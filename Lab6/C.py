import sys

numbers = sys.stdin.read().split()
n = int(numbers[0])                     
m = int(numbers[1])                     

# Множество хранит каждую неориентированную пару один раз.
unique_edges = set()                    
for i in range(m):
    first_konets = int(numbers[2 + 2 * i])         
    second_konets = int(numbers[3 + 2 * i])         
    # петли пропускаем, а концы ребра кладём в одном порядке
    # Петли не соединяют разные вершины, игнорируем их.
    if first_konets != second_konets:                          
        # Упорядочиваем концы, чтобы (a,b) и (b,a) считались одинаковыми.
        unique_edges.add((min(first_konets, second_konets), max(first_konets, second_konets)))

# для полного графа нужно по ребру на каждую пару вершин
# В полном графе n(n-1)/2 рёбер между различными вершинами.
needed = n * (n - 1) // 2               
print("YES" if len(unique_edges) == needed else "NO")