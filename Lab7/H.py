import sys


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(data)
    reachable = [[next(data) for _ in range(n)] for _ in range(n)]
    # В алгоритме Уоршелла k — новая разрешённая промежуточная вершина.
    for k, via in enumerate(reachable):
        for row in reachable:
            # Если из текущей вершины можно попасть в k, доступны и все цели из k.
            if row[k]:
                for j, value in enumerate(via):
                    row[j] |= value

    for row in reachable:
        print(*row)


if __name__ == "__main__":
    main()
