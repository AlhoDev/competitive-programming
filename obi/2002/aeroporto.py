# Aeroporto
# OBI 2002 — https://neps.academy/br/exercise/290
# Tópico: Grafos (grau)

teste = 1
while True:
    a, v = map(int, input().split())
    if a == 0 and v == 0:
        break

    adj = []
    for _ in range(a+1):
        adj.append(0)

    for _ in range(v):
        x, y = map(int, input().split())
        adj[x] += 1
        adj[y] += 1
    maximo = max(adj)
    print(f'Teste {teste}')
    for i in range(1, a+1):
        if adj[i] == maximo:
            print(i, end=" ")
    teste += 1
    print()
