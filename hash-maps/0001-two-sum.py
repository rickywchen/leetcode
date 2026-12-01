"""
1. Two Sum (Easy)
https://leetcode.com/problems/two-sum/

Idea: for each number, work out the number I *need* (target - num).
Keep a dictionary of numbers I've already seen -> their position,
so I can check instantly whether the needed number has appeared.

Time:  O(n)  - one pass through the list
Space: O(n)  - the dictionary can hold up to n numbers

First try was two nested loops (O(n^2)); the dictionary makes it much faster.
"""
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            need = target - nums[i]
            if need in seen:
                return [seen[need], i]
            seen[nums[i]] = i


if __name__ == "__main__":
    print(Solution().twoSum([2, 7, 11, 15], 9))  # expected [0, 1]
