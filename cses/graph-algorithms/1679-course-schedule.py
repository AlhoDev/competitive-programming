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

if len(ordem) < n:
    print("IMPOSSIBLE")
else:
    print(*ordem)