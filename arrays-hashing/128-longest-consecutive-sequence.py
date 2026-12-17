# 128. Longest Consecutive Sequence
# https://leetcode.com/problems/longest-consecutive-sequence/
# Approach: put every number in a set for O(1) lookups. A number starts a
#           run only if n - 1 is NOT in the set. From each start, count up
#           while n + length is in the set. Keep the best with max().
#           Each number is counted once, so it stays O(n).
# Time: O(n)  Space: O(n)

from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0

        for n in seen:
            if n - 1 in seen:
                continue            # not the start of a run

            length = 1
            while n + length in seen:
                length += 1

            longest = max(longest, length)

        return longest
