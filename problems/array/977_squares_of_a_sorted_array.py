"""
Problem: Squares of a sorted array
Source Leetcode 977
Algorithm: double pointer
Idea： 
Since nums is sorted, the largest squared value must come from either 
the leftmost or the rightmost element.
Use two pointers:
- pointer_1 starts from the left
- pointer_2 starts from the right

Compare the squares of nums[pointer_1] and nums[pointer_2].
Take the larger one and add it to the front of the result deque,
then move the corresponding pointer inward.

Continue until the two pointers cross.

Time Complexity: O(n) 
Space Complexity: O(n)
"""
from typing import List
from collections import deque

class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        pointer_1 = 0
        pointer_2 = len(nums) - 1
        new_nums = deque()
        while(pointer_1 <= pointer_2):
            if (pt2 := abs(nums[pointer_2] ** 2)) >= (pt1 := abs(nums[pointer_1] ** 2)):
                new_nums.appendleft(pt2)
                pointer_2 -= 1
            else:
                new_nums.appendleft(pt1)
                pointer_1 += 1
        return list(new_nums)

nums = [-4,-1,0,3,10]
solution = Solution().sortedSquares(nums)
print(solution)