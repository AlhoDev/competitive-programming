# 33. Search in Rotated Sorted Array
# https://leetcode.com/problems/search-in-rotated-sorted-array/
# Topic: Binary Search

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        def binary_search(nums, left, right, target):
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    return mid
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return -1

        n = len(nums)
        left = 0
        right = n - 1

        pivot = -1
        while left <= right:
            mid = (left + right) // 2
            if mid + 1 < n and nums[mid] > nums[mid + 1]:
                pivot = mid + 1
                break

            if nums[mid] >= nums[0]:
                left = mid + 1
            else:
                right = mid - 1

        if pivot == -1:
            return binary_search(nums, 0, n - 1, target)

        if target >= nums[0]:
            return binary_search(nums, 0, pivot - 1, target)
        else:
            return binary_search(nums, pivot, n - 1, target)
