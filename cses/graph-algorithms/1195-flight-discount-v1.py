import heapq
import sys
input = sys.stdin.readline

n, m = map(int, input().split())

adj = [[] for _ in range(n+1)]
for _ in range(m):
    a, b, c = map(int, input().split())
    adj[a].append((b, c))

INF = float('inf')

dist = [[INF] * 2 for _ in range(n+1)]
dist[1][0] = 0

heap = [(0, 1, 0)]

while heap:
    custo_acumulado, atual, usou = heapq.heappop(heap)
    if custo_acumulado > dist[atual][usou]:
        continue

    for destino, peso in adj[atual]:
        if usou == 1:
            novo = custo_acumulado + peso
            if novo < dist[destino][usou]:
                dist[destino][usou] = novo
                heapq.heappush(heap, (novo, destino, usou))

        elif usou == 0:
            novo = custo_acumulado + (peso//2)
            if novo < dist[destino][1]:
                dist[destino][1] = novo
                heapq.heappush(heap, (novo, destino, 1))

            novo = custo_acumulado + peso
            if novo < dist[destino][usou]:
                dist[destino][usou] = novo
                heapq.heappush(heap, (novo, destino, 0))
                
print(dist[n][1])
            