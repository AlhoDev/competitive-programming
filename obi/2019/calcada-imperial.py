# Calçada Imperial
# OBI 2019 · Fase 1 · Nível 2, Sênior — https://neps.academy/br/exercise/467
# Tópico: DP

n = int(input())

seq = []
for _ in range(n):
    seq.append(int(input()))

dp = [[0] * (n+1) for _ in range(n+1)]

resp = 1
for x in seq:
    for y in range(1, n + 1):
        if x == y:
            continue

        dp[x][y] = dp[y][x] + 1

        resp = max(resp, dp[x][y])

print(resp)
