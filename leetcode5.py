# LeetCode 5. Longest Palindromic Substring
# To submit: put expand() above class Solution,
# then put the body of one version inside longestPalindrome(self, s).


def expand(s, left, right):
    # keep stepping outward while both positions exist and the letters match
    while left >= 0 and right < len(s) and s[left] == s[right]:
        left -= 1
        right += 1
    # the loop stops one step too far on each side
    return s[left + 1:right]


# my idea: use each run of identical letters as the base
def longest_palindrome_runs(s):
    best = ""
    i = 0
    while i < len(s):
        # the base: all identical letters in a row starting at i
        end = i
        while end + 1 < len(s) and s[end + 1] == s[i]:
            end += 1
        # expand outward from both ends of the base
        pal = expand(s, i, end)
        if len(pal) > len(best):
            best = pal
        i = end + 1  # jump to the next base
    return best


# standard answer: try both kinds of middle at every position
def longest_palindrome(s):
    best = ""
    for i in range(len(s)):
        odd = expand(s, i, i)        # one-letter middle
        even = expand(s, i, i + 1)   # two-letter middle
        if len(odd) > len(best):
            best = odd
        if len(even) > len(best):
            best = even
    return best


for word in ["babad", "cbbd", "aavvav", "aaa"]:
    print(word, longest_palindrome_runs(word), longest_palindrome(word))
