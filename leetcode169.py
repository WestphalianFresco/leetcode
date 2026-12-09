# LeetCode 169. Majority Element
# Count how many times each number appears with a dictionary (number -> count).
# Then sort the numbers by their count, biggest first; the first one is the answer.
# Time O(n log n) because of the sort, space O(n).
# Faster: max(majorCounter, key=majorCounter.get) picks the top count without sorting, O(n).
# To submit: copy only class Solution.


class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        majorCounter = {}
        for x in range(len(nums)):
            if nums[x] not in majorCounter:
                majorCounter[nums[x]] = 1  # first time seen: create the key, start at 1
            else:
                majorCounter[nums[x]] += 1  # seen before: add one
        # keys ordered by their count (key=majorCounter.get), biggest count first
        sortedkeys = sorted(majorCounter, key = majorCounter.get, reverse = True)
        return sortedkeys[0]


print(Solution().majorityElement([3, 2, 3]))              # should print: 3
print(Solution().majorityElement([2, 2, 1, 1, 1, 2, 2]))  # should print: 2
print(Solution().majorityElement([1]))                    # should print: 1
