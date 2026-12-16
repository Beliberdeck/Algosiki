from collections import deque
from sys import stdin


# Принимает размер доски и две клетки. Возвращает кратчайший маршрут коня.
def bfs(razmer, nach, kon):
    hody = [(1, 2), (2, 1), (-1, 2), (-2, 1),
            (1, -2), (2, -1), (-1, -2), (-2, -1)]
    ochered = deque([nach])
    # ключ — клетка, значение — откуда в неё пришли
    pred = {nach: None}
    while ochered:
        x, y = ochered.popleft()
        if (x, y) == kon:
            break

        for dx, dy in hody:
            a = x + dx
            b = y + dy
            if 1 <= a <= razmer and 1 <= b <= razmer:
                if (a, b) not in pred:
                    pred[(a, b)] = (x, y)
                    ochered.append((a, b))

    # идём назад до старта, у него предшественника нет
    put = []
    kletka = kon
    while kletka is not None:
        put.append(kletka)
        kletka = pred[kletka]
    put.reverse()
    return put


def main():
    razmer, x1, y1, x2, y2 = map(int, stdin.read().split())
    put = bfs(razmer, (x1, y1), (x2, y2))
    # между тремя клетками всего два хода
    print(len(put) - 1)
    for x, y in put:
        print(x, y)


if __name__ == "__main__":
    main()
