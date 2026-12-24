class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        nums.sort()

        def dfs(i, currentList, remaining):
            if remaining == 0:
                result.append(currentList.copy())
                return

            if i>=len(nums) or nums[i] > remaining:
                return
            
            for num in nums[i:]:
                if (len(currentList) > 0 and currentList[-1] > num)  or num > remaining:
                    continue

                currentList.append(num)
                dfs(i, currentList, remaining-num)
                currentList.pop()

        dfs(0,[], target)
        return result