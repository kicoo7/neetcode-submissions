class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        occurences_hm = {}
        frequency_arr = [[] for i in range(len(nums)+1)]
        
        for num in nums:
            occurences_hm[num] = 1 + occurences_hm.get(num, 0)
        
        for n,c in occurences_hm.items():
            frequency_arr[c].append(n)


        result = []
        for count in range(len(frequency_arr) - 1, 0, -1):
            for n in frequency_arr[count]:
                result.append(n)
                if len(result) == k:
                    return result
        return result

        
            
                



            

        


        
        