# LeetCode 242. Valid Anagram
# Two strings are anagrams when they have the same letters with the same counts.
# Order does not matter, counts do. So count the letters and compare the counts.
# Time O(n), space O(1) because there are only 26 possible letters.
# To submit: copy only class Solution.

from collections import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Counter counts each letter: Counter("anagram") = {'a': 3, 'n': 1, 'g': 1, 'r': 1, 'm': 1}
        # dict equality ignores key order, so this is True exactly when every count matches
        return Counter(s) == Counter(t)


# manual version (if Counter is not allowed): one slot per letter, index = ord(ch) - ord('a')
# each letter in s adds 1, each letter in t subtracts 1; all zeros at the end means anagram
def is_anagram_array(s, t):
    if len(s) != len(t):  # different lengths can never match
        return False
    counts = [0] * 26
    for a, b in zip(s, t):
        counts[ord(a) - ord('a')] += 1
        counts[ord(b) - ord('a')] -= 1
    return not any(counts)  # any() is True if some slot is still nonzero


# shortest version: same letters sorted give the same string, but O(n log n)
def is_anagram_sorted(s, t):
    return sorted(s) == sorted(t)


for s, t in [("anagram", "nagaram"), ("rat", "car"), ("a", "ab"), ("aacc", "ccac")]:
    print(s, t, Solution().isAnagram(s, t), is_anagram_array(s, t), is_anagram_sorted(s, t))
# anagram nagaram True True True
# rat car False False False
# a ab False False False
# aacc ccac False False False
