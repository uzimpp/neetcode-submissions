class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        for num in nums:
            if count.get(num):
                count[num] = 1 + count.get(num)
        top_k = 0
        for key in count:
            if top_k < key:
                tok_k = key
        return count[top_k]