class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        for num in nums:
            if count.get(num):
                count[num] += 1
            else:
                count[num] = 1
        res = []
        for _ in range(k):
            best = max(count, key=count.get)
            res.append(best)
            del count[best]
        return res