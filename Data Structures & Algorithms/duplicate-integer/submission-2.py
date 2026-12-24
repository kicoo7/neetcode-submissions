class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count_dict = {}

        for num in nums:
            if count_dict.get(num, 0) > 0:
                return True 

            count_dict[num] = 1 + count_dict.get(num, 0)

        return False
        