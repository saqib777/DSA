import pytest

from brute_force import two_sum as brute_force
from hash_map import two_sum as hash_map


@pytest.mark.parametrize("solution", [brute_force, hash_map])
@pytest.mark.parametrize("nums, target, expected", [
    ([2, 7, 11, 15], 9, [0, 1]),
    ([3, 2, 4], 6, [1, 2]),
    ([3, 3], 6, [0, 1]),
    ([], 5, []),
    ([1, 2, 3], 10, []),
])
def test_two_sum(solution, nums, target, expected):
    assert solution(nums, target) == expected
