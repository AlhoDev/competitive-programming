# 3946. Maximum Number of Items From Sale I
# https://leetcode.com/problems/maximum-number-of-items-from-sale-i/
# Topic: Dynamic Programming (Knapsack)

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        initial_gain = [1] * n

        for i in range(n):
            for j in range(n):
                if i != j and items[j][0] % items[i][0] == 0:
                    initial_gain[i] += 1

        dp = [[0] * (budget + 1) for _ in range(n+1)]

        for i in range(1, n + 1):
            price = items[i-1][1]
            for j in range(1, budget + 1):
                dp[i][j] = dp[i-1][j]
                if j >= price:
                    dp[i][j] = max(dp[i][j], dp[i-1][j - price] + initial_gain[i-1], dp[i][j - price] + 1)

        return dp[n][budget]
