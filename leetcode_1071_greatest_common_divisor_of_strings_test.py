import pytest
from leetcode_1071_greatest_common_divisor_of_strings import Solution

@pytest.fixture
def solution():
    return Solution()

def test_abcabc_abc(solution: Solution):
    assert solution.gcdOfStrings("ABCABC", "ABC") == "ABC"

def test_ababab_abab(solution: Solution):
    assert solution.gcdOfStrings("ABABAB", "ABAB") == "AB"

def test_abababab_abab(solution: Solution):
    assert solution.gcdOfStrings("ABABABAB", "ABAB") == "ABAB"

def test_no_gcd(solution: Solution):
    assert solution.gcdOfStrings("LEET", "CODE") == ""

def test_aaaaab_aaa(solution: Solution):
    assert solution.gcdOfStrings("AAAAAB", "AAA") == ""
