import pytest
from leetcode_88_merge_sorted_array import Solution

@pytest.fixture
def solution():
    return Solution()

def test_merge_sorted_array(solution):
    nums1 = [1, 2, 3, 0, 0, 0]
    m = 3
    nums2 = [2, 5, 6]
    n = 3
    expected = [1, 2, 2, 3, 5, 6]
    solution.merge(nums1, m, nums2, n)
    assert nums1 == expected

def test_empty_nums2(solution):
    nums1 = [1]
    m = 3
    nums2 = []
    n = 0
    expected = [1]
    solution.merge(nums1, m, nums2, n)
    assert nums1 == expected

def test_empty_nums1(solution):
    nums1 = [0]
    m = 0
    nums2 = [1]
    n = 1
    expected = [1]
    solution.merge(nums1, m, nums2, n)
    assert nums1 == expected