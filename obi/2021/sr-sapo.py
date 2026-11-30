# Sr. Sapo
# OBI 2021 · Fase 3 · Júnior, Nível 1 — https://neps.academy/br/exercise/1775
# Tópico: Grid / BFS

from collections import deque

n, m = map(int, input().split())
pedras = int(input())

matriz = []

for _ in range(m+1):
    inicial = [0]*(n+1)
    matriz.append(inicial)

for i in range(pedras):
    a, b = map(int, input().split())
    matriz[b][a] = 1

sapo_x, sapo_y = map(int, input().split())
namo_x, namo_y = map(int, input().split())

direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]

inicio = (sapo_y, sapo_x)
fim = (namo_y, namo_x)

vis = {inicio: True}
fila = deque([inicio])

possivel = False
while fila:
    l, c = fila.popleft()

    if (l, c) == fim:
        possivel = True
        break

    for dl, dc in direcoes:
        for i in range(1, 4):
            nl = l + dl * i
            nc = c + dc * i

            if 1 <= nl <= m and 1 <= nc <= n and matriz[nl][nc] == 1 and (nl, nc) not in vis:
                fila.append((nl, nc))
                vis[(nl, nc)] = True

if possivel:
    print('S')
else:
    print('N')
