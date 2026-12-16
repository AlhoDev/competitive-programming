n, k, T = map(int, input().split())

P = [0] + list(map(int, input().split()))
G = [0] + list(map(int, input().split()))

max_t = min(T, n * k)

pos = [0]
for i in range(1, n+1):
    if G[i] == 1:
        pos.append(i)


dp = [[[-1] * (max_t + 1) for _ in range(k + 1)] for _ in range(n+1)] 
dp[0][0][0] = 0

for i in range(1, n+1):
    for j in range(k+1):
        for t in range(max_t + 1):
            custo = abs(pos[j] - i)
            dp[i][j][t] = dp[i-1][j][t]
            if j > 0:
                if t >= custo and dp[i-1][j-1][t-custo] != -1:
                    dp[i][j][t] = max(dp[i][j][t], dp[i-1][j-1][t-custo] + P[i])

print(max(dp[n][k]))

