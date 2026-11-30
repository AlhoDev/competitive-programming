# 162. Find Peak Element
# https://leetcode.com/problems/find-peak-element/
# Topic: Binary Search

class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        left = 0
        right = len(nums) - 1

        if len(nums) > 1:
            if nums[0] > nums[1]:
                return 0
            elif nums[-1] > nums[-2]:
                return len(nums) - 1
        else:
            return 0

        while left <= right:
            middle = (left+right) // 2
            if  nums[middle - 1] < nums[middle] > nums[middle+1]:
                return middle

            elif nums[middle] <= nums[middle + 1]:
                left = middle + 1

            else:
                right = middle - 1
