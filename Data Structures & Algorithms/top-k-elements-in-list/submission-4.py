class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        results = deque()
        counts = defaultdict(int)

        for i in range(len(nums)):
            counts[nums[i]] += 1

            
            
        return sorted(counts.keys(), key=counts.get, reverse=True)[:k]
        




