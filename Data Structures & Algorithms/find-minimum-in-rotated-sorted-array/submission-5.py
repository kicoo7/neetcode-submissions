class Solution:
    def findMin(self, nums: List[int]) -> int:
        i = 0
        j = len(nums)-1
        mid = (j - i) // 2

        if len(nums) == 1:
            return nums[0]
        
        if len(nums) == 2:
            if nums[i] < nums[j]:
                return nums[i]
            else:
                return nums[j]

        return min(self.findMin(nums[i:mid+1]), self.findMin(nums[mid:j+1]))

        
