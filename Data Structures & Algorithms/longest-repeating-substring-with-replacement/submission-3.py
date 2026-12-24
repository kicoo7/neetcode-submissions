class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        max_freq = 0
        seen = defaultdict(int)
        result = 0

        for r in range(len(s)):
            seen[s[r]] += 1
            max_freq = max(max_freq, seen.get(s[r], -1))

            while (r - l + 1) - max_freq > k:
                seen[s[l]] -= 1
                l+=1

            result = max(result, r - l + 1)

        return result
    

        
