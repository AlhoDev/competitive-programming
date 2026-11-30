# Tá Ligado?
# Neps Academy — https://neps.academy/br/exercise/289
# Tópico: Grafos (lista de adjacência)

n, m = map(int, input().split())

adj = []

for _ in range(n+1):
    adj.append(set())

for i in range(1, m+1):
    t, a, b = map(int, input().split())
    if t == 0:
        if a not in adj[b]:
            print(0)
        else:
            print(1)
    elif t == 1:
        adj[a].add(b)
        adj[b].add(a)
