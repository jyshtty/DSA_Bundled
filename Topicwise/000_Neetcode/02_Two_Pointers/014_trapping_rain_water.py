"""
Problem: Trapping Rain Water
Link: https://leetcode.com/problems/trapping-rain-water/

Description:
    Given n non-negative integers representing an elevation map where the
    width of each bar is 1, compute how much water it can trap after raining.

Examples:
    Input:  height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]    Output: 6
    Input:  height = [4, 2, 0, 3, 2, 5]                        Output: 9

Constraints:
    n == height.length
    1 <= n <= 2 * 10^4
    0 <= height[i] <= 10^5
"""

from typing import List


class Solution:
    def trap(self, height: List[int]) -> int:

        l = len(height)

        tallest_to_left = [0] * l
        tallest_to_right = [0] * l

        max_to_left = height[0]

        for i in range(1, l):
            tallest_to_left[i] = max_to_left
            max_to_left = max(max_to_left, height[i])

        max_to_right = height[-1]

        for i in range(l - 2, -1, -1):
            tallest_to_right[i] = max_to_right
            max_to_right = max(max_to_right, height[i])

        ans = 0

        for i in range(1, l - 1):
            ans += max(0, min(tallest_to_left[i], tallest_to_right[i]) - height[i])

        return ans

