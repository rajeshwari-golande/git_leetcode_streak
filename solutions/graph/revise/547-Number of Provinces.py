// Pattern: CHANGE_ME
// Difficulty: Medium
// Problem: 547. Number of Provinces
// Link: https://leetcode.com/problems/number-of-provinces

class Solution:
    #dfs recursive
    # def findCircleNum(self, isConnected: List[List[int]]) -> int:
    #     n=len(isConnected)
    #     visited=[False]*n
    #     count=0
    #     def dfs(city):
    #         visited[city]=True
    #         for i in range(n):
    #             if isConnected[city][i]==1 and not visited[i]:
    #                 dfs(i)
    #     for i in range(n):
    #         if not visited[i]:
    #             count+=1
    #             dfs(i)
    #     return count
                

    #bfs iterative
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        visited=[False]*n
        count=0
        def bfs(start):
            q=deque()
            q.append(start)
            visited[start]=True
            while q:
                city=q.popleft()
                for i in range(n):
                    if isConnected[city][i]==1 and not visited[i]:
                        visited[i]=True
                        q.append(i)
        for i in range(n):
            if not visited[i]:
                count+=1
                bfs(i)
        return count
# Approach	Time Complexity	Space Complexity	
# DFS (Recursive)	\(O(n^2)\)	\(O(n)\)	
# BFS (Iterative)	\(O(n^2)\)	\(O(n)\)	
