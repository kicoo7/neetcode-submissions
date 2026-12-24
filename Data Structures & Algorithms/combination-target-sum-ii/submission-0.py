class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        candidates.sort()

        def dfs(i, currentList, remaining):
            if remaining == 0:
                result.append(currentList.copy())
                return

            if i >= len(candidates) or candidates[i] > remaining:
                    return

            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                currentList.append(candidates[j])
                dfs(j + 1, currentList, remaining - candidates[j])
                currentList.pop()
            


        dfs(0, [], target)
        return result