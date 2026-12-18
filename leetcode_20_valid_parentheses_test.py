import pytest
from leetcode_20_valid_parentheses import Solution

@pytest.fixture
def solution():
    return Solution()

def test_valid_parentheses_example_1(solution):
    s = "()"
    assert solution.isValid(s)

def test_valid_parentheses_example_2(solution):
    s = "()[]{}"
    assert solution.isValid(s)

def test_valid_parentheses_example_3(solution):
    s = "(]"
    assert not solution.isValid(s)

def test_valid_parentheses_example_4(solution):
    s = "([])"
    assert solution.isValid(s)

def test_valid_parentheses_example_5(solution):
    s = "([)]"
    assert not solution.isValid(s)

def test_valid_parentheses_empty_string(solution):
    s = ""
    assert solution.isValid(s)

def test_valid_parentheses_unbalanced(solution):
    s = "((("
    assert not solution.isValid(s)

def test_valid_parentheses_too_many_closing(solution):
    s = "())"
    assert not solution.isValid(s)

def test_valid_parentheses_square_brackets(solution):
    s = "[]"
    assert solution.isValid(s)