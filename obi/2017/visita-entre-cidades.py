# Visita entre cidades
# OBI 2017 · Fase 3 · Nível 1 — https://neps.academy/br/exercise/38
# Tópico: DFS com peso

n, a, b = map(int, input().split())

adj = []
for _ in range(n+1):
    adj.append([])

for _ in range(1, n):
    p, q, d = map(int, input().split())
    adj[p].append((q, d))
    adj[q].append((p, d))

cidades_visitadas = [False] * (n+1)
cidades_visitadas[a] = True
pilha = [(a, 0)]

while pilha:
    cidade_atual, dist  = pilha.pop()
    if cidade_atual == b:
        print(dist)
    for vizinho, peso in adj[cidade_atual]:
        if not cidades_visitadas[vizinho]:
            cidades_visitadas[vizinho] = True
            pilha.append((vizinho, dist+peso))
