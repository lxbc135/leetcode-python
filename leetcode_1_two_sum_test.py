import pytest
from leetcode_1_two_sum import Solution

@pytest.fixture
def solution():
    return Solution()

def test_two_sum_example_1(solution):
    nums = [2, 7, 11, 15]
    target = 9
    expected = [0, 1]
    assert solution.twoSum(nums, target) == expected

def test_two_sum_example_2(solution):
    nums = [3, 2, 4]
    target = 6
    expected = [1, 2]
    assert solution.twoSum(nums, target) == expected

def test_two_sum_example_3(solution):
    nums = [3, 3]
    target = 6
    expected = [0, 1]
    assert solution.twoSum(nums, target) == expected

def test_two_sum_no_solution(solution):
    nums = [1, 2, 3, 4]
    target = 10
    expected = []
    assert solution.twoSum(nums, target) == expected

def test_two_sum_negative_numbers(solution):
    nums = [-1, -2, -3, -4, -5]
    target = -8
    expected = [2, 4]
    assert solution.twoSum(nums, target) == expected

def test_two_sum_zero_target(solution):
    nums = [-3, 3, 4, -4]
    target = 0
    # Either [0, 1] or [2, 3] could be valid depending on implementation
    result = solution.twoSum(nums, target)
    assert result == [0, 1] or result == [2, 3]