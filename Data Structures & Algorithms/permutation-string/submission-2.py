class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) == 0 or len(s2) < len(s1):
            return False
        
        found = defaultdict(int)
        for i in range(len(s1)):
            found[s1[i]] += 1

        
        l, r = 0,0
        seen = defaultdict(int)
        while r < len(s2):
            if (s2[r] not in s1) or (seen.get(s2[r],-1) >= found.get(s2[r],-1)):
                l+=1
                r=l
                seen = defaultdict(int)
                continue
            else:
                seen[s2[r]]+=1
                r+=1
        
            if (r-l) == len(s1):
                return True

        return False

            


        