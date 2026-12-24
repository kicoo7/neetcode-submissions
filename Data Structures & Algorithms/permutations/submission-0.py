class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        results = []

        def dfs(start, currentList):
            if len(currentList) == len(nums):
                results.append(currentList.copy())
                return

            for i in range(0, len(nums)):
                if nums[i] in currentList:
                    continue
                    
                currentList.append(nums[i])
                dfs(i+1, currentList)
                currentList.pop()


        
        dfs(0, [])
        return results