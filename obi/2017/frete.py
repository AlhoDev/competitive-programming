# Frete
# OBI 2017 · Fase 2 · Nível 2, Sênior — https://neps.academy/br/exercise/28
# Tópico: Dijkstra

import heapq

n, m = map(int, input().split())

adj = []

for _ in range(n+1):
    adj.append([])

for _ in range(m):
    u, v, p = map(int, input().split())
    adj[u].append((v, p))
    adj[v].append((u, p))

inf = float('inf')

dist = [inf] * (n+1)
dist[1] = 0

heap = [(0, 1)]

while heap:
    p, u = heapq.heappop(heap)
    if p > dist[u]:
        continue
    for vizinho, peso in adj[u]:
        novo_custo = dist[u] + peso
        if novo_custo < dist[vizinho]:
            dist[vizinho] = novo_custo
            heapq.heappush(heap, (dist[vizinho], vizinho))

print(dist[n])
