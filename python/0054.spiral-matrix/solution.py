# Created by Diego Hernández Herrera at 2026/12/07 10:57
# leetgo: 1.4.18
# https://leetcode.com/problems/spiral-matrix/

from typing import *
from leetgo_py import *

# @lc code=begin

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        m = len(matrix) # Rows
        n = len(matrix[0]) # Columns

        answer = list()

        left = 0
        right = m
        top = 0
        bottom = n

        while left < right and top < bottom:
            for k in range(left, right):
                answer.append(matrix[k][top])
            top += 1

            for k in range(top, bottom):
                answer.append(matrix[right][k])
            right -= 1

            for k in range(right, left):
                answer.append(matrix[k][bottom])
            bottom -= 1

            for k in range(bottom, top):
                answer.append(matrix[left][k])
            left += 1

        return answer



# @lc code=end

if __name__ == "__main__":
    matrix: List[List[int]] = deserialize("List[List[int]]", read_line())
    ans = Solution().spiralOrder(matrix)
    print("\noutput:", serialize(ans, "integer[]"))
