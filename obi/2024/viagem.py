#It is from OBI 2022, not 2024!

import heapq

v, n, m = map(int, input().split())

adj = [[] for _ in range(n+1)]

for _ in range(m):
    a, b, t, p = map(int, input().split())
    adj[a].append((b, t, p))
    adj[b].append((a, t, p))

x, y = map(int, input().split())

INF = float('inf')
dist = [[INF] * (v+1) for _ in range(n+1)]
dist[x][0] = 0

heap = [(0, x, 0)]

while heap:
    tempo_atual, ilha_atual, gasto_atual = heapq.heappop(heap)
    if tempo_atual > dist[ilha_atual][gasto_atual]:
        continue

    for destino, tempo, custo in adj[ilha_atual]:
        custo_novo = gasto_atual + custo
        if custo_novo <= v:
            tempo_novo = tempo + tempo_atual
            if tempo_novo < dist[destino][custo_novo]:
                dist[destino][custo_novo] = tempo_novo
                heapq.heappush(heap, (tempo_novo, destino, custo_novo))

resp = min(dist[y])

if resp == INF:
    print(-1)
else:
    print(resp)