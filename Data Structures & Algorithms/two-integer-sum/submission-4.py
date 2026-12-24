class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = defaultdict(int)
        result = []

        for i in range(len(nums)):
            rest = target - nums[i]

            if hash_map.get(rest,-1) >= 0:
                result = [hash_map.get(rest), i]
                return result

            hash_map[nums[i]] = i


        return result
        