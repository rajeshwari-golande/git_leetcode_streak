// Pattern: CHANGE_ME
// Difficulty: Medium
// Problem: 994. Rotting Oranges
// Link: https://leetcode.com/problems/rotting-oranges

class Solution:

#    #BFS iterative:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m=len(grid)#row
        n=len(grid[0])#cols
        q=deque()#store rotten oranges
        fresh=0#count fresh oranges
        directions=[(0,1), (0,-1), (1,0), (-1,0)]
        #add all rotten oranges to question and count fresh oranges
        for r in range(m):
            for c in range(n):
                if grid[r][c]==2:
                    q.append((r,c))
                elif grid[r][c]==1:
                    fresh+=1
        mins=0 #tot mins req for rotting
        while q and fresh>0:
            for _ in range(len(q)):
                row,col=q.popleft()
                for dr,dc in directions:
                    nr=row+dr
                    nc=col+dc
                    if 0<=nr<m and 0<=nc<n:
                        if grid[nr][nc]==1:
                            grid[nr][nc]=2
                            fresh-=1
                            q.append((nr,nc))
            mins+=1
        return mins if fresh==0 else -1


#     # DFS Recursive Approach
#     def orangesRotting(self, grid: list[list[int]]) -> int:

#         m = len(grid)  # Number of rows
#         n = len(grid[0])  # Number of columns

#         # time[r][c] stores the earliest minute at which
#         # the orange at position (r,c) becomes rotten.
#         # Initially, all cells are unreachable (infinity).
#         time = [[float('inf')] * n for _ in range(m)]

#         # Four possible directions: Right, Left, Down, Up
#         directions = [(0,1), (0,-1), (1,0), (-1,0)]

#         def dfs(row, col, t):

#             # Base Case 1: Check grid boundaries
#             if row < 0 or row >= m or col < 0 or col >= n:
#                 return

#             # Base Case 2: Ignore empty cells
#             if grid[row][col] == 0:
#                 return

#             # Base Case 3: If we have already reached this cell
#             # at an earlier or equal time, stop exploring.
#             if t >= time[row][col]:
#                 return

#             # Store the earliest rotting time for this orange.
#             time[row][col] = t

#             # Explore all four neighbouring cells.
#             for dr, dc in directions:

#                 nr = row + dr
#                 nc = col + dc

#                 # The neighbouring orange becomes rotten
#                 # one minute after the current orange.
#                 dfs(nr, nc, t + 1)

#         # Step 1: Find all initially rotten oranges.
#         # Every initially rotten orange starts at minute 0.
#         for r in range(m):
#             for c in range(n):

#                 if grid[r][c] == 2:
#                     dfs(r, c, 0)

#         # Step 2: Calculate the maximum rotting time.
#         ans = 0

#         for r in range(m):
#             for c in range(n):

#                 # If a fresh orange is unreachable, return -1.
#                 if grid[r][c] == 1:
#                     if time[r][c] == float('inf'):
#                         return -1

#                     # Find the maximum earliest rotting time.
#                     ans = max(ans, time[r][c])

#         return ans

# Approach	Time Complexity	Space Complexity
# BFS (Iterative)	\(O(m \times n)\)	\(O(m \times n)\)
# DFS (Recursive)	\(O((m \times n)^2)\)	\(O(m \times n)\)
# BFS is better because it visits each cell at most once and finds the minimum rotting time level by level, whereas DFS may revisit cells when it finds a shorter rotting time.