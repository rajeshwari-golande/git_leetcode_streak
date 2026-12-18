// Pattern: CHANGE_ME
// Difficulty: Medium
// Problem: 787. Cheapest Flights Within K Stops
// Link: https://leetcode.com/problems/cheapest-flights-within-k-stops

class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
         #dijiksta's
         #build adj matrix
        adj=[[] for _ in range(n)]
        for u,v,w in flights:
            adj[u].append((v,w))
        max_flights=k+1
        dist=[[float('inf')]*(max_flights+1) for _ in range(n)]#dist[city][flights] stores the minimum cost to reach that city using that exact number of flights.
        dist[src][0]=0
        pq=[] 
        heapq.heappush(pq,(0,src,0))#cost,city,flights_used
        while pq:
            cost,city,flights_used=heapq.heappop(pq)
            if city==dst:
                return cost
            if cost>dist[city][flights_used]:
                continue
            if flights_used == max_flights:
                continue
            for neighbour,price in adj[city]:
                new_cost=cost+price
                new_flights=flights_used+1
                if new_cost<dist[neighbour][new_flights]:
                    dist[neighbour][new_flights]=new_cost
                    heapq.heappush(pq,(new_cost,neighbour,new_flights))
        return -1          
# Complexity	Value	                    Reason
# Time	        (O((K+1)E log((K+1)E)))	Each flight can be explored across multiple flight-count layers
# Space	        (O(V(K+2)+E))	            2D distance array + adjacency list + priority queue