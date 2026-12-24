class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count = defaultdict(int)
        l = len(s)

        for i in range(l):
            count[s[i]] += 1
            count[t[i]] -= 1

        
        for k in count:
            if count[k] != 0:
                return False


        return True
            

        
        