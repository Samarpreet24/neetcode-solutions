# 238. Product of Array Except Self
# https://leetcode.com/problems/product-of-array-except-self/
# Approach: prefix products (left pass) x suffix products (right pass).
#           left[i]  = product of everything before i
#           right[i] = product of everything after i
#           answer[i] = left[i] * right[i]  (no division needed, works with zeros)
# Time: O(n)  Space: O(n)

from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n
        left = [1] * n
        right = [1] * n

        for i in range(1, n):
            left[i] = left[i - 1] * nums[i - 1]
        for i in range(n - 2, -1, -1):
            right[i] = right[i + 1] * nums[i + 1]
        for i in range(n):
            res[i] = left[i] * right[i]
        return res


# First attempt: brute force (correct, but Time Limit Exceeded on large inputs)
# Time: O(n^2)  Space: O(1) extra
#
# def productExceptSelf(self, nums):
#     res = []
#     for i in range(len(nums)):
#         product = 1                  # reset for every position
#         for j in range(len(nums)):
#             if j != i:
#                 product *= nums[j]
#         res.append(product)
#     return res
