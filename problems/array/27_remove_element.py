"""
Problem: Remove Element
Source Leetcode 27
Algorithm: Two Pointers
Idea： 
Use a fast pointer to scan through the array and a slow pointer to track
the position where the next element that is not equal to val should be placed.

If nums[fast] != val:
    - Copy nums[fast] to nums[slow]
    - Move slow forward

The fast pointer moves forward on every iteration.
After the traversal, slow is the number of elements not equal to val,
so it is also the new length of the array.

Time Complexity: O(n)
Space Complexity: O(1)
"""
from typing import List


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # double pointer
        # fast pointer - look for val
        # slow pointer - a spot one time
        slow_pointer = 0
        fast_pointer = 0

        while fast_pointer < len(nums):
            if nums[fast_pointer] != val:
                nums[slow_pointer] = nums[fast_pointer]
                slow_pointer += 1
                fast_pointer += 1
            else:
                fast_pointer += 1
        return slow_pointer

nums = [3, 3, 2, 4, 5]
val = 3
result = Solution().removeElement(nums, val)
print(result)
print(nums[:result])
print(nums)
