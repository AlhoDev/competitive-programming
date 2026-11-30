# DP A - Frog 1
# AtCoder — https://atcoder.jp/contests/dp/tasks/dp_a
# Tópico: DP 1D

n = int(input())
heights = list(map(int, input().split()))
heights.insert(0,0)
dp = [0] * (n+1)

dp[0] = 0
dp[1] = 0
dp[2] = abs(heights[2] - heights[1])

for i in range(3, n + 1):
    dp[i] = min(dp[i-1] + abs(heights[i] - heights[i-1]), dp[i-2] + abs(heights[i-2] - heights[i]))

print(dp[n])
