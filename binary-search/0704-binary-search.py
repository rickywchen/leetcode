"""
704. Binary Search (Easy)
https://leetcode.com/problems/binary-search/

Idea: (write this in your own words once it works)

Time:
Space:
"""
from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2    # the middle position

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1    # not found


# ---- quick tests: run this file with  python binary-search/0704-binary-search.py ----
if __name__ == "__main__":
    tests = [
        ([-1, 0, 3, 5, 9, 12], 9, 4),
        ([-1, 0, 3, 5, 9, 12], 2, -1),
        ([5], 5, 0),
        ([1, 3], 3, 1),
        ([1, 3, 5, 7, 9], 1, 0),
    ]
    for nums, target, expected in tests:
        result = Solution().search(nums, target)
        mark = "OK  " if result == expected else "FAIL"
        print(f"{mark} search({nums}, {target}) = {result}  (expected {expected})")
