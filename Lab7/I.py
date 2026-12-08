import sys


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, m = next(data), next(data)
    infinity = float('inf')
    distances = [[infinity] * n for _ in range(n)]
    for i, row in enumerate(distances):
        row[i] = 0
    for _ in range(m):
        u, v, length = next(data) - 1, next(data) - 1, next(data)
        if length < distances[u][v]:
            distances[u][v] = distances[v][u] = length

    for k, via in enumerate(distances):
        for row in distances:
            to_k = row[k]
            for j, from_k in enumerate(via):
                candidate = to_k + from_k
                if candidate < row[j]:
                    row[j] = candidate

    best = min(range(n), key=lambda building: max(distances[building]))
    print(best + 1)


if __name__ == "__main__":
    main()
