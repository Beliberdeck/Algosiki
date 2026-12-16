# Принимает матрицу, индекс вершины и отметки. Меняет byli, ничего не возвращает.
def dfs(graf, versh, byli):
    # отмечаем сразу, иначе сосед позовёт нас обратно
    byli[versh] = True
    for sosed in range(len(graf)):
        if graf[versh][sosed] == 1 and not byli[sosed]:
            dfs(graf, sosed, byli)


def main():
    vershin, nach = map(int, input().split())
    graf = []
    for _ in range(vershin):
        graf.append(list(map(int, input().split())))

    byli = [False] * vershin
    dfs(graf, nach - 1, byli)
    # True считается за 1, так что старт тоже попадёт в ответ
    print(sum(byli))


if __name__ == "__main__":
    main()
