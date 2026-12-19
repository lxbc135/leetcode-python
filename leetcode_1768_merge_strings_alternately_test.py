import pytest
from leetcode_1768_merge_strings_alternately import Solution

@pytest.fixture
def solution():
    return Solution()

def test_equal_length(solution):
    assert solution.mergeAlternately("abc", "pqr") == "apbqcr"

def test_word2_longer(solution):
    assert solution.mergeAlternately("ab", "pqrs") == "apbqrs"

def test_word1_longer(solution):
    assert solution.mergeAlternately("abcd", "pq") == "apbqcd"
