import sys

# считываем количество вершин и рёбер
# каждое ребро задано двумя номерами вершин
numbers = sys.stdin.read().split()
n = int(numbers[0])                     
m = int(numbers[1])                     

# петли сразу пропускаем, а номера концов ребра записываем от меньшего к большему
# так пары (a,b) и (b,a) будут одинаковыми и set уберёт повторы
unique_edges = set()                    
for i in range(m):
    first_konets = int(numbers[2 + 2 * i])         
    second_konets = int(numbers[3 + 2 * i])         
    if first_konets != second_konets:                          
        unique_edges.add((min(first_konets, second_konets), max(first_konets, second_konets)))

# в полном графе каждая вершина соединена со всеми остальными
# считаем сколько всего должно быть разных рёбер по формуле n*(n-1)/2 и сравниваем
needed = n * (n - 1) // 2               
print("YES" if len(unique_edges) == needed else "NO")