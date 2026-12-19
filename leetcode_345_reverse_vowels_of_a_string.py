class Solution:
    def reverseVowels(self, s: str) -> str:
        i = 0
        j = len(s) - 1
        r = list(s)
        while i < j:
            while i < j and not is_vowel(s[i]):
                i += 1
            while i < j and not is_vowel(s[j]):
                j -= 1
            if i < j:
                r[i], r[j] = r[j], r[i]
                i += 1
                j -= 1
        return "".join(r)

def is_vowel(c: str):
    return c in "aeiouAEIOU"
