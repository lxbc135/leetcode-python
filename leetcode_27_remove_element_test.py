import pytest
from leetcode_27_remove_element import Solution

@pytest.fixture
def solution():
    return Solution()

def test_1(solution):
    nums = [3, 2, 2, 3]
    val = 3
    expected = 2
    result = solution.removeElement(nums, val)
    assert result == expected
    assert nums[:result] == [2, 2]

def test_2(solution):
    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    val = 2
    expected = 5
    result = solution.removeElement(nums, val)
    assert result == expected
    assert nums[:result] == [0, 1, 3, 0, 4]