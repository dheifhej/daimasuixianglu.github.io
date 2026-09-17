"""
Problem: Binary Search
Source Leetcode 704
Algorithm: Binary Search (closed interval [left, right])
Idea： 
Keep the search range as [left, right], where both boundaries
are possible positions of target.

While left <= right:
- Calculate mid.
- If nums[mid] == target, return mid.
- If target < nums[mid], exclude mid and search [left, mid - 1].
- If target > nums[mid], exclude mid and search [mid + 1, right].

When left > right, the interval is empty, so target does not exist.

Time Complexity: O(logn) because each comparison eliminates about half of the remaining search interval
Space Complexity: O(1)
"""
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        
        # 在while的循环中坚持对区间的定义
        while (left <= right):
            mid = left + (right - left)//2

            if target < nums[mid]:
                right = mid - 1
            elif target > nums[mid]:
                left = mid + 1
            else:
                return mid


        return -1
