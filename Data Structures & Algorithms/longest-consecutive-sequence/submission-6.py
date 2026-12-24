class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        count = defaultdict(int)
        longest = 0

        for num in nums_set:
            total = 0
            if num -1 not in nums_set:
                length = 1

                while (num + length) in nums_set:
                    length += 1
                
                longest = max(longest, length)  


        return longest
                

        