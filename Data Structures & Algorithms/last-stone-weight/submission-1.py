class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones)):
            stones[i] = -stones[i]

        heapq.heapify(stones)
        while len(stones) > 1:
            first = heapq.heappop(stones)
            sec = heapq.heappop(stones)
            if first < sec:
                heapq.heappush(stones, first - sec)
        
        stones.append(0)
        return abs(stones[0])
        