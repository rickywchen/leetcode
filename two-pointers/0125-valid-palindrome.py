"""
125. Valid Palindrome (Easy)
https://leetcode.com/problems/valid-palindrome/

Idea: Put a pointer at each end of the string and compare the two characters,
moving both towards the middle until they meet.
- skip any character that isn't a letter or number (spaces, punctuation)
- compare in lowercase, so "A" and "a" count as the same
If any pair doesn't match, it's not a palindrome.

Time:  O(n)  - a single loop; each character is visited at most once
Space: O(1)  - only two pointers (left, right) are stored, whatever the string length
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0               # starts at the first character
        right = len(s) - 1     # starts at the last character

        while left < right:
            # TODO 1: if s[left] is NOT a letter or number -> move left one step right, then skip to the next loop
            if not s[left].isalnum():
                left += 1
                continue

            # TODO 2: if s[right] is NOT a letter or number -> move right one step left, then skip to the next loop
            if not s[right].isalnum():
                right -= 1
                continue

            # TODO 3: compare the two characters (ignoring upper/lower case). If different -> return False
            if s[left].lower() != s[right].lower():
                return False

            # TODO 4: move BOTH pointers one step towards the middle
            left += 1
            right -= 1

        return True


# ---- quick tests: run this file with  python two-pointers/0125-valid-palindrome.py ----
if __name__ == "__main__":
    tests = [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),
        ("ab_a", True),
        ("0P", False),
    ]
    for s, expected in tests:
        result = Solution().isPalindrome(s)
        mark = "OK  " if result == expected else "FAIL"
        print(f"{mark} isPalindrome({s!r}) = {result}  (expected {expected})")
