# Toca do Saci
# OBI 2016 · Fase 1 · Nível 2 — https://neps.academy/br/exercise/57
# Tópico: Grid / BFS

from collections import deque

n, m = map(int, input().split())

mapa = []
for _ in range(n):
    linha = list(map(int, input().split()))
    mapa.append(linha)

for i in range(n):
    for j in range(m):
        if mapa[i][j] == 2:
            inicio = (i, j)
        elif mapa[i][j] == 3:
            fim = (i, j)

dir = [(-1, 0), (1, 0), (0, -1), (0, 1)]

caderninho = {}
caderninho[inicio] = 0

fila = deque([inicio])

while fila:
    l, c = fila.popleft()
    if (l, c) == fim:
        break

    for dl, dc in dir:
        nl, nc = l + dl, c + dc

        if 0 <= nl < n and 0 <= nc < m \
        and (nl, nc) not in caderninho \
        and mapa[nl][nc] != 0:
            caderninho[(nl, nc)] = caderninho[(l, c)] + 1
            fila.append((nl, nc))

print(caderninho[fim]+1)
