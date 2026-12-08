import sys


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(data)
    distances = [[next(data) for _ in range(n)] for _ in range(n)]

    # Флойд проверяет для каждой пары, выгодно ли пройти через k.
    for k, via in enumerate(distances):
        for row in distances:
            to_k = row[k]
            for j, from_k in enumerate(via):
                candidate = to_k + from_k
                if candidate < row[j]:
                    row[j] = candidate

    # Отрицательное расстояние из вершины в себя означает отрицательный цикл.
    if any(row[i] < 0 for i, row in enumerate(distances)):
        print(-1)
        return
    print(min(
        (distance for i, row in enumerate(distances)
         for j, distance in enumerate(row) if i != j),
        default=-1,
    ))


if __name__ == "__main__":
    main()
