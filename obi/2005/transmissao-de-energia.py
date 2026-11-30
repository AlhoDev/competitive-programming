# Transmissão de Energia
# OBI 2005 · Nível 2 — https://neps.academy/br/exercise/626
# Tópico: Grafos (conectividade)

teste = 1
while True:
    e, l = map(int, input().split())
    if e == 0 and l == 0:
        break

    adj = []
    for _ in range(e+1):
        adj.append(set())

    for _ in range(l):
        x, y = map(int, input().split())
        adj[x].add(y)
        adj[y].add(x)

    visitados = [False] * (e+1)

    pilha = [1]
    visitados[0] = True

    while pilha:
        atual = pilha.pop()
        for vizinho in adj[atual]:
            if not visitados[vizinho]:
                visitados[vizinho] = True
                pilha.append(vizinho)

    print(f'Teste {teste}')
    if all(visitados):
        print('normal')
    else:
        print('falha')
    print()
    teste += 1
