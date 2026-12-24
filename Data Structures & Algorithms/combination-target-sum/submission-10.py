class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        nums.sort()

        def dfs(start, currentList, remaining):
            if remaining == 0:
                result.append(currentList.copy())
                return

            for j in range(start, len(nums)):
                if nums[j] > remaining:
                    break

                currentList.append(nums[j])
                dfs(j, currentList, remaining - nums[j])
                currentList.pop()


        dfs(0, [], target)
        return result