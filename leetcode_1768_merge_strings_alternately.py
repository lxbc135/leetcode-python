from itertools import zip_longest

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        return "".join(item for pair in zip_longest(word1, word2, fillvalue="") for item in pair)
