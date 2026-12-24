class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        products_left=[1]*len(nums)
        products_right=[1]*len(nums)
        result = [1]*len(nums)

        len_nums = len(nums)
        len_result = len(result)

        for i in range(0, len(nums)):
            if i == 0:
                products_left[i] = nums[i]
            else:
                products_left[i]=nums[i]*products_left[i-1]

        for i in range(len_nums - 1, -1, -1):
            if i == len(nums)-1:
                products_right[i] = nums[i]
            else:
                products_right[i]=nums[i]*products_right[i+1]
            
        for i in range(0, len(result)):
            if i == 0:
                result[i]=products_right[i+1]
            elif i == len_result - 1:
                result[i]=products_left[i-1]
            else:
                result[i]=products_left[i-1] * products_right[i+1]
        
        return result
        