class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        #l,r = int(len(heights)/2)-1,int(len(heights)/2)

        l = 0
        r = len(heights) - 1

        while l < r:
            area = (r - l) * min(heights[l], heights[r])

            if area > max_area:
                max_area = area
        
            if heights[l] < heights[r]:
                l += 1
                continue
            else:
                r -=1
                continue

           
        return max_area
