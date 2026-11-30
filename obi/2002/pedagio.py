# Pedágio
# OBI 2002 — https://neps.academy/br/exercise/643
# Tópico: BFS

from collections import deque

teste = 1
while True:
    print()
    c, e, l, p = map(int, input().split())
    if c != 0 and e != 0 and l != 0 and p != 0:
        adj = []

        for _ in range(c + 1):
            adj.append(set())

        for _ in range(e):
            a, b = map(int, input().split())
            adj[a].add(b)
            adj[b].add(a)

        dist = [-1] * (c + 1)

        dist[l] = 0
        fila = deque([l])

        while fila:
            atual = fila.popleft()
            for vizinho in adj[atual]:
                if dist[vizinho] == -1:
                    dist[vizinho] = dist[atual] + 1
                    fila.append(vizinho)
        print(f"Teste {teste}")
        for i in range(len(dist)):
            if 1 <= dist[i] <= p:
                print(i, end=" ")
        teste += 1

    else:
        break
