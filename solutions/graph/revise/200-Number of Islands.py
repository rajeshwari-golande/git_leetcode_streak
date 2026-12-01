// Pattern: CHANGE_ME
// Difficulty: Medium
// Problem: 200. Number of Islands
// Link: https://leetcode.com/problems/number-of-islands


class Solution:
    #dfs recursive (the optimal solution):
    # def numIslands(self, grid: List[List[str]]) -> int:

    #     # Step 1: Get the number of rows (m) and columns (n)
    #     m=len(grid)#rows
    #     n=len(grid[0])#cols

    #     # Step 2: Create a visited matrix of size m x n
    #     visited=[[False]*n for _ in range(m)]
    #     # Step 3: Initialize the island counter to 0
    #     count=0
    #     # Step 4: Define the 4 possible directions (up, down, left, right)
    #     directions=[
    #         (-1,0),#up
    #         (1,0),#down
    #         (0,-1),#left
    #         (0,1)#right
    #     ]

    #     # Step 5: Define the DFS function
    #     def dfs(row, col):

    #         # 5.1 Check if the current row and column are out of bounds.
    #         #     If yes, return.
    #         if row<0 or row>=m or col<0 or col>=n:
    #             return

    #         # 5.2 Check if the current cell is water ('0')
    #         #     OR if it has already been visited.
    #         #     If yes, return.
    #         if grid[row][col]=='0' or visited[row][col]:
    #             return 

    #         # 5.3 Mark the current cell as visited.
    #         visited[row][col]=1

    #         # 5.4 Explore all 4 neighbouring directions:
    #         #     - Calculate the new row and new column.
    #         #     - Recursively call DFS for the neighbouring cell.
    #         for r,c in directions:
    #             new_row=row+r
    #             new_col=col+c
    #             dfs(new_row,new_col)

    #     # Step 6: Traverse every cell in the grid using nested loops.
    #     for i in range(m):
    #         for j in range(n):
                         
    #         # 6.1 Check if the current cell is land ('1')
    #         #     AND has not been visited.
    #             if grid[i][j]=='1' and not visited[i][j]:
    #             # 6.2 Increment the island counter.
    #             #     (We discovered a new island!)
    #                 count+=1
    #             # 6.3 Call DFS from the current cell
    #             #     to explore the entire connected island.
    #                 dfs(i,j)
    #     return count

    #   BFS iterative
    def numIslands(self, grid: List[List[str]]) -> int:
        m=len(grid)
        n=len(grid[0])
        visited=[[False]*n for _ in range(m)]
        count=0
        directions=[
            (-1,0),
            (1,0),
            (0,-1),
            (0,1)
        ]
        def bfs(row,col):
            q=deque()
            q.append((row,col))
            visited[row][col]=True
            while q:
                r,c=q.popleft()
                for dr,dc in directions:
                    nr=r+dr
                    nc=c+dc
                    if 0<=nr<m and  0<=nc<n:
                        if grid[nr][nc]=='1' and not visited[nr][nc]:
                            visited[nr][nc]=True
                            q.append((nr,nc))
        for i in range(m):
            for j in range(n):
                if grid[i][j]=='1' and not visited[i][j]:
                    count+=1
                    bfs(i,j)
        return count

# Approach	Time Complexity	Space Complexity
# DFS (Recursive)	\(O(m \times n)\)	\(O(m \times n)\)
# BFS (Iterative)	\(O(m \times n)\)	\(O(m \times n)\)