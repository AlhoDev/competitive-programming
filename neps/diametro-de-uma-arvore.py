# Diâmetro de uma Árvore
# Neps Academy — https://neps.academy/br/exercise/4015
# Tópico: BFS (diâmetro de árvore)

from collections import deque

n = int(input())

adj = []

for _ in range(n+1):
    adj.append([])

for _ in range(n-1):
    a, b = map(int, input().split())
    adj[a].append(b)
    adj[b].append(a)

#achar ponta 1

dist1 = [-1] * (n+1)
dist1[1] = 0

fila = deque([1])
parents1 = [0] * (n+1)

while fila:
    atual = fila.popleft()
    for vizinho in adj[atual]:
        if dist1[vizinho] == -1:
            dist1[vizinho] = dist1[atual] + 1
            fila.append(vizinho)
            parents1[vizinho] = atual

ponta = 1
for i in range(1, n+1):
    if dist1[i] > dist1[ponta]:
        ponta = i

dist2 = [-1] * (n+1)
dist2[ponta] = 0
fila2 = deque([ponta])

while fila2:
    atual2 = fila2.popleft()
    for vizinho in adj[atual2]:
        if dist2[vizinho] == -1:
            dist2[vizinho] = dist2[atual2] + 1
            fila2.append(vizinho)

ponta2 = ponta

for i in range(1, n+1):
    if dist2[i] > dist2[ponta2]:
        ponta2 =  i

print(dist2[ponta2])
