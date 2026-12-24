class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        # 0 0 0 0
        for i in range(len(nums)):
            l = i + 1
            r = len(nums) - 1
            sum = nums[i]

            if i > 0 and nums[i] == nums[i-1]:
                print("here", nums[i])
                continue

            # -4, -1, -1, 0, 1, 2
            # -1, -1, 2 | 
          
            while l < r:
                sum = nums[i] + nums[l] + nums[r]

                if sum == 0:
                    result.append([nums[i], nums[l], nums[r]])
                    l+=1
                    while nums[l] == nums[l-1] and l < r:
                        l+=1
                   
                elif sum > 0:
                    r -= 1

                else:
                    l+=1


        return result