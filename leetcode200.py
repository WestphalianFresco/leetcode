# LeetCode 200. Number of Islands
# Scan every cell. A "1" is the first cell of a new island: count it, then
# sink(r, c) turns that cell and all land joined to it up, down, left or right
# into "0" (depth-first search with recursion). Sunk cells are never counted
# again, so each island adds exactly 1.
# Time O(rows * cols): each cell is sunk at most once. Space O(rows * cols) in
# the worst case (all land) for the recursion stack.
# Note: this changes the input grid. BFS with a queue (collections.deque) does
# the same job without deep recursion.
# To submit: copy only class Solution.

from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def sink(r, c):
            if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]):
                return  # out of bounds: stop
            if grid[r][c] != "1":
                return  # water or already sunk: stop
            grid[r][c] = "0"  # sink this cell so it is never counted again
            sink(r - 1, c)  # up
            sink(r + 1, c)  # down
            sink(r, c - 1)  # left
            sink(r, c + 1)  # right
        count = 0
        for row in range(len(grid)):
            for column in range(len(grid[row])):
                if grid[row][column] == "1":
                    count += 1  # first cell of a new island
                    sink(row, column)
        return count


print(Solution().numIslands([
    ["1", "1", "1", "1", "0"],
    ["1", "1", "0", "1", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "0", "0", "0"],
]))  # should print: 1

print(Solution().numIslands([
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"],
]))  # should print: 3


# ---------- Earlier practice steps (kept, commented) ----------

# # LeetCode 200. Number of Islands
# # grid holds "1" (land) and "0" (water). Land cells joined up, down, left or
# # right (not diagonal) form one island. Return how many islands there are.
# # To submit: copy only class Solution.

# from typing import List


# # ---------- Practice: step 1 ----------
# # Print every cell as: row col value
# # Should print:
# # 0 0 a
# # 0 1 b
# # 0 2 c
# # 1 0 d
# # 1 1 e
# # 1 2 f

# practice = [
#     ["a", "b", "c"],
#     ["d", "e", "f"],
# ]

# # write your two loops here


# # ---------- Solution ----------

# class Solution:
#     def numIslands(self, grid: List[List[str]]) -> int:
#         pass


# print(Solution().numIslands([
#     ["1", "1", "1", "1", "0"],
#     ["1", "1", "0", "1", "0"],
#     ["1", "1", "0", "0", "0"],
#     ["0", "0", "0", "0", "0"],
# ]))  # should print: 1

# print(Solution().numIslands([
#     ["1", "1", "0", "0", "0"],
#     ["1", "1", "0", "0", "0"],
#     ["0", "0", "1", "0", "0"],
#     ["0", "0", "0", "1", "1"],
# ]))  # should print: 3


# row =  ["a","b","c"]
# for c in range(len(row)):
#   print(c, row[c])
