# Created by Diego Hernández Herrera at 2026/12/07 10:11
# leetgo: 1.4.18
# https://leetcode.com/problems/group-anagrams/

from typing import *
from leetgo_py import *
from collections import defaultdict

# @lc code=begin

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)

        for s in strs:
            groups["".join(sorted(s))].append(s)

        return list(groups.values())



# @lc code=end

if __name__ == "__main__":
    strs: List[str] = deserialize("List[str]", read_line())
    ans = Solution().groupAnagrams(strs)
    print("\noutput:", serialize(ans, "string[][]"))
