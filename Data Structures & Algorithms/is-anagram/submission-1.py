class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        occurence_hm = {}
        if (len(s) != len(t)):
            return False

        for i in range(0, len(s)):
            letter_s = s[i]
            letter_t = t[i]
            
            occurence_hm[letter_s] = 1 + occurence_hm.get(letter_s, 0)
            occurence_hm[letter_t] = occurence_hm.get(letter_t, 0) - 1

        for letter, occ in occurence_hm.items():
            if occ != 0:
                return False
        
        return True

        