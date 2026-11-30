# Gincana
# OBI 2011 · Fase 2 · Júnior — https://neps.academy/br/exercise/309
# Tópico: Componentes Conexas

n, m = map(int, input().split())

adj = []

for _ in range(n+1):
    adj.append(set())

for _ in range(m):
    i, j = map(int, input().split())
    adj[i].add(j)
    adj[j].add(i)

alunos_contabilizados = [False] * (n+1)

grupos = 0
for aluno in range(1, n+1):
    if not alunos_contabilizados[aluno]:
        grupos += 1

        pilha = [aluno]
        alunos_contabilizados[aluno] = True
        while pilha:
            v = pilha.pop()
            for u in adj[v]:
                if not alunos_contabilizados[u]:
                    alunos_contabilizados[u] = True
                    pilha.append(u)

print(grupos)
