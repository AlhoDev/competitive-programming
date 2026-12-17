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

T = 2 * (n + 1)
heap = [2]

while heap:
    custo_acumulado, estado = divmod(heapq.heappop(heap), T)
    atual, usou = divmod(estado, 2)
    if custo_acumulado > dist[atual][usou]:
        continue

    for destino, peso in adj[atual]:
        if usou == 1:
            novo = custo_acumulado + peso
            if novo < dist[destino][1]:
                dist[destino][1] = novo
                heapq.heappush(heap, novo * T + destino * 2 + 1)

        elif usou == 0:
            novo = custo_acumulado + (peso//2)
            if novo < dist[destino][1]:
                dist[destino][1] = novo
                heapq.heappush(heap, novo * T + destino * 2 + 1)

            novo = custo_acumulado + peso
            if novo < dist[destino][0]:
                dist[destino][0] = novo
                heapq.heappush(heap, novo * T + destino * 2)

print(dist[n][1])