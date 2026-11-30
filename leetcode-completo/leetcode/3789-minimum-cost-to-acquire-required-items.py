# 3789. Minimum Cost to Acquire Required Items
# https://leetcode.com/problems/minimum-cost-to-acquire-required-items/
# Topic: Math / Greedy

class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        compare = cost1 + cost2
        total = 0
        if compare <= costBoth:
            total += (cost1 * need1)
            total += (cost2 * need2)
        else:
            total += min(costBoth * max(need1, need2), costBoth * need1 + cost2 * abs(need1 - need2), costBoth * need2 + cost1 * abs(need1 - need2) )

        return total
