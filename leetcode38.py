# LeetCode 38. Count and Say
# Each term is the previous term "read out loud":
# split it into groups of identical digits, then write count + digit for each group.
# This simulation is already the optimal algorithm: O(length of term n).
# To submit: copy only class Solution.

from itertools import groupby


class Solution:
    def countAndSay(self, n: int) -> str:
        s = "1"  # countAndSay(1)
        for _ in range(n - 1):  # repeat n - 1 times
            s = self.say(s)  # each term is the previous term read out loud
        return s

    def say(self, s: str) -> str:
        result = ""
        i = 0
        while i < len(s):  # outer loop: runs once per group
            counter = 1  # the group has at least s[i]
            # inner loop: count how many digits in a row are the same as s[i]
            while i + counter < len(s) and s[i + counter] == s[i]:
                counter += 1
            # add the count, then the digit
            result += str(counter) + s[i]
            # jump to the first digit of the next group
            i += counter
        return result


# same as say(), but collects parts in a list and joins once (guaranteed linear time)
def say_join(s):
    parts = []
    i = 0
    while i < len(s):
        counter = 1
        while i + counter < len(s) and s[i + counter] == s[i]:
            counter += 1
        parts.append(str(counter) + s[i])
        i += counter
    return "".join(parts)


# shortest version: groupby splits s into groups of identical digits for us
def say_groupby(s):
    return "".join(str(len(list(group))) + digit for digit, group in groupby(s))


print(Solution().say("3322251"))  # 23321511
print(say_join("3322251"))        # 23321511
print(say_groupby("3322251"))     # 23321511
print([Solution().countAndSay(n) for n in range(1, 7)])  # 1, 11, 21, 1211, 111221, 312211
