import pytest
from leetcode_345_reverse_vowels_of_a_string import Solution

@pytest.fixture
def solution():
    return Solution()

def test_mixed_case(solution: Solution):
    assert solution.reverseVowels("IceCreAm") == "AceCreIm"

def test_lowercase(solution: Solution):
    assert solution.reverseVowels("leetcode") == "leotcede"

def test_no_vowels(solution: Solution):
    assert solution.reverseVowels("bcdfg") == "bcdfg"

def test_all_vowels(solution: Solution):
    assert solution.reverseVowels("aeiouAEIOU") == "UOIEAuoiea"

def test_single_character(solution: Solution):
    assert solution.reverseVowels("a") == "a"

def test_single_consonant(solution: Solution):
    assert solution.reverseVowels("z") == "z"

def test_two_vowels(solution: Solution):
    assert solution.reverseVowels("ai") == "ia"

def test_vowels_at_ends(solution: Solution):
    assert solution.reverseVowels("ahb") == "ahb"
    assert solution.reverseVowels("oxe") == "exo"
