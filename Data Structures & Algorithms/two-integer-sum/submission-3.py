class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        state_hm = defaultdict(list)
        result = [0,1]

        for i in range(0, len(nums)):
            num = nums[i]
            state_hm[num].append(i)

            difference = target - num

            if state_hm.get(difference) is not None:
                for j in state_hm[difference]:
                    if i == j:
                        continue
                    else:
                        return sorted([i,j])
        
        return result