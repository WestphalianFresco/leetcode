# LeetCode 13. Roman to Integer
# Walk the string left to right and add each symbol's value. The only trick:
# a smaller symbol placed before a bigger one means subtract (IV = 4, IX = 9, XL = 40 ...).
# So compare each symbol with the one after it: smaller than next -> subtract, else add.
# Time O(n), space O(1). This is the optimal solution.
# To submit: copy only class Solution.


class Solution:
    # class attribute: lives inside the class so it travels with it when you copy to LeetCode
    VALUE = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}

    def romanToInt(self, s: str) -> int:
        total = 0
        for i in range(len(s)):
            # is there a next symbol, and is it bigger than this one? then this one is subtracted
            if i + 1 < len(s) and self.VALUE[s[i]] < self.VALUE[s[i + 1]]:
                total -= self.VALUE[s[i]]
            else:
                total += self.VALUE[s[i]]
        return total


# alternative: rewrite the six subtraction pairs as plain additions, then just sum
# e.g. "IV" -> "IIII", "CM" -> "DCCCC"; after that every symbol is simply added
def roman_to_int_replace(s):
    for pair, plain in [("IV", "IIII"), ("IX", "VIIII"), ("XL", "XXXX"),
                        ("XC", "LXXXX"), ("CD", "CCCC"), ("CM", "DCCCC")]:
        s = s.replace(pair, plain)
    return sum(Solution.VALUE[ch] for ch in s)


# shortest version: same compare-with-next idea, scanning right to left
# if a symbol is smaller than the one to its right (already seen), subtract it
def roman_to_int_reverse(s):
    total, prev = 0, 0
    for ch in reversed(s):
        v = Solution.VALUE[ch]
        total += v if v >= prev else -v
        prev = v
    return total


for s in ["III", "LVIII", "MCMXCIV", "IV", "IX", "MMMCMXCIX"]:
    print(s, Solution().romanToInt(s), roman_to_int_replace(s), roman_to_int_reverse(s))
# III 3 3 3
# LVIII 58 58 58
# MCMXCIV 1994 1994 1994
# IV 4 4 4
# IX 9 9 9
# MMMCMXCIX 3999 3999 3999
