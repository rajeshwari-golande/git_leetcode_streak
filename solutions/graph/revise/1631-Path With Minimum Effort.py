// Pattern: CHANGE_ME
// Difficulty: Medium
// Problem: 1631. Path With Minimum Effort
// Link: https://leetcode.com/problems/path-with-minimum-effort

class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        #dijikstra's algo
        rows=len(heights)
        cols=len(heights[0])
        dist=[[float('inf')]*cols for _ in range(rows)]
        dist[0][0]=0 #starting point
        pq=[]#min heap ==> (effort,row,cols)
        heapq.heappush(pq,(0,0,0))
        directions=[(0,1),(0,-1),(1,0),(-1,0)]
        while pq:
            e,r,c=heapq.heappop(pq)
            if r==rows-1 and c==cols-1:
                return e
            #explore all the nodes around
            for dr,dc in directions:
                nr=r+dr
                nc=c+dc
                if 0<=nr<rows and 0<=nc<cols:
                    diff=abs(heights[nr][nc]-heights[r][c])
                    new_effort=max(e,diff)
                    if new_effort<dist[nr][nc]:
                        dist[nr][nc]=new_effort
                        heapq.heappush(pq,(new_effort,nr,nc))
                    

# - Time Complexity: (O(RClog(RC)))
# - Space Complexity: (O(RC))