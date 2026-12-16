# Принимает списки соседей, номер вершины и отметки. Меняет byli, ничего не возвращает.
def dfs(graf, versh, byli):
    byli[versh] = True
    for sosed in graf[versh]:
        if not byli[sosed]:
            dfs(graf, sosed, byli)


def main():
    vershin, reber = map(int, input().split())
    graf = [[] for _ in range(vershin + 1)]
    for _ in range(reber):
        a, b = map(int, input().split())
        # дорога в обе стороны, поэтому записываем обоих соседей
        graf[a].append(b)
        graf[b].append(a)

    # у дерева на одно ребро меньше, чем вершин
    if reber != vershin - 1:
        print("NO")
        return

    # проверяем, что из первой вершины дошли до всех остальных
    byli = [False] * (vershin + 1)
    dfs(graf, 1, byli)
    if sum(byli) == vershin:
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    main()
