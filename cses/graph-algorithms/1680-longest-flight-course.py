from collections import deque

n, m = map(int, input().split())

grau = [0 for i in range(n+1)]
adj = [[] for _ in range(n+1)]

for _ in range(m):
    a, b = map(int, input().split())
    grau[b] += 1
    adj[a].append(b)


fila = deque([])

for i in range(1, n + 1):
    if grau[i] == 0:
        fila.append(i)

ordem = []

while fila:
    atual = fila.popleft()
    ordem.append(atual)
    for dest in adj[atual]:
        grau[dest] -= 1
        if grau[dest] == 0:
            fila.append(dest)

INF = float('inf')

pai = [i for i in range(n+1)]
dp = [-INF] * (n+1)
dp[1] = 1

for i in range(len(ordem)):
    u = ordem[i]
    for v in adj[u]:
        if dp[u] + 1 > dp[v]:
            dp[v] = dp[u] + 1
            pai[v] = u
            
if dp[n] == -INF:
    print("IMPOSSIBLE")
else:
    rota = []
    atual = n
    while atual != 1:
        rota.append(atual)
        atual = pai[atual]
    rota.append(1)
    rota.reverse()

    print(dp[n])
    print(*rota)