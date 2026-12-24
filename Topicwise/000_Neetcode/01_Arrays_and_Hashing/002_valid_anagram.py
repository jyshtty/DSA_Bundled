"""
Problem: Valid Anagram
Link: https://leetcode.com/problems/valid-anagram/

Description:
    Given two strings s and t, return true if t is an anagram of s,
    and false otherwise. An anagram uses the same characters the same
    number of times, in any order.

Examples:
    Input:  s = "anagram", t = "nagaram"    Output: True
    Input:  s = "rat",     t = "car"        Output: False

Constraints:
    1 <= s.length, t.length <= 5 * 10^4
    s and t consist of lowercase English letters
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        from collections import Counter

        counter_s= Counter(s)
        counter_t= Counter(t)

        return counter_s== counter_t

if __name__ == "__main__":
    solution = Solution()
    print(solution.isAnagram("anagram", "nagaram"))

