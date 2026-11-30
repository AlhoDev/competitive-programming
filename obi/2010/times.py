# Times
# OBI 2010 · Fase 1 · Nível 1 — https://neps.academy/br/exercise/253
# Tópico: Heap / Ordenação

import heapq

n, t = map(int, input().split())

times = []
for _ in range(t + 1):
    times.append([])

prioridades = []

for i in range(n):
    entrada = input().split()
    nome = entrada[0]
    habilidade = int(entrada[1])
    heapq.heappush(prioridades, (-habilidade, nome))

ind_time = 1
for i in range(n):
    hab, nome = heapq.heappop(prioridades)
    times[ind_time].append(nome)
    ind_time += 1
    if ind_time > t:
        ind_time = 1

for i in range(1, t + 1):
    times[i].sort()
    print(f"Time {i}")
    for jogador in times[i]:
        print(jogador)
    print()
