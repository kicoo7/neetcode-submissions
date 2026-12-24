class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        results = []
        nums.sort()

        def dfs(index, currentList):
            if index > len(nums):
                return

            for i in range(index, len(nums)):
                currentList.append(nums[i])

                if currentList not in results:
                    results.append(currentList.copy())

                dfs(i+1, currentList)
                currentList.pop()


        dfs(0, [])
        results.append([])
        return results