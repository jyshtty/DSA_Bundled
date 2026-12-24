"""
Problem: Longest Consecutive Sequence
Link: https://leetcode.com/problems/longest-consecutive-sequence/

Description:
    Given an unsorted array of integers nums, return the length of the
    longest consecutive elements sequence. Must run in O(n) time.

Examples:
    Input:  nums = [100, 4, 200, 1, 3, 2]    Output: 4  (sequence: 1,2,3,4)
    Input:  nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]  Output: 9

Constraints:
    0 <= nums.length <= 10^5
    -10^9 <= nums[i] <= 10^9
"""

from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        hs = set(nums)

        max_len = 0

        for num in nums:
            if num - 1 not in hs:

                l = 1
                curr_num = num

                while curr_num + 1 in hs:
                    curr_num += 1
                    l += 1

                max_len = max(l, max_len)

        return max_len
