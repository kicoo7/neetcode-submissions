class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        seen = defaultdict(int)
        best = 0

        for num in nums:
            # we avoid duplicates
            if num in seen:
                continue

            left = seen.get(num-1, 0)
            right = seen.get(num+1, 0)
            total = left + right + 1

            seen[num] = total
            seen[num - left] = total
            seen[num + right] = total 

            if total > best:
                best = total

        return best