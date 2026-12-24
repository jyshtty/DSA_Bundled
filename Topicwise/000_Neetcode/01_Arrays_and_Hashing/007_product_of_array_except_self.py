"""
Problem: Product of Array Except Self
Link: https://leetcode.com/problems/product-of-array-except-self/

Description:
    Given an integer array nums, return an array answer such that
    answer[i] is equal to the product of all the elements of nums
    except nums[i]. Must run in O(n) without using the division operator.

Examples:
    Input:  nums = [1, 2, 3, 4]     Output: [24, 12, 8, 6]
    Input:  nums = [-1, 1, 0, -3, 3] Output: [0, 0, 9, 0, 0]

Constraints:
    2 <= nums.length <= 10^5
    -30 <= nums[i] <= 30
    The product of any prefix or suffix fits in a 32-bit integer.
"""

from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        pre_prod = [1] * n

        for i in range(1, len(pre_prod)):
            pre_prod[i] = nums[i - 1] * pre_prod[i - 1]

        next_prod = nums[-1]
        for i in range(len(pre_prod) - 2, -1, -1):
            pre_prod[i] = pre_prod[i] * next_prod
            next_prod = next_prod * nums[i]

        return pre_prod
