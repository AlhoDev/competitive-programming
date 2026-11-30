# 322. Coin Change
# https://leetcode.com/problems/coin-change/
# Topic: Dynamic Programming (Unbounded Knapsack)

class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        INF = float('inf')
        n = len(coins)
        dp = [[INF] * (amount + 1) for _ in range(n + 1)]

        for i in range(n + 1):
            dp[i][0] = 0

        for i in range(1, n + 1):
            coin = coins[i-1]
            for v in range(1, amount + 1):
                dp[i][v] = dp[i-1][v]

                if v >= coin:
                    dp[i][v] = min(dp[i-1][v], 1 + dp[i][v - coin])

        return dp[n][amount] if dp[i][amount] != INF else -1
