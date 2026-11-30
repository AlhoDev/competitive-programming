# Corredor
# OBI 2014 · Fase 2 · Nível 1 — https://neps.academy/br/exercise/306
# Tópico: DP (Kadane)

n = int(input())
vetor = list(map(int, input().split()))

dp = [float('-inf')] * n
dp[0] = vetor[0]

for i in range(1, n):
    if dp[i-1] > 0:
        dp[i] = dp[i-1] + vetor[i]
    elif dp[i-1] <= 0:
        dp[i] = vetor[i]

print(max(dp))
