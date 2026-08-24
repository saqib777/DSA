import pytest
from add_two_numbers import add_two_numbers, add_two_numbers_same_order, build, to_list


def add(v1, v2):
    return to_list(add_two_numbers(build(v1), build(v2)))


def test_basic():
    assert add([2,4,3], [5,6,4]) == [7,0,8]

def test_carry_propagation():
    assert add([9,9,9,9,9,9,9], [9,9,9,9]) == [8,9,9,9,0,0,0,1]

def test_single_digits():
    assert add([5], [5]) == [0,1]

def test_different_lengths():
    assert add([1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],[5,6,4]) == pytest.approx([6,6,4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1])

def test_zeros():
    assert add([0], [0]) == [0]

def test_one_empty_equivalent():
    assert add([0], [1,2,3]) == [1,2,3]

def test_carry_at_end():
    assert add([9], [1]) == [0, 1]

def test_all_nines():
    assert add([9,9], [1]) == [0, 0, 1]

def test_same_order_basic():
    l1 = build([3, 4, 2])   # 342
    l2 = build([4, 6, 5])   # 465
    result = to_list(add_two_numbers_same_order(l1, l2))
    # 342 + 465 = 807 → [8, 0, 7]
    assert result == [8, 0, 7]

def test_same_order_carry():
    l1 = build([9, 9])   # 99
    l2 = build([1])      # 1
    result = to_list(add_two_numbers_same_order(l1, l2))
    assert result == [1, 0, 0]

@pytest.mark.parametrize("v1, v2, expected", [
    ([2,4,3], [5,6,4], [7,0,8]),
    ([0],     [0],     [0]),
    ([9],     [1],     [0,1]),
])
def test_parametrized(v1, v2, expected):
    assert add(v1, v2) == expected
