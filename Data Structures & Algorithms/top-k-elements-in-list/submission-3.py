class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_dict = defaultdict(int)
        frequent = [[] for i in range(len(nums)+1)]


        for num in nums:
            count_dict[num] += 1

        for num,count in count_dict.items():
            frequent[count].append(num)
        
        result = []
        for i in range(len(frequent)-1, 0, -1):
            for num in frequent[i]:
                result.append(num)
                if len(result) == k:
                    return result
            
        return result
        