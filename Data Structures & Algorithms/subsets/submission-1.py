class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        results = [[]] # [] is always a subset

        def dfs(start, currentList, targetLength):
            if targetLength == 0:
                results.append(currentList.copy())
                return
            
            # 0 -> 3
            for i in range(start, len(nums)):
                currentList.append(nums[i])
                dfs(i+1, currentList, targetLength-1)
                currentList.pop()

        for i in range(len(nums)):
            dfs(0, [], i+1)

        return results