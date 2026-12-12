# LeetCode 79. Word Search
# board is a grid of letters and word is a string. Return True if word can be
# spelled by walking through the grid, False if it cannot.
# Rules: each next letter must sit in the cell up, down, left or right of the
# current one (not diagonal), and one cell cannot be used twice in the same
# path.
# Limits: 1 to 6 rows and columns, word is 1 to 15 letters, letters are
# uppercase or lowercase English (case matters).
# Approach: try every cell as the start. sink(r, c, i) checks that cell (r, c)
# holds word[i], then tries the four neighbors for word[i + 1] (depth-first
# search with backtracking). The cell is set to "#" while its neighbors are
# searched so one path cannot use it twice, then the letter is put back.
# Time O(rows * cols * 4^len(word)) in the worst case. Space O(len(word)) for
# the recursion stack.
# To submit: copy only class Solution.

from typing import List


class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        def sink(r, c, i):
        # if dummie goes outta bound return false
            if r < 0 or c < 0 or r >= len(board) or c >= len(board[0]):
                return False
        # if dummie doesnt equal specific word goes false
            if board[r][c] != word[i]:
                return False
        # if nth i equal nth word return true
            if i == len(word) - 1:
                return True
        # define go up down left right
            temp = board[r][c]
            board[r][c] = "#"
            down = sink(r+1,c,i+1)
            up = sink(r-1,c,i+1)
            left = sink(r,c-1,i+1)
            right = sink(r,c+1,i+1)
            board[r][c] = temp
        # return doing such execution
            return down or up or left or right
        for row in range(len(board)):
            for column in range(len(board[row])):
                if sink(row, column,0):
                    return True
        return False


print(Solution().exist([
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"],
], "ABCCED"))  # should print: True

print(Solution().exist([
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"],
], "SEE"))  # should print: True

print(Solution().exist([
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"],
], "ABCB"))  # should print: False


# ---------- Earlier practice steps (kept, commented) ----------

# # class Solution:
# #     def exist(self, board: List[List[str]], word: str) -> bool:

# #
# #   basic sfs
# #

# #
# #  basic dfs
# #

# # Example Graph (Adjacency List)
# graph = {
#     "A": ["B", "C"],
#     "B": ["D", "E"],
#     "C": ["F"],
#     "D": [],
#     "E": ["F"],
#     "F": [],
# }
