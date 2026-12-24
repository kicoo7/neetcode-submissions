class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        seen = defaultdict(int)
        max_length = 0
        l = 0
        result = 0

        for r in range(len(s)):
            seen[s[r]] += 1
            max_length=max(max_length,  seen.get(s[r], -1))

            if (r - l + 1) - max_length > k:
                seen[s[l]]-= 1
                l+=1

            result = max(result, r - l + 1)
            
        return result