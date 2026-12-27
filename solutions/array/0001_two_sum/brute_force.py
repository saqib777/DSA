
"""
Problem: Two Sum
LeetCode: 1
Difficulty: Easy

Algorithm: Brute Force
Time Complexity: O(n²)
Space Complexity: O(1)

Approach:
Check every possible pair of numbers
until their sum equals the target.
"""


def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]

    return []
