# Created by Diego Hernández Herrera at 2026/12/07 09:36
# leetgo: 1.4.18
# https://leetcode.com/problems/longest-substring-without-repeating-characters/

from typing import *
from leetgo_py import *

from collections import defaultdict

# @lc code=begin

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        answer: int = 0
        i = -1

        last = {}

        for j, ch in enumerate(s):
            if ch in last and last[ch] > i:
                i = last[ch]

            answer = max(answer, j - i)

            last[ch] = j

        return answer








# @lc code=end

if __name__ == "__main__":
    s: str = deserialize("str", read_line())
    ans = Solution().lengthOfLongestSubstring(s)
    print("\noutput:", serialize(ans, "integer"))
