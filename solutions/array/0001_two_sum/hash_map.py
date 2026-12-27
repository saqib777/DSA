"""
Problem: Two Sum
LeetCode: 1
Difficulty: Easy

Algorithm: One-pass Hash Map
Time Complexity: O(n) average
Space Complexity: O(n)

Approach:
Store previously visited numbers and their
indices. Check whether the required
complement has already been encountered.
"""


def two_sum(nums, target):
    seen = {}

    for index, number in enumerate(nums):
        complement = target - number

        if complement in seen:
            return [seen[complement], index]

        seen[number] = index

    return []
