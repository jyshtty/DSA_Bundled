"""
Problem: Top K Frequent Elements
Link: https://leetcode.com/problems/top-k-frequent-elements/

Description:
    Given an integer array nums and an integer k, return the k most
    frequent elements. You may return the answer in any order.

Examples:
    Input:  nums = [1, 1, 1, 2, 2, 3], k = 2    Output: [1, 2]
    Input:  nums = [1], k = 1                    Output: [1]

Constraints:
    1 <= nums.length <= 10^5
    -10^4 <= nums[i] <= 10^4
    k is in the range [1, number of unique elements]
    The answer is guaranteed to be unique.
"""

from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        from collections import Counter

        fm = Counter(nums)

        from heapq import heapify, heappush, heappop
        heap = []

        for key, v in fm.items():
            heappush(heap, (v, key))

            if len(heap) > k:
                heappop(heap)

        ans = []
        for item in heap:
            ans.append(item[1])

        return ans





