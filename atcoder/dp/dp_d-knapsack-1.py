# DP D - Knapsack 1
# AtCoder — https://atcoder.jp/contests/dp/tasks/dp_d
# Tópico: DP (Mochila 0/1)

n, max_w = map(int, input().split())
weights = [-1] * n
values = [-1] * n 

for i in range(n):
    peso, valor = map(int, input().split())
    weights[i] = peso
    values[i] = valor

dp = [[0] * (max_w + 1) for _ in range(n + 1)]

dp[0][0] = 0

for i in range(1, n + 1):
    weight = weights[i - 1]
    value = values[i - 1]
    for w in range(1, max_w + 1):
        dp[i][w] = dp[i-1][w]

        if w >= weight:
            dp[i][w] = max(dp[i-1][w], dp[i-1][w - weight] + value)

print(dp[n][max_w])
