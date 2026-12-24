class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s)  == 0 or len(s) < len(t):
            return ""

        if len(t) == 0:
            return s

        seen_t = defaultdict(int)
    
        # count the chars in t
        for c in t:
            seen_t[c] +=1 
    
        
        count_s = defaultdict(int)
        have = 0
        need = len(t)
        l = 0
        min_l = 0
        min_r = len(s)

        for r in range(len(s)):

            # not relevant char go next
            if seen_t.get(s[r], 0) == 0:
                continue
            
            #### Relevant char ####

            # while char count in s is lower than char count in t
            if count_s.get(s[r],0) < seen_t.get(s[r], 0):
                have += 1

            # always count the char
            count_s[s[r]] +=1

            while have == need:
                # skip irrelevant letters
                if seen_t.get(s[l],0) == 0:
                    l+=1;
                else:
                    count_s[s[l]] -= 1
                    
                    # breaks the while cycle
                    if count_s.get(s[l],0) < seen_t.get(s[l],0):
                        have -= 1
                        
                        # check the min
                        if r - l < min_r - min_l:
                            min_l = l
                            min_r = r
                       
                    l+=1;

        if min_l == 0 and min_r == len(s):
            return ""
                        
        return s[min_l:min_r+1]
                    
                        
                


                

                

        


        




        
