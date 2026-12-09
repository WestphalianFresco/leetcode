# LeetCode 274. H-Index
# h = largest number such that at least h papers have >= h citations each.
# Try every possible h from 0 to n. For each h, count the papers with >= h
# citations. If the count is at least h, h is valid; keep the biggest valid h.
# Time O(n^2), space O(1). Accepted, but slow (beats 5%).
# Faster: sort descending, then at index i there are already i + 1 papers with
# >= citations[i] citations, so no counting loop is needed. O(n log n).
# To submit: copy only class Solution.

from typing import List


class Solution:
    def hIndex(self, citations: List[int]) -> int:
        n = len(citations)
        best = 0
        for h in range(n + 1):  # h can be as big as the number of papers
            count = 0
            for c in citations:
                if c >= h:  # this paper clears the bar h
                    count += 1
            if count >= h:  # at least h papers clear the bar: h is valid
                best = h  # remember the bar, not the count
        return best


print(Solution().hIndex([3, 0, 6, 1, 5]))  # should print: 3
print(Solution().hIndex([1, 3, 1]))        # should print: 1
print(Solution().hIndex([100, 100]))       # should print: 2
print(Solution().hIndex([2, 2, 2]))        # should print: 2
print(Solution().hIndex([0]))              # should print: 0
