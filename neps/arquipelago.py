from collections import deque

n, m, drones = map(int, input().split())

matriz = [[]]

for _ in range(n):
    linha = list(input())
    matriz.append(linha)

visited = {}

def bfs(inicio):
    l_ini, c_ini = inicio

    fila = deque([(l_ini, c_ini)])
    dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    matriz[l_ini][c_ini] = '.'

    cells = 1
    while fila:
        l, c = fila.popleft()

        for dl, dc in dirs:
            nl, nc = l + dl, c + dc

            if 1 <= nl <= n and 0 <= nc < m and matriz[nl][nc] == '#':
                matriz[nl][nc] = '.'
                cells += 1
                fila.append((nl, nc))

    return cells

tamanhos = []

for i in range(1, n + 1):
    for j in range(m):
        if matriz[i][j] == '#':
            tam = bfs((i, j))
            tamanhos.append(tam)
t = len(tamanhos)

total = sum(tamanhos)
if drones > total:
    print("nao")

else:
    dp = [[0] * (drones + 1) for _ in range(t + 1)]

    for i in range(t + 1):
        dp[i][0] = True

    for i in range(1, t + 1):
        curr = tamanhos[i-1]
        for v in range(1, drones + 1):
            dp[i][v] = dp[i-1][v]

            if v >= curr and dp[i-1][v - curr]:
                dp[i][v] = True

    print("sim" if dp[t][drones] else "nao")