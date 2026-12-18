import pytest
from leetcode_151_reverse_words_in_a_string import Solution

@pytest.fixture
def solution():
    return Solution()

def test_reverse_words_example_1(solution):
    s = "the sky is blue"
    assert solution.reverseWords(s) == "blue is sky the"

def test_reverse_words_leading_and_trailing_spaces(solution):
    s = "  hello world  "
    assert solution.reverseWords(s) == "world hello"

def test_reverse_words_multiple_inner_spaces(solution):
    s = "a good   example"
    assert solution.reverseWords(s) == "example good a"
