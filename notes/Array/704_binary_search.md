"""
Problem: Binary Search
Source Leetcode 704
Algorithm: Binary Search open interval [left, right)
"""
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums)
        
        # 在while的循环中坚持对区间的定义
        while (left < right):
            mid = left + (right - left)//2

            if target < nums[mid]:
                right = mid
            elif target > nums[mid]:
                left = mid + 1
            else:
                return mid


        return -1