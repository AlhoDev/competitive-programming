# Building Roads
# CSES — https://cses.fi/problemset/task/1666
# Tópico: Grafos (DFS / Componentes Conexas)

n, m = map(int, input().split())

adj = []

for _ in range(n+1):
    adj.append(set())

for _ in range(m):
    a, b = map(int, input().split())
    adj[a].add(b)
    adj[b].add(a)

estradas_visiadas = [False] * (n+1)
representates = []

for estrada in range(1, n+1):
    if not estradas_visiadas[estrada]:
        representates.append(estrada)

        pilha = [estrada]
        estradas_visiadas[estrada] = True
        while pilha:
            atual = pilha.pop()
            for vizinho in adj[atual]:
                if not estradas_visiadas[vizinho]:
                    estradas_visiadas[vizinho] = True
                    pilha.append(vizinho)

qnt_estradas = (len(representates)) - 1
print(qnt_estradas)

for i in range(qnt_estradas):
    print(f'{representates[i]} {representates[i+1]}')
