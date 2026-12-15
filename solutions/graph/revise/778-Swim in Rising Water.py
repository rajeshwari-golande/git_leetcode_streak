// Pattern: CHANGE_ME
// Difficulty: Hard
// Problem: 778. Swim in Rising Water
// Link: https://leetcode.com/problems/swim-in-rising-water

class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n=len(grid)
        pq=[]#min heap
        heapq.heappush(pq,(grid[0][0],0,0)) #elevation , row,col
        visited=set()
        directions=[(0,1),(0,-1),(1,0),(-1,0)]
        while pq:
            #min time ones are popped --> smallest req water level from heap
            time,r,c=heapq.heappop(pq)
            if (r,c) in visited:
                continue
            visited.add((r,c))
            if r==n-1 and c==n-1:
                return time
            for dr,dc in directions:
                nr=r+dr
                nc=c+dc
                if 0<=nr<n and 0<=nc<n:
                    newTime=max(time,grid[nr][nc])
                    heapq.heappush(pq,(newTime,nr,nc))
                
#   Complexity	Value	            Reason
# Time	        \(O(N^2 \log N)\)	N² cells processed, heap operations
# Space	        \(O(N^2)\)	        Visited set + Min-Heap      

        