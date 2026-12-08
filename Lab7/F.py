import sys


def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    n, start, finish = next(data), next(data) - 1, next(data) - 1
    infinity = float('inf')
    distances = [
        [weight if weight >= 0 else infinity for weight in (next(data) for _ in range(n))]
        for _ in range(n)
    ]

    # Флойд по очереди разрешает каждую вершину k как промежуточную.
    for k, via in enumerate(distances):
        for row in distances:
            to_k = row[k]
            for j, from_k in enumerate(via):
                # Сравниваем текущий путь с маршрутом до k и дальше до j.
                candidate = to_k + from_k
                if candidate < row[j]:
                    row[j] = candidate

    answer = distances[start][finish]
    print(-1 if answer == infinity else answer)


if __name__ == "__main__":
    main()
