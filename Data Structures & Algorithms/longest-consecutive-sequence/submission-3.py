class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = defaultdict(int)
        counter = 1

        if len(nums) == 0:
            return 0

        for num in nums:
            new_length = 1
            
            if seen.get(num,0) !=0:
                continue

            # we update the count in the first and last element of the sequence
            if seen.get(num-1,0) !=0 and seen.get(num+1,0) !=0:
                begin_index = num - seen.get(num-1,0)
                end_index = num + seen.get(num+1,0)
                new_length = 1 + seen[begin_index] + seen[end_index]

                seen[begin_index]= new_length
                seen[end_index]= new_length
                seen[num] = 1 # to mark that it's seen
            # end
            elif seen.get(num-1,0) != 0:
                begin_index= num-seen.get(num-1,0)
                end_index = num
                new_length = 1 + seen[begin_index]

                seen[begin_index] = new_length
                seen[end_index] = new_length
                
            # begining    
            elif seen.get(num+1,0) != 0:
                begin_index= num
                end_index = num+seen.get(num+1,0)
                new_length = 1 + seen[end_index]

                seen[begin_index] = new_length
                seen[end_index] = new_length
            else: 
                seen[num] = 1

            if new_length > counter:
                counter = new_length

        return counter
            
        