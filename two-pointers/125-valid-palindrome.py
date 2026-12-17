# 125. Valid Palindrome
# https://leetcode.com/problems/valid-palindrome/
# Approach: clean the string (keep only letters/digits, lowercase), then
#           compare it with its reverse. s[::-1] reverses a string.
# Time: O(n)  Space: O(n) (cleaned copy + reversed copy)
# TODO: two-pointer version for O(1) space

from typing import List


class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(i.lower() for i in s if i.isalnum())
        flipped = str()

        for i in s[::-1]:
            flipped += i

        if s == flipped:
            return True
        else:
            return False


# Shorter version of the same idea:
#     s = "".join(c.lower() for c in s if c.isalnum())
#     return s == s[::-1]
