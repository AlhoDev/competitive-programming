# Troco
# OBI 2013 · Fase 2 · Nível 1 — https://neps.academy/br/exercise/509
# Tópico: DP (Subset Sum)

v, m = map(int, input().split())
moedas = list(map(int, input().split()))

dp = [False] * (v + 1)
dp[0] = True

for curr in moedas:
    if curr > v:
        continue

    for j in range(v, curr - 1, -1):
        if dp[j - curr]:
            dp[j] = True

    if dp[v]:
        break

print('S' if dp[v] else 'N')
