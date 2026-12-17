# 167. Two Sum II - Input Array Is Sorted
# https://neetcode.io/problems/two-integer-sum-ii
#
# Approach: two pointers. The array is sorted, so start one pointer at each end.
# If the sum is too big, move right left (smaller number); if too small, move
# left right (bigger number); if equal, return the 1-indexed positions.
# Every pass either moves a pointer or returns, so the loop always ends.
#
# Time: O(n)   Space: O(1)

from typing import List


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]
            if total > target:
                right -= 1
            elif total < target:
                left += 1
            else:
                return [left + 1, right + 1]
