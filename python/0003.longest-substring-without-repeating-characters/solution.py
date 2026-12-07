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
        n = len(s)
        i = -1
        current_char = ''
        current_window = 0

        last_time_i_saw_this_char = defaultdict(int)

        for j in range(n):
            current_char = s[j]

            if current_char in last_time_i_saw_this_char and last_time_i_saw_this_char[current_char] >= i:
                i = last_time_i_saw_this_char[current_char] + 1

            current_window = j - i

            answer = max(answer, current_window)

            last_time_i_saw_this_char[current_char] = j

        return answer








# @lc code=end

if __name__ == "__main__":
    s: str = deserialize("str", read_line())
    ans = Solution().lengthOfLongestSubstring(s)
    print("\noutput:", serialize(ans, "integer"))
