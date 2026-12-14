// Pattern: CHANGE_ME
// Difficulty: Medium
// Problem: 743. Network Delay Time
// Link: https://leetcode.com/problems/network-delay-time

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        #dijikstra's algo
        #create adj list
        adj=[[] for _ in range(n+1)]
        for u,v,w in times:
            adj[u].append((v,w))
        dist=[float('inf')]*(n+1)
        dist[k]=0 #starting point
        pq=[]#min heap to explore the closest nodes first
        heapq.heappush(pq,(0,k))#dist,node
        while pq:
            d,node=heapq.heappop(pq)
            if d>dist[node]:
                continue
            for neighbour,weight in adj[node]:
                new_dist=d+weight
                if new_dist<dist[neighbour]:
                    dist[neighbour]=new_dist
                    heapq.heappush(pq,(new_dist,neighbour))
        if float('inf') in dist[1:]:
            return -1
        return max(dist[1:])

# - Time: (O((V+E)log V))
# - Space: (O(V+E))
        