# 347. Top K Frequent Elements
# https://leetcode.com/problems/top-k-frequent-elements/
# Approach: count with a dict, then bucket sort where index = frequency;
#           walk buckets from high to low until k numbers collected
# Time: O(n)  Space: O(n)

from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for _ in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        for n, c in count.items():
            freq[c].append(n)

        res = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
