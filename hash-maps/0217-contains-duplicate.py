"""
217. Contains Duplicate (Easy)
https://leetcode.com/problems/contains-duplicate/

Idea: go through the list once and remember every number in a set.
If the current number is already in the set, it's a duplicate.

Similar to Two Sum, but I only need to know *whether* I've seen a number,
not *where* - so a set is enough (no dictionary needed).

Time:  O(n)  - one pass, set lookups are instant
Space: O(n)  - the set can hold up to n numbers
"""
from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False


if __name__ == "__main__":
    print(Solution().containsDuplicate([1, 2, 3, 1]))  # expected True
    print(Solution().containsDuplicate([1, 2, 3, 4]))  # expected False
