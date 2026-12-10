# 271. Encode and Decode Strings
# https://neetcode.io/problems/string-encode-and-decode
# Approach: length-prefix encoding. Each string becomes "<length>#<string>".
#           Decode with two pointers: scan j to the '#', parse the length,
#           slice exactly that many characters, then jump i past them.
#           Works even if strings contain '#' or digits, since the payload is never searched.
# Time: O(m) for encode and decode (m = total characters)  Space: O(m + n)

from typing import List


class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            res.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length
        return res
