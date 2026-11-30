# 46. Permutations
# https://leetcode.com/problems/permutations/
# Topic: Backtracking

class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        results = []

        def bt(i, path):
            if i == len(nums):
                results.append(path[:])
                return

            for x in nums:
                if x not in path:
                    path.append(x)
                    bt(i + 1, path)
                    path.pop()

        bt(0,  [])

        return results
