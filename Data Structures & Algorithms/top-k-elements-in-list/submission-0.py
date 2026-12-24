import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        vals = [(-1 * counts[x], x) for x in counts]

        h = []
        heapq.heapify(h)
        for val in vals:
            heapq.heappush(h, val)

        res = []
        for i in range(k):
            (count, num) = heapq.heappop(h)
            res.append(num)
            
        return res