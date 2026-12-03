"""
20. Valid Parentheses (Easy)
https://leetcode.com/problems/valid-parentheses/

Idea: Use a dict to link each closing bracket to its opening bracket.
Go through the string one character at a time:
- if ch is not in the dict, it's an opening bracket -> append it to the stack
- otherwise it's a closing bracket -> if the stack is empty, or the top of
  the stack isn't the matching opening bracket, return False; else pop the top
At the end, the string is valid only if the stack is empty (everything was closed).

Time:  O(n)  - one pass through the string
Space: O(n)  - in the worst case (e.g. "(((((") every bracket goes on the stack
"""


class Solution:
    def isValid(self, s: str) -> bool:
        # each closing bracket -> the opening bracket it needs
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []

        for ch in s:
            if ch not in pairs:
                # it's an OPENING bracket
                stack.append(ch)

            else:
                # it's a CLOSING bracket
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()

        return not stack


# ---- quick tests: run this file with  python stacks/0020-valid-parentheses.py ----
if __name__ == "__main__":
    tests = [
        ("()[]{}", True),
        ("([])", True),
        ("(]", False),
        ("([)]", False),
        ("(", False),
        (")", False),
    ]
    for s, expected in tests:
        result = Solution().isValid(s)
        mark = "OK  " if result == expected else "FAIL"
        print(f"{mark} isValid({s!r}) = {result}  (expected {expected})")
