# 77. Combinations
# https://leetcode.com/problems/combinations/
# Topic: Backtracking

class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        nums = [i for i in range(1, n+1)]
        result = []

        def bt(j, path):
            if len(path) == k:
                result.append(path[:])
                return
            elif j == n and len(path) < k:
                return

            path.append(nums[j])
            bt(j + 1, path)

            path.pop()
            bt(j + 1, path)

        bt(0, [])

        return result
