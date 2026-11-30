# Ônibus
# OBI 2017 · Fase 3 · Júnior — https://neps.academy/br/exercise/36
# Tópico: BFS (árvore)

from collections import deque

n, origem, destino = map(int, input().split())

adj = []

for _ in range(n+1):
    adj.append([])

for _ in range(n-1):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)

dist = [-1] * (n+1)
dist[origem] = 0

fila = deque([origem])

while fila:
    atual = fila.popleft()
    for vizinho in adj[atual]:
        if dist[vizinho] == -1:
            dist[vizinho] = dist[atual] + 1
            fila.append(vizinho)

print(dist[destino])
