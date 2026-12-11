// Pattern: CHANGE_ME
// Difficulty: Medium
// Problem: 130. Surrounded Regions
// Link: https://leetcode.com/problems/surrounded-regions

class Solution:
    #bfs iterative:
    def solve(self, board: list[list[str]]) -> None:
        m=len(board)
        n=len(board[0])
        q=deque()
        directions=[(0,1),(0,-1),(1,0),(-1,0)]
        for r in range(m):
            if board[r][0]=='O':
                board[r][0]='#'
                q.append((r,0))
            if board[r][n-1]=='O':
                board[r][n-1]='#'
                q.append((r,n-1))
        for c in range(n):
            if board[0][c]=='O':
                board[0][c]='#'
                q.append((0,c))
            if board[m-1][c]=='O':
                board[m-1][c]='#'
                q.append((m-1,c))
        while q:
            r,c=q.popleft()
            for dr,dc in directions:
                nr=r+dr
                nc=c+dc
                if (0<=nr<m and  0<=nc<n and board[nr][nc]=='O'):
                    board[nr][nc]='#'
                    q.append((nr,nc))
        for r in range(m):
            for c in range(n):
                if board[r][c]=='O':
                    board[r][c]='X'
                elif board[r][c]=='#':
                    board[r][c]='O'

    #dfs recursive:
    # def solve(self, board: list[list[str]]) -> None:
    #     """
    #     Do not return anything, modify board in-place instead.
    #     """
    #     m=len(board)#rows
    #     n=len(board[0])#cols
    #     directions=[(0,1),(0,-1),(1,0),(-1,0)]
    #     def dfs(r,c):
    #         if r>=m or c>=n or r<0 or c<0:
    #             return
    #         if board[r][c]!='O':
    #             return
    #         board[r][c]='#' #safe zero
    #         for dr,dc in directions:
    #             nr=r+dr
    #             nc=c+dc
    #             dfs(nr,nc)
    #     for r in range(m):
    #         if board[r][0]=='O':
    #             dfs(r,0)
    #         if board[r][n-1]=='O':
    #             dfs(r,n-1)
    #     for c in range(n):
    #         if board[0][c]=='O':
    #             dfs(0,c)
    #         if board[m-1][c]=='O':
    #             dfs(m-1,c)
    #     for r in range(m):
    #         for c in range(n):
    #             if board[r][c]=='O':
    #                 board[r][c]='X'
    #             elif board[r][c]=='#':
    #                 board[r][c]='O'

# Complexity	            BFS     	DFS
# Time	                O(m × n)	O(m × n)
# Auxiliary space	        O(m × n)	O(m × n)
# In-place	            Yes	        Yes
# Recursion risk	        No	        Yes

# BFS is better in Python because it avoids recursion-depth errors while maintaining the same O(m × n) time and space complexity as recursive DFS.