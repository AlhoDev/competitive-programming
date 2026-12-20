from collections import deque

n, m = map(int, input().split())

matriz = [[]]

for _ in range(n):
    linha = list(map(int, input().split()))
    matriz.append(linha)

finais = []
for i in range(1, n+1):
    for j in range(m):
        if matriz[i][j] == 3:
            inicio = (i, j)
        elif matriz[i][j] == 0:
            final = (i, j)
            finais.append(final)


dist = {(inicio): 0}
fila = deque([(inicio)])
dirs = [(1, 0), (-1, 0), (0, -1), (0, 1)]

while fila:
    l, c = fila.popleft()

    if (l, c) in finais:
        break

    for dl, dc in dirs:
        nl, nc = l + dl, c + dc

        if 1 <= nl <= (n) and 0 <= nc < m and (nl, nc) not in dist and matriz[nl][nc] != 2:
            dist[(nl, nc)] = dist[(l, c)] + 1
            fila.append((nl, nc))

print(dist[(l, c)])