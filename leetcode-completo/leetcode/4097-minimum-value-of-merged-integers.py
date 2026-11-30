# 4097. Minimum Value of Merged Integers
# https://leetcode.com/problems/minimum-value-of-merged-integers/
# Topic: Implementation

class Solution:
    def minMergedInteger(self, nums: list[int]) -> int:
        nums1 = []
        n = len(nums)
        for i in range(n+1):
            if i % 2 == 0 and i < n:
                num1 = str(nums[i])
                num2 = str(nums[i+1])
                nums1.append(int(num1+num2))
        return int(min(nums1))
