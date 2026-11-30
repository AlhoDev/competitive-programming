# Famílias de Troia
# OBI 2013 · Fase 2 · Nível 2 — https://neps.academy/br/exercise/512
# Tópico: Componentes Conexas

n, m = map(int, input().split())

adj = []

for _ in range(n+1):
    adj.append(set())

for _ in range(m):
    a, b = map(int, input().split())
    adj[a].add(b)
    adj[b].add(a)

parentes_contabilizados = [False] * (n+1)

familias = 0

for i in range(1, n+1):
    if not parentes_contabilizados[i]:
        familias += 1

        pilha = [i]
        parentes_contabilizados[i] = True
        while pilha:
            ultimo = pilha.pop()
            for vizinho in adj[ultimo]:
                if not parentes_contabilizados[vizinho]:
                    parentes_contabilizados[vizinho] = True
                    pilha.append(vizinho)

print(familias)
