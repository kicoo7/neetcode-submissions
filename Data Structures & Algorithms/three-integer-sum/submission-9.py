class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        results = []

        # -1 -1 0 1 2 4

        for i in range(len(nums)):
            l = i + 1
            r = len(nums) -1

            while l < r:
                target = nums[i] + nums[l] + nums[r]

                if target > 0:
                    r-=1
                elif target < 0:
                    l+=1
                # 0
                else:
                    if [nums[i], nums[l], nums[r]] not in results:
                        results.append([nums[i], nums[l], nums[r]])
                    l+=1
                    r-=1


        return results



        