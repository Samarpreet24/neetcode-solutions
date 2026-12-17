# 36. Valid Sudoku
# https://leetcode.com/problems/valid-sudoku/
# Approach: hash sets per group. Keep a set of seen digits for every row,
#           column and 3x3 box (box key = (r // 3, c // 3)). For each filled
#           square: if the digit is already in its row, column or box set,
#           the board is invalid; otherwise record it in all three.
#           defaultdict(set) creates an empty set the first time a key is used.
# Time: O(n^2) = 81 squares  Space: O(n^2)

import collections
from typing import List


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = collections.defaultdict(set)
        rows = collections.defaultdict(set)
        squares = collections.defaultdict(set)  # key = (r // 3, c // 3)

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                if (board[r][c] in rows[r] or
                    board[r][c] in cols[c] or
                    board[r][c] in squares[(r // 3, c // 3)]):
                    return False
                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                squares[(r // 3, c // 3)].add(board[r][c])
        return True
