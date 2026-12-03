"""
242. Valid Anagram (Easy)
https://leetcode.com/problems/valid-anagram/

Idea: two words are anagrams if every letter appears the same number of times.
Count the letters of each word in a dictionary (letter -> count), then compare.

Trick: count.get(ch, 0) returns 0 for a letter not seen yet,
so the count can be increased without crashing.

Time:  O(n)  - each word is read once
Space: O(1)  - at most 26 lowercase letters in each dictionary
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_s = {}
        count_t = {}

        for ch in s:
            count_s[ch] = count_s.get(ch, 0) + 1

        for ch in t:
            count_t[ch] = count_t.get(ch, 0) + 1

        return count_s == count_t


if __name__ == "__main__":
    print(Solution().isAnagram("anagram", "nagaram"))  # expected True
    print(Solution().isAnagram("rat", "car"))          # expected False
