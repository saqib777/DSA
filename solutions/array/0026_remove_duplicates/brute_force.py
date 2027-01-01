
"""
Problem: Remove Duplicates from Sorted Array
LeetCode: 26
Difficulty: Easy

Algorithm: Brute Force - Element Deletion
Time Complexity: O(n²)
Auxiliary Space Complexity: O(1)

Approach:
Compare adjacent elements and remove duplicates
using pop(). Remaining elements shift left.
"""


def remove_duplicates(nums):
    i = 0

    while i < len(nums) - 1:
        if nums[i] == nums[i + 1]:
            nums.pop(i + 1)
        else:
            i += 1

    return len(nums)
