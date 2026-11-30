# Costa
# OBI 2012 · Fase 2 · Nível 1 — https://neps.academy/br/exercise/329
# Tópico: Grid

n, m = map(int, input().split())
matriz = []

for _ in range(n):
    matriz.append(input().strip())

c = 0
for i in range(n):
    for j in range(m):
        if matriz[i][j] == '#':
            if i == 0 or i == n - 1 or j == 0 or j == m - 1:
                c += 1
            elif matriz[i-1][j] == '.' or matriz[i+1][j] == '.' or matriz[i][j-1] == '.' or matriz[i][j+1] == '.':
                c += 1

print(c)
